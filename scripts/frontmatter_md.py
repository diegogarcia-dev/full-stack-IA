#!/usr/bin/env python3
"""Create or update Obsidian YAML frontmatter in Markdown files.

Stdlib-only. Detects OS and uses the appropriate command/API for timestamps.
"""

from __future__ import annotations

import argparse
import datetime as dt
import os
import platform
import re
import subprocess
import sys
from pathlib import Path

TIMESTAMP_FMT = "%Y-%m-%d %H:%M:%S.%f %z"
# Python %f gives microseconds (6 digits). We normalize to nanoseconds if present.
TS_RE = re.compile(
    r"^(?P<date>\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2})(?:\.(?P<frac>\d+))? (?P<tz>[+-]\d{4})$"
)
REQUIRED_FORMAT = "YYYY-MM-DD HH:MM:SS.nnnnnnnnn +HHMM"

DEFAULT_EXCLUDES = {".git", "node_modules", "dist", "build", ".venv", "venv"}
VALID_STATUS = {
    "not_started",
    "in_progress",
    "on_hold",
    "in_review",
    "completed",
    "archived",
    "discarded",
    "approved",
}
STATUS_NORMALIZE = {"descarted": "discarded", "aprobed": "approved"}


class FrontmatterError(Exception):
    pass


def eprint(*args: object) -> None:
    print(*args, file=sys.stderr)


def normalize_timestamp(raw: str, path: Path) -> str | None:
    raw = raw.strip()
    if not raw or raw == "-":
        return None
    m = TS_RE.match(raw)
    if m:
        frac = (m.group("frac") or "0").ljust(9, "0")[:9]
        return f"{m.group('date')}.{frac} {m.group('tz')}"
    # Try ISO-like formats and convert to required format.
    for fmt in (
        "%Y-%m-%d %H:%M:%S.%f %z",
        "%Y-%m-%d %H:%M:%S %z",
        "%Y-%m-%dT%H:%M:%S.%f%z",
        "%Y-%m-%dT%H:%M:%S%z",
    ):
        try:
            parsed = dt.datetime.strptime(raw, fmt)
            frac = parsed.strftime("%f").ljust(9, "0")[:9]
            return f"{parsed.strftime('%Y-%m-%d %H:%M:%S')}.{frac} {parsed.strftime('%z')}"
        except ValueError:
            pass
    # Last resort: fromtimestamp-ish not expected here.
    eprint(f"WARNING: cannot normalize timestamp '{raw}' for {path}")
    return raw


def ts_from_epoch(epoch: float, tz: dt.tzinfo | None = None) -> str:
    if tz is None:
        tz = dt.datetime.now().astimezone().tzinfo
    d = dt.datetime.fromtimestamp(epoch, tz=tz)
    frac = d.strftime("%f").ljust(9, "0")[:9]
    return f"{d.strftime('%Y-%m-%d %H:%M:%S')}.{frac} {d.strftime('%z')}"


def stat_linux(path: Path) -> tuple[str | None, str | None]:
    cmd = ["stat", "-c", "%w|%y", "--", str(path)]
    try:
        out = subprocess.run(cmd, check=True, capture_output=True, text=True).stdout.strip()
    except Exception as exc:
        eprint(f"WARNING: stat failed for {path}: {exc}")
        return None, None
    parts = out.split("|", 1)
    if len(parts) != 2:
        eprint(f"WARNING: unexpected stat output for {path}: {out}")
        return None, None
    birth_raw, mod_raw = parts[0].strip(), parts[1].strip()
    birth = normalize_timestamp(birth_raw, path)
    mod = normalize_timestamp(mod_raw, path)
    if birth is None:
        eprint(
            f"WARNING: birth time unavailable (stat %w returned '-') for {path}; "
            "using unknown"
        )
    return birth, mod


def stat_darwin(path: Path) -> tuple[str | None, str | None]:
    cmd = ["stat", "-f", "%SB|%Sm", "-t", "%Y-%m-%d %H:%M:%S %z", str(path)]
    try:
        out = subprocess.run(cmd, check=True, capture_output=True, text=True).stdout.strip()
        birth_raw, mod_raw = out.split("|", 1)
        birth = normalize_timestamp(birth_raw, path)
        mod = normalize_timestamp(mod_raw, path)
        if birth:
            # macOS %S has no frac; pad nanos
            birth = normalize_timestamp(birth, path)
        if mod:
            mod = normalize_timestamp(mod, path)
        return birth, mod
    except Exception:
        st = path.stat()
        birth = ts_from_epoch(getattr(st, "st_birthtime", st.st_mtime))
        mod = ts_from_epoch(st.st_mtime)
        return birth, mod


def stat_windows(path: Path) -> tuple[str | None, str | None]:
    # Fallback to Python APIs; PowerShell could be used but adds quoting complexity.
    st = path.stat()
    birth = ts_from_epoch(st.st_ctime)
    mod = ts_from_epoch(st.st_mtime)
    return birth, mod


