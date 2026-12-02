---
name: "00-B-1-esquema-de-pasos-seguidos-PROMPT.md"
description: "Análisis y mejora del prompt: esquema de pasos seguidos"
creation: "2026-12-01 10:11:21.985296662 +0100"
modified: "2026-12-01 10:32:08.425261430 +0100"
status: "not_started"
tags:
  - "javascript"
  - "javascript/curso"
  - "javascript/js"
  - "javascript/try-catch"
  - "javascript/ejercicio/04"
  - "javascript/requerimiento-y-especificacion"
---
# Análisis y mejora del prompt: esquema de pasos seguidos

## Encargo original

> Analiza los archivos 00-B-2 y 00-C-2 para crear los respectivos prompts en
> los archivos 00-B-1 y 00-C-1.
> Estos prompts deben contemplar:
> 1. Si no existen los -2 crearlos
> 2. Si existen actualizarlos
> En cada caso las instrucciones para las actualizaciones deben estar
> completadas en el punto 2.
> En cada caso este prompt debe invocar el prompt 00-A-1- para la creacion o
> actualizacion de frontmatters.

Contexto del artefacto: `00-B-2-esquema-de-pasos-seguidos.md` es el registro
cronológico de los pasos seguidos para el desarrollo, comenzando por
`01-requerimiento.md`.

## Problemas detectados

1. **Crear/actualizar sin bifurcar**: el encargo anterior solo contemplaba completar una plantilla vacía; no cubría el caso de que `00-B-2` ya exista con contenido desalineado, incompleto o distinto.
2. **Actualización sin procedimiento**: no especificaba qué conservar, qué recalcular, cómo tratar pasos ya registrados, ni cómo incorporar nuevos artefactos sin inventar fechas o resultados.
3. **Frontmatter fuera del flujo**: no exigía aplicar `00-A-1-frontmatter-PROMPT.md` tras crear o actualizar `00-B-2`, por lo que el frontmatter podía quedar ausente o desactualizado.
4. **Fuente y alcance ambiguos**: no fijaba la lista de archivos fuente, ni prohibía consultar material fuera de `JS/014-try-catch/04-ejercicio`.
5. **Verificación insuficiente**: no pedía comprobar numeración consecutiva, primer paso, ausencia de invenciones ni estado pendiente de la arquitectura de `05`.

##Prompt mejorado

```text
Trabaja en la rama `js` (fuente única de `JS/`) y dentro de
`JS/014-try-catch/04-ejercicio/`. El objetivo es crear o actualizar
`requerimiento-y-especificacion/00-B-2-esquema-de-pasos-seguidos.md`.

Alcance y restricciones:
- No modifiques `00-B-1-esquema-de-pasos-seguidos-PROMPT.md`, ni los archivos
  `00-A-1`, `00-C-1`, `00-C-2`, `01` a `05` salvo lectura. No toques
  `AGENTS.md` ni las skills.
- No consultes ni modifiques nada fuera de `JS/014-try-catch/04-ejercicio`:
  ni sesiones guardadas, ni análisis de otras prácticas, ni auditorías, ni
  material de otras rutas.
- No ejecutes `05-prompt-mejorado.md`: no implementes la calculadora ni
  escribas código de aplicación. No inventes fechas, commits, aprobaciones ni
  resultados.

Fuentes permitidas: solo los archivos presentes en
`JS/014-try-catch/04-ejercicio/requerimiento-y-especificacion/`. El orden
cronológico se deduce de la secuencia documentada (numeración/nombres de
archivo y dependencias explícitas), no de fechas inventadas.

1. Comprobar existencia de `00-B-2`
   - Si `requerimiento-y-especificacion/00-B-2-esquema-de-pasos-seguidos.md`
     NO existe: créalo con esta estructura base:
       - `# Esquema de pasos seguidos`
       - Párrafo de finalidad: registro cronológico de todos los pasos seguidos
         para el desarrollo, comenzando por
         `JS/014-try-catch/04-ejercicio/requerimiento-y-especificacion/01-requerimiento.md`.
       - `## Lista de pasos seguidos`
       - Una línea en blanco lista para la lista generada en el paso 2.
   - Si SÍ existe: continúa con el paso 2 sin borrar el archivo.

