---
name: "00-A-1-frontmatter-PROMPT.md"
description: "Análisis y mejora del prompt: frontmatter para archivos Markdown"
creation: "2026-12-01 10:32:41.473260495 +0100"
modified: "2026-12-01 12:22:13.484453650 +0100"
status: "not_started"
tags:
  - "javascript"
  - "javascript/curso"
  - "javascript/js"
  - "javascript/try-catch"
  - "javascript/ejercicio/04"
  - "javascript/requerimiento-y-especificacion"
---
# Análisis y mejora del prompt: frontmatter para archivos Markdown

## Encargo original

> En JS/014-try-catch/04-ejercicio/requerimiento-y-especificacion/00-A-1-frontmatter-PROMPT.md
>
> Crea un prompt para crear/actualizar un frontmatter en todos los archivos .md
> del proyecto.
>
> Name: Nombre del archivo
> Description: descripcion
> creation: timestamp segun stat en Linux
> modified: timestamp segun stat en Linux
> status: in_progress, not_started, on_hold, in_review, completed, archived,
> descarted, aprobed
>
> Debe existir un script python 3 que determine el S.O. y lance el comando
> pertinente.
>
> Advertir que es posible que en algun sistema Linux no exista esta informacion
> para el archivo(inodo).
>
> Formato Obsidian: frontmatter YAML con tags en lista y etiquetas jerarquicas
> Etiqueta raiz comun: javascript en todos para poder filtrar
> Guardalo en JS/014-try-catch/04-ejercicio/requerimiento-y-especificacion/00-A-1-frontmatter-PROMPT.md
> y mejoralo

## Problemas detectados

1. **Campos ambiguos**: `Name` no aclara si es el nombre con extensión, la ruta relativa o un título legible; `Description` no indica de dónde sale ni qué hacer si ya existe una descripción. `creation` y `modified` no fijan formato, zona horaria ni qué hacer cuando no están disponibles; el formato requerido es `YYYY-MM-DD HH:MM:SS.nnnnnnnnn +HHMM` (ejemplo: `2026-12-01 12:20:20.11134345 +0200`), con zona horaria incluida.
2. **Timestamps dependientes de `stat` en Linux**: `stat -c %w` (nacimiento/birth) devuelve `-` en muchos sistemas de archivos Linux (ext4 sin `crtime`, NFS, etc.) o la información no está disponible en el inodo; no se advierte con suficiente detalle ni se define un valor de reserva. `modified` es más fiable, pero también debe normalizarse.
3. **Estado con valores mal normalizados**: la lista mezcla `descarted`/`aprobed` (grafías no estándar) con el resto en inglés; no define el valor por defecto para archivos nuevos ni la regla para no pisar un estado ya asignado.
4. **Script sin contrato**: «script python 3 que determine el S.O. y lance el comando pertinente» no especifica interfaz (entrada, salida, códigos de salida), qué comando usa en cada S.O., ni cómo se integra con la actualización del frontmatter.
5. **Alcance peligroso**: «todos los archivos .md del proyecto» puede tocar archivos generados, dependencias, `.git`, documentación sensible o frontmatters ya existentes; no hay modo de simulación, exclusiones ni confirmación.
6. **Formato Obsidian incompleto**: pide YAML con tags en lista y etiquetas jerárquicas, pero no muestra el esquema, no define la jerarquía concreta ni cómo conservar tags existentes; tampoco indica si se debe fusionar o reemplazar el frontmatter.
7. **Regla de actualización ausente**: no dice si crear frontmatter cuando falta, actualizar solo campos vacíos, o sobrescribir; esto es crítico para no perder metadatos existentes.
8. **Sin verificación**: no pide validar YAML, revisar un diff, ni comprobar que el script funciona en el S.O. actual.

##Prompt mejorado

