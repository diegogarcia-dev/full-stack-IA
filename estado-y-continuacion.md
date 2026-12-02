# Estado y continuación — Ejercicio 04 (try-catch)

## Dónde lo hemos dejado

- **Fecha:** 2026-12-01
- **Rama:** `js`
- **Último commit en remoto:** `698097e docs(014-04): añade requerimiento y artefactos de especificación` (empujado a `origin/js`).
- **Estado de trabajo local:** hay cambios posteriores a ese commit, **sin commitear**.

## Qué se ha hecho hoy

1. **Requerimiento y artefactos de especificación** (`requerimiento-y-especificacion/`)
   - `01-requerimiento.md`: enunciado (operaciones aritméticas, número indeterminado, `try-catch-finally`, smoke/unit/integración, Node.js).
   - `02-prompt-para-especificaciones.md`: encargo para analizar y mejorar el prompt.
   - `03-roles-analisis.md` y `04-roles-desarrollo.md`: roles justificados.
   - `05-prompt-mejorado.md`: prompt socrático para crear `06-especificaciones.md`, con propuesta de arquitectura VSA + SOLID y puerta de aprobación del usuario. **No ejecutado**.
   - `00-A-1-frontmatter-PROMPT.md`: prompt mejorado para crear/actualizar frontmatter YAML (Obsidian), script Python 3 por S.O., formato `YYYY-MM-DD HH:MM:SS.nnnnnnnnn +HHMM`, aviso si Linux no expone birth time.
   - `00-B-1/00-B-2`: prompt y esquema de pasos seguidos (actualizados).
   - `00-C-1/00-C-2`: prompt y diagrama Mermaid de pasos seguidos (actualizados).

2. **Frontmatter aplicado** a los 10 `.md` de `requerimiento-y-especificacion/`
   - Script: `scripts/frontmatter_md.py` (stdlib, dry-run/apply, detección S.O., formato con tz).
   - Resultado: 10 archivos con frontmatter YAML, raíz `javascript` y etiquetas jerárquicas.

3. **Base de conocimiento** (`knowledge-base/`)
   - `siglas-especificaciones-software.md`: siglas EN/ES (ADR, RFC, PRD, BRD, SRS, FSD/FRD, TDD, HLD/LLD, NFR, SLI/SLO/SLA, API/OpenAPI, C4, UML, BDD/Gherkin, DoR/DoD, RACI, RTM, RFC 2119) + normas ISO/IEC/IEEE relevantes (29148, 12207, 15288, 25010, 42010, 24765, 15289, 27001).
   - `plan-implementacion-documentacion.md`: plan de adopción documental por fases.

4. **Documentación ligera adoptada** (`docs/`, Fase 1 piloto — variante pequeña)
   - `docs/README.md`: alternativa adoptada y convenciones.
   - `docs/adr/0001-adoptar-documentacion-ligera.md`: decisión Accepted.
   - `docs/templates/adr-template.md` y `docs/templates/spec-ligera-template.md`.
   - `docs/specs/.gitkeep`.

## Estado Git actual (sin commitear)

```text
 M requerimiento-y-especificacion/00-A-1-frontmatter-PROMPT.md
 M requerimiento-y-especificacion/00-B-1-esquema-de-pasos-seguidos-PROMPT.md
 M requerimiento-y-especificacion/00-B-2-esquema-de-pasos-seguidos.md
 M requerimiento-y-especificacion/00-C-1-diagrama-de-pasos-seguidos-PROMPT.md
 M requerimiento-y-especificacion/00-C-2-diagrama-de-pasos-seguidos.md
 M requerimiento-y-especificacion/01-requerimiento.md
 M requerimiento-y-especificacion/02-prompt-para-especificaciones.md
 M requerimiento-y-especificacion/03-roles-analisis.md
 M requerimiento-y-especificacion/04-roles-desarrollo.md
 M requerimiento-y-especificacion/05-prompt-mejorado.md
?? docs/
?? knowledge-base/
?? scripts/
?? estado-y-continuacion.md   (este archivo, al crearlo)
```

> Nota: antes de continuar, decidir si se commitea este trabajo pendiente por
> directorios (`docs/`, `knowledge-base/`, `scripts/`, `requerimiento-y-especificacion/`)
> siguiendo `@conventional-commits`.

## Pendiente / siguiente paso

1. **Decisión del usuario (bloqueante):** aprobar o ajustar la arquitectura
   propuesta en `05-prompt-mejorado.md` (VSA + SOLID, slices por operación,
   `src/core/`, `index.js` con `try/catch/finally`).
2. **Ejecutar `05-prompt-mejorado.md`** con método socrático: resolver
   ambigüedades y crear `06-especificaciones.md` (solo tras aprobación).
3. **Implementar la calculadora** según la especificación aprobada (Node.js,
   SOLID, VSA, `try-catch-finally`).
4. **Pruebas:** smoke, unitarias e integración.
5. **Opcional:** registrar decisiones nuevas en `docs/adr/` y crear spec ligera
   en `docs/specs/`.

## Prompt para continuar mañana (nueva sesión, carga mínima)

Copia y pega este prompt en una nueva sesión. Carga solo lo necesario:

```text
Trabaja en la rama `js` dentro de `JS/014-try-catch/04-ejercicio/`.

Lee únicamente estos archivos para retomar el contexto (no cargues toda la carpeta):
1. JS/014-try-catch/04-ejercicio/estado-y-continuacion.md
2. JS/014-try-catch/04-ejercicio/requerimiento-y-especificacion/01-requerimiento.md
3. JS/014-try-catch/04-ejercicio/requerimiento-y-especificacion/05-prompt-mejorado.md
4. JS/014-try-catch/04-ejercicio/docs/adr/0001-adoptar-documentacion-ligera.md

Contexto rápido:
- El ejercicio 04 es una calculadora Node.js con operaciones sobre un número
  indeterminado de números, manejo de errores con try-catch-finally y pruebas
  smoke/unit/integración.
- Existe una propuesta de arquitectura VSA + SOLID en 05-prompt-mejorado.md,
  pero la aprobación explícita del usuario sigue PENDIENTE.
- No existe 06-especificaciones.md ni código de aplicación.
- Hay cambios locales sin commitear en 04-ejercicio (ver estado-y-continuacion.md).

Tarea de hoy:
1. Muéstrame el estado pendiente resumido y pregúntame si apruebo la arquitectura
   propuesta en 05-prompt-mejorado.md o quiero ajustarla.
2. Si la apruebo, ejecuta el flujo socrático de 05-prompt-mejorado.md: haz las
   preguntas necesarias, espera mis respuestas, y solo entonces crea
   06-especificaciones.md. No inventes decisiones ni implementes la calculadora.
3. Respeta las restricciones de 05: no consultar/modificar fuera de
   JS/014-try-catch/04-ejercicio; no tocar AGENTS.md ni skills.
```