def get_timestamps(path: Path) -> tuple[str | None, str | None]:
    system = platform.system()
    if system == "Linux":
        birth, mod = stat_linux(path)
    elif system == "Darwin":
        birth, mod = stat_darwin(path)
    elif system == "Windows":
        birth, mod = stat_windows(path)
    else:
        eprint(f"WARNING: unsupported OS {system}, using Python stat for {path}")
        st = path.stat()
        birth = ts_from_epoch(getattr(st, "st_birthtime", st.st_ctime))
        mod = ts_from_epoch(st.st_mtime)
    if mod is None:
        mod = ts_from_epoch(path.stat().st_mtime)
    return birth, mod


def split_frontmatter(text: str) -> tuple[dict | None, str, str | None]:
    """Return (frontmatter_dict_or_None, body, raw_fm_text)."""
    if not text.startswith("---\n") and not text.startswith("---\r\n"):
        return None, text, None
    # find closing ---
    lines = text.splitlines(keepends=True)
    if not lines:
        return None, text, None
    if lines[0].strip() != "---":
        return None, text, None
    end = None
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            end = i
            break
    if end is None:
        return None, text, None
    raw = "".join(lines[1:end])
    body = "".join(lines[end + 1 :])
    return parse_simple_yaml(raw), body, raw


def parse_simple_yaml(raw: str) -> dict:
    """Parse a simple YAML subset: scalars and list-of-strings."""
    data: dict[str, object] = {}
    lines = raw.splitlines()
    i = 0
    while i < len(lines):
        line = lines[i]
        if not line.strip() or line.lstrip().startswith("#"):
            i += 1
            continue
        m = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", line)
        if not m:
            i += 1
            continue
        key = m.group(1)
        val = m.group(2)
        if val == "":
            # maybe list
            items: list[str] = []
            j = i + 1
            while j < len(lines):
                lm = re.match(r"^\s+-\s+(.*)$", lines[j])
                if lm:
                    items.append(unquote(lm.group(1).strip()))
                    j += 1
                elif lines[j].strip() == "":
                    j += 1
                else:
                    break
            if items:
                data[key] = items
                i = j
                continue
            data[key] = ""
            i += 1
            continue
        data[key] = unquote(val.strip())
        i += 1
    return data


def unquote(s: str) -> str:
    if len(s) >= 2 and ((s[0] == s[-1] == '"') or (s[0] == s[-1] == "'")):
        return s[1:-1]
    return s


def quote_yaml_scalar(s: str) -> str:
    if s == "unknown" or s == "null" or s == "":
        return f'"{s}"' if s != "" else '""'
    # Quote to be safe with colons, hashes, etc.
    escaped = s.replace("\\", "\\\\").replace('"', '\\"')
    return f'"{escaped}"'


def yaml_scalar_or_null(s: str | None) -> str:
    if s is None or s == "unknown":
        return "unknown"
    if s == "null":
        return "null"
    return quote_yaml_scalar(s)


def infer_description(body: str) -> str:
    for line in body.splitlines():
        line = line.strip()
        if line.startswith("#"):
            # remove heading marks
            return re.sub(r"^#+\s*", "", line).strip()[:120]
    return ""


def build_tags(path: Path, existing: object) -> list[str]:
    tags: list[str] = []
    if isinstance(existing, list):
        for t in existing:
            if isinstance(t, str) and t not in tags:
                tags.append(t)
    for base in ("javascript",):
        if base not in tags:
            tags.insert(0, base)
    # hierarchical tags by path
    parts = [p.lower() for p in path.parts]
    # find js marker
    extra: list[str] = ["javascript/curso"]
    if "js" in parts:
        extra.append("javascript/js")
    # specific dirs
    for seg in ("html", "css", "js"):
        if seg in parts and f"javascript/{seg}" not in extra:
            extra.append(f"javascript/{seg}")
    if "014-try-catch" in parts:
        extra.append("javascript/try-catch")
    if "04-ejercicio" in parts:
        extra.append("javascript/ejercicio/04")
    if "requerimiento-y-especificacion" in parts:
        extra.append("javascript/requerimiento-y-especificacion")
    for t in extra:
        if t not in tags:
            tags.append(t)
    # dedupe preserve order
    out: list[str] = []
    for t in tags:
        if t not in out:
            out.append(t)
    return out


def normalize_status(value: object, default: str) -> str:
    if isinstance(value, str):
        v = value.strip().lower()
        v = STATUS_NORMALIZE.get(v, v)
        if v in VALID_STATUS:
            return v
    return default