```text
Trabaja en la rama `js` (fuente única de `JS/`) desde la raíz del repositorio.
Crea o actualiza un script Python 3 y un prompt/procedimiento para añadir o
actualizar frontmatter YAML (formato Obsidian) en archivos Markdown del
proyecto. No modifiques `AGENTS.md` ni las skills. No consultes ni modifiques
archivos fuera del repositorio. Antes de escribir cambios, presenta un plan
con los archivos afectados y espera confirmación explícita del usuario.

## Objetivo

1. Crear `scripts/frontmatter_md.py` (Python 3, sin dependencias externas
   obligatorias; si usas PyYAML, decláralo y ofrece alternativa sin él). El
   script debe:
   - Recibir por CLI: `--root <ruta>` (por defecto `.`), `--glob "**/*.md"`,
     `--dry-run`, `--apply`, `--exclude` (repetible) y `--status-default
     not_started`.
   - Detectar el sistema operativo con `platform.system()` (`Linux`, `Darwin`,
     `Windows`) y obtener `creation` y `modified` con el comando/API pertinente:
     - Linux: usar `stat -c '%w|%y' -- <archivo>` (formato nativo GNU:
       `YYYY-MM-DD HH:MM:SS.nnnnnnnnn +HHMM`) o `os.stat()`/`Path.stat()`.
       Si `stat` devuelve `-` para birth time (`%w`) o el sistema de
       archivos/inodo no expone creación, no inventar el valor: registrar
       `creation: unknown` (o `null`) y emitir una advertencia en stderr con
       la ruta afectada.
     - macOS/Darwin: usar `stat -f '%SB|%Sm' -t '%Y-%m-%d %H:%M:%S %z' <archivo>`
       o `os.stat(...).st_birthtime`/`st_mtime`, y normalizar al formato
       `YYYY-MM-DD HH:MM:SS.nnnnnnnnn +HHMM`.
     - Windows: usar `os.path.getctime()`/`os.path.getmtime()` o PowerShell
       `(Get-Item <archivo>).CreationTime.ToString('yyyy-MM-dd HH:mm:ss.fffffff K')`
       / `LastWriteTime`; normalizar al formato requerido con zona horaria.
   - Normalizar timestamps al formato `YYYY-MM-DD HH:MM:SS.nnnnnnnnn +HHMM`
     (ejemplo: `2026-12-01 12:20:20.11134345 +0200`), con zona horaria
     incluida siempre. Si el S.O. no devuelve zona horaria, convertir a la
     zona local del sistema y dejarla explícita; no emitir fechas sin tz.
   - No usar `shell=True`; pasar argumentos como lista. Manejar nombres con
     espacios y caracteres especiales.

2. Para cada archivo `.md` encontrado (excluyendo por defecto `.git/`,
   `node_modules/`, `dist/`, `build/`, `.venv/`, `venv/`), crear o actualizar
   un bloque frontmatter YAML al inicio del archivo, con este esquema:

   ---
   name: "<nombre-del-archivo.md>"
   description: "<descripción breve o vacía si no se puede inferir>"
   creation: "2026-12-01 12:20:20.11134345 +0200" # o unknown/null
   modified: "2026-12-01 12:20:20.11134345 +0200"
   status: "<valor controlado>"
   tags:
     - javascript
     - javascript/<subetiqueta>
   ---

   Reglas:
   - `name`: nombre base del archivo, incluyendo extensión.
   - `description`: conservar la existente; si falta, dejar cadena vacía o una
     descripción mínima inferida del primer encabezado, sin inventar contenido.
   - `creation`: timestamp según la fuente del S.O., en formato
     `YYYY-MM-DD HH:MM:SS.nnnnnnnnn +HHMM`; si Linux no expone birth time,
     usar `unknown`/`null` y avisar.
   - `modified`: timestamp de última modificación según el S.O., en el mismo
     formato con zona horaria.
   - `status`: valor controlado. Valores permitidos: `not_started`,
     `in_progress`, `on_hold`, `in_review`, `completed`, `archived`,
     `discarded`, `approved`. Normalizar grafías del encargo original:
     `descarted` -> `discarded`, `aprobed` -> `approved`. Si el archivo ya tiene
     un estado válido, conservarlo; si no tiene, usar `--status-default`.
   - `tags`: lista YAML (formato Obsidian). Incluir siempre la raíz `javascript`.
     Añadir etiquetas jerárquicas útiles y estables, por ejemplo
     `javascript/curso`, `javascript/html`, `javascript/css`, `javascript/js`,
     `javascript/ejercicio`, según la ruta del archivo. Conservar tags
     existentes que no entren en conflicto y evitar duplicados.

3. Modo seguro de actualización:
   - `--dry-run`: no escribe; muestra diff o resumen por archivo (crear,
     actualizar, saltar, advertencia).
   - `--apply`: escribe cambios. Antes de `--apply`, exige haber mostrado el
     dry-run o el plan.
   - Preservar campos desconocidos del frontmatter existente salvo colisión
     explícita con los campos gestionados.
   - No tocar archivos binarios ni archivos Markdown dentro de directorios
     excluidos.

4. Verificación:
   - Ejecutar `python3 -m py_compile scripts/frontmatter_md.py`.
   - Ejecutar el script en `--dry-run` sobre una muestra pequeña y luego sobre
     el alcance acordado.
   - Validar que el YAML generado es parseable y que cada archivo tiene la
     etiqueta raíz `javascript`.
   - Informar: archivos creados/actualizados/saltados, advertencias de
     `creation` no disponible, y cualquier archivo que requiera revisión manual.

5. Entrega:
   - Mostrar el diff o resumen final.
   - No hacer commit ni push salvo petición explícita.
   - Documentar brevemente en el mensaje final el comando usado, el S.O.
     detectado y las limitaciones encontradas (especialmente birth time en
     Linux).
```

## Cambios principales

- Se convierte el encargo en un procedimiento verificable con plan, dry-run, confirmación y alcance controlado, en lugar de modificar «todos los .md» sin salvaguardas.
- Se define un contrato para `scripts/frontmatter_md.py`: CLI, detección de S.O. con `platform.system()`, comandos/APIs por plataforma y manejo de rutas con espacios.
- Se explicita la limitación crítica de Linux: `stat %w` puede devolver `-` o el inodo/sistema de archivos puede no exponer birth time; el script debe advertir y no inventar datos.
- Se normalizan campos y estados: `name` = nombre base, `description` conservada o mínima, timestamps en formato `YYYY-MM-DD HH:MM:SS.nnnnnnnnn +HHMM` con zona horaria, estados controlados y corrección de `descarted/aprobed`.
- Se concreta el formato Obsidian: frontmatter YAML con `tags` en lista, raíz `javascript` siempre presente y etiquetas jerárquicas por ruta, preservando tags existentes.
- Se añaden reglas de fusión segura, exclusiones por defecto, verificación y reporte final.