2. Actualizar `00-B-2` (instrucciones completas de actualización)
   - Conserva siempre el título `# Esquema de pasos seguidos`. Conserva el
     párrafo de finalidad; si falta o está incompleto, restáuralo con el texto
     canónico del paso 1.
   - Conserva el encabezado `## Lista de pasos seguidos`. Si hay contenido
     previo debajo (lista antigua, notas sueltas, texto no conforme), sustitúyelo
     por la lista regenerada; no arrastres entradas obsoletas ni duplicadas.
   - Regenera la lista numerada completa, en orden cronológico, empezando por
     `01-requerimiento.md`. Usa numeración consecutiva (`Paso 1`, `Paso 2`, ...).
     Para cada entrada incluye exactamente estos campos:
       - `Paso N. <archivo>: <qué aportó al desarrollo>`
       - `Entrada: <insumo o estado previo>`
       - `Salida: <artefacto o decisión resultante>`
       - `Estado: completado | pendiente (motivo concreto)`
     Separa las entradas con una línea en blanco.
   - Cobertura mínima obligatoria: `01-requerimiento.md` (enunciado),
     `02-prompt-para-especificaciones.md` (encargo de mejora),
     `03-roles-analisis.md` (roles de análisis),
     `04-roles-desarrollo.md` (roles de desarrollo),
     `05-prompt-mejorado.md` (prompt socrático con SOLID y VSA),
     `00-B-2-esquema-de-pasos-seguidos.md` (este registro) y
     `00-C-2-diagrama-de-pasos-seguidos.md` (diagrama/registro visual, si
     existe). Incluye también `00-A-1-frontmatter-PROMPT.md` si forma parte del
     flujo documentado en la carpeta.
   - Estados: marca `pendiente (motivo)` cualquier paso cuya salida no esté
     confirmada por el contenido de la carpeta; en particular, la aprobación de
     la arquitectura propuesta en `05-prompt-mejorado.md` debe quedar pendiente
     salvo que exista una aprobación explícita registrada en los archivos de la
     ruta. No marques como completado algo no verificable.
   - Si `00-B-2` ya contenía una lista válida, actualízala para reflejar el
     estado actual: corrige numeración, añade pasos faltantes, actualiza
     entradas/salidas/estados y elimina referencias a archivos inexistentes.

3. Crear o actualizar frontmatter invocando `00-A-1`
   - Después de crear o actualizar `00-B-2`, aplica las reglas de
     `requerimiento-y-especificacion/00-A-1-frontmatter-PROMPT.md` para crear o
     actualizar el frontmatter YAML de `00-B-2-esquema-de-pasos-seguidos.md`.
   - Como mínimo garantiza: `name`, `description`, `creation`, `modified`,
     `status`, `tags`; formato de fecha `YYYY-MM-DD HH:MM:SS.nnnnnnnnn +HHMM`;
     raíz `javascript` y etiquetas jerárquicas coherentes; si Linux no expone
     birth time, `creation: unknown` y advertencia.
   - Si existe `scripts/frontmatter_md.py` o el script indicado por `00-A-1`,
     ejecútalo en dry-run sobre el archivo afectado y luego aplica con
     confirmación; si no existe, crea/actualiza el frontmatter manualmente
     siguiendo el mismo esquema. No modifiques frontmatters ajenos salvo que el
     usuario lo pida.

4. Verificación
   - Comprueba que `00-B-2` existe, empieza por `# Esquema de pasos seguidos`,
     contiene `## Lista de pasos seguidos`, y la primera entrada numerada es
     `01-requerimiento.md`.
   - Comprueba numeración consecutiva, campos completos por entrada, ausencia de
     material fuera de la ruta y ausencia de fechas/commits/aprobaciones
     inventados.
   - Comprueba que el frontmatter de `00-B-2` cumple el esquema de `00-A-1`.
   - Confirma que no se ha creado `06-especificaciones.md` ni código de
     aplicación. Termina con un resumen breve: acción realizada (crear/actualizar),
     pasos listados y estado de frontmatter.
```

## Cambios principales

- El prompt cubre ambos casos: crear `00-B-2` si no existe (paso 1) y actualizarlo si existe (paso 2) con instrucciones completas y verificables.
- El paso 2 detalla conservación, regeneración de la lista, campos obligatorios, cobertura mínima, tratamiento de estados pendientes y limpieza de entradas obsoletas.
- El paso 3 invoca explícitamente `00-A-1-frontmatter-PROMPT.md` para crear o actualizar el frontmatter de `00-B-2` tras cualquier cambio.
- Se mantiene la restricción de alcance a `JS/014-try-catch/04-ejercicio`, la prohibición de consultar material externo y la cláusula de no ejecución.
- Se añaden verificaciones concretas de estructura, numeración, procedencia y frontmatter.