def merge_frontmatter(
    existing: dict | None, path: Path, body: str, default_status: str
) -> dict:
    birth, mod = get_timestamps(path)
    creation = birth if birth is not None else "unknown"
    modified = mod if mod is not None else ts_from_epoch(path.stat().st_mtime)
    fm: dict[str, object] = {}
    if existing:
        fm.update(existing)
    fm["name"] = path.name
    # description: preserve existing non-empty
    existing_desc = existing.get("description") if existing else None
    if isinstance(existing_desc, str) and existing_desc.strip():
        fm["description"] = existing_desc
    else:
        fm["description"] = infer_description(body)
    fm["creation"] = creation
    fm["modified"] = modified
    fm["status"] = normalize_status(existing.get("status") if existing else None, default_status)
    fm["tags"] = build_tags(path, existing.get("tags") if existing else None)
    return fm


def dump_frontmatter(fm: dict) -> str:
    # stable order for managed fields, then remaining keys
    order = ["name", "description", "creation", "modified", "status", "tags"]
    lines = ["---\n"]
    seen: set[str] = set()
    for k in order:
        if k not in fm:
            continue
        seen.add(k)
        lines.extend(dump_key(k, fm[k]))
    for k, v in fm.items():
        if k in seen:
            continue
        lines.extend(dump_key(k, v))
    lines.append("---\n")
    return "".join(lines)


def dump_key(key: str, value: object) -> list[str]:
    if isinstance(value, list):
        out = [f"{key}:\n"]
        for item in value:
            out.append(f"  - {quote_yaml_scalar(str(item))}\n")
        return out
    if isinstance(value, bool):
        return [f"{key}: {'true' if value else 'false'}\n"]
    if value is None:
        return [f"{key}: null\n"]
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        return [f"{key}: {value}\n"]
    s = str(value)
    if key in {"creation", "modified"} and s in {"unknown", "null"}:
        return [f"{key}: {s}\n"]
    return [f"{key}: {quote_yaml_scalar(s)}\n"]


def is_excluded(path: Path, root: Path, excludes: set[str]) -> bool:
    rel = path.relative_to(root)
    return any(part in excludes for part in rel.parts)


def process_file(path: Path, args: argparse.Namespace) -> tuple[str, str]:
    text = path.read_text(encoding="utf-8")
    existing, body, _raw = split_frontmatter(text)
    fm = merge_frontmatter(existing, path, body, args.status_default)
    new_text = dump_frontmatter(fm) + body.lstrip("\n") if not existing else dump_frontmatter(fm) + body
    # if no existing, ensure a blank line between frontmatter and body when body not empty
    if not existing and body and not body.startswith("\n"):
        new_text = dump_frontmatter(fm) + body
    elif not existing and body.startswith("\n"):
        new_text = dump_frontmatter(fm) + body.lstrip("\n")
    elif existing:
        # preserve body as-is (it includes leading newline usually)
        new_text = dump_frontmatter(fm) + body
    if new_text == text:
        return "skip", "unchanged"
    action = "update" if existing else "create"
    if args.apply:
        path.write_text(new_text, encoding="utf-8")
    return action, "would-write" if not args.apply else "written"


def main() -> int:
    parser = argparse.ArgumentParser(description="Add/update Obsidian YAML frontmatter")
    parser.add_argument("--root", default=".", help="Root directory")
    parser.add_argument("--glob", default="**/*.md", help="Glob pattern")
    parser.add_argument("--dry-run", action="store_true", help="Do not write")
    parser.add_argument("--apply", action="store_true", help="Write changes")
    parser.add_argument("--exclude", action="append", default=[], help="Exclude dir name")
    parser.add_argument("--status-default", default="not_started")
    args = parser.parse_args()

    if args.dry_run and args.apply:
        eprint("ERROR: use --dry-run or --apply, not both")
        return 2
    if not args.dry_run and not args.apply:
        args.dry_run = True

    if args.status_default not in VALID_STATUS:
        eprint(f"ERROR: invalid --status-default {args.status_default}")
        return 2

    root = Path(args.root).resolve()
    excludes = DEFAULT_EXCLUDES | set(args.exclude)
    files = sorted(p for p in root.glob(args.glob) if p.is_file())
    counts = {"create": 0, "update": 0, "skip": 0, "error": 0}
    for path in files:
        if is_excluded(path, root, excludes):
            continue
        try:
            action, detail = process_file(path, args)
            counts[action] += 1
            rel = path.relative_to(Path.cwd()) if Path.cwd() in path.parents or path == Path.cwd() else path
            print(f"{action.upper():6} {detail:11} {rel}")
        except Exception as exc:
            counts["error"] += 1
            eprint(f"ERROR: {path}: {exc}")

    mode = "DRY-RUN" if args.dry_run else "APPLY"
    print(
        f"\n[{mode}] create={counts['create']} update={counts['update']} "
        f"skip={counts['skip']} error={counts['error']} os={platform.system()}"
    )
    return 1 if counts["error"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
