---
name: "00-B-2-esquema-de-pasos-seguidos.md"
description: "Esquema de pasos seguidos"
creation: "2026-12-01 10:05:24.529306766 +0100"
modified: "2026-12-01 12:50:22.148315942 +0100"
status: "not_started"
tags:
  - "javascript"
  - "javascript/curso"
  - "javascript/js"
  - "javascript/try-catch"
  - "javascript/ejercicio/04"
  - "javascript/requerimiento-y-especificacion"
---
# Esquema de pasos seguidos

La finalidad de este archivo es que funcione como un registro cronologico de todos los pasos seguidos para el desarrollo de esta aplicacion comenzando por el primero de ellos JS/014-try-catch/04-ejercicio/requerimiento-y-especificacion/01-requerimiento.md

## Lista de pasos seguidos

1. Paso 1. `01-requerimiento.md`: define el encargo inicial del ejercicio.
   - Entrada: necesidad de una práctica de `try-catch-finally` en Node.js.
   - Salida: requerimiento con operaciones aritméticas sobre un número indeterminado de números, manejo de errores con `try-catch-finally`, pruebas smoke/unitarias/integración y tecnología Node.js.
   - Estado: completado

2. Paso 2. `02-prompt-para-especificaciones.md`: solicita mejorar el prompt y orientar la especificación.
   - Entrada: `01-requerimiento.md`.
   - Salida: encargo para crear `03-roles-analisis.md`, `04-roles-desarrollo.md` y un prompt mejorado con enfoque socrático, principios SOLID, Vertical Slice Architecture y aprobación del usuario.
   - Estado: completado

3. Paso 3. `03-roles-analisis.md`: registra los roles usados para analizar el requerimiento.
   - Entrada: `01-requerimiento.md` y el encargo de `02-prompt-para-especificaciones.md`.
   - Salida: roles de análisis con responsabilidades, entregables y coordinación.
   - Estado: completado

4. Paso 4. `04-roles-desarrollo.md`: registra los roles propuestos para desarrollar la solución.
   - Entrada: requerimiento, análisis previo y restricciones de SOLID, VSA y pruebas.
   - Salida: roles de desarrollo con responsabilidades, entregables y coordinación.
   - Estado: completado

5. Paso 5. `05-prompt-mejorado.md`: consolida el prompt mejorado para elaborar la especificación.
   - Entrada: `01-requerimiento.md` a `04-roles-desarrollo.md`.
   - Salida: prompt socrático con ambigüedades a resolver, propuesta de arquitectura VSA + SOLID supeditada a aprobación, estructura de `06-especificaciones.md` y cláusula de no ejecución.
   - Estado: completado; pendiente (la aprobación explícita de la arquitectura propuesta en `05-prompt-mejorado.md` no consta registrada en los archivos de la ruta).

6. Paso 6. `00-A-1-frontmatter-PROMPT.md`: define el prompt para crear o actualizar frontmatter en archivos Markdown.
   - Entrada: necesidad de metadatos YAML/Obsidian en archivos `.md`, con campos `name`, `description`, `creation`, `modified`, `status` y `tags`.
   - Salida: prompt mejorado con script Python 3, detección de S.O., formato de fecha `YYYY-MM-DD HH:MM:SS.nnnnnnnnn +HHMM`, advertencia por birth time no disponible en Linux y reglas de frontmatter Obsidian.
   - Estado: completado

7. Paso 7. `00-B-1-esquema-de-pasos-seguidos-PROMPT.md`: define el prompt para crear o actualizar este esquema.
   - Entrada: `00-B-2-esquema-de-pasos-seguidos.md` y la necesidad de cubrir creación/actualización.
   - Salida: prompt con comprobación de existencia, instrucciones completas de actualización, invocación de `00-A-1-frontmatter-PROMPT.md` y verificación.
   - Estado: completado

8. Paso 8. `00-B-2-esquema-de-pasos-seguidos.md`: registra cronológicamente los pasos del ejercicio.
   - Entrada: archivos `01` a `05`, `00-A-1`, `00-B-1` y `00-C-2` presentes en la carpeta.
   - Salida: este esquema regenerado con numeración consecutiva, campos por entrada y estados verificables.
   - Estado: completado

9. Paso 9. `00-C-1-diagrama-de-pasos-seguidos-PROMPT.md`: define el prompt para crear o actualizar el diagrama.
   - Entrada: `00-C-2-diagrama-de-pasos-seguidos.md` y la necesidad de cubrir creación/actualización.
   - Salida: prompt con comprobación de existencia, instrucciones completas de actualización Mermaid, invocación de `00-A-1-frontmatter-PROMPT.md` y verificación.
   - Estado: completado

10. Paso 10. `00-C-2-diagrama-de-pasos-seguidos.md`: visualiza los pasos seguidos mediante diagramas Mermaid.
   - Entrada: secuencia documentada en la carpeta, preferentemente `00-B-2` cuando contiene una lista válida.
   - Salida: diagrama o diagramas Mermaid de los pasos; pendiente de regeneración/validación si no refleja el estado actual.
   - Estado: pendiente (revisar y actualizar el contenido Mermaid para que refleje la secuencia actual y el estado pendiente de aprobación de `05`).
