---
name: "00-C-1-diagrama-de-pasos-seguidos-PROMPT.md"
description: "Análisis y mejora del prompt: diagrama de pasos seguidos"
creation: "2026-12-01 10:11:57.737295651 +0100"
modified: "2026-12-01 12:06:03.303633059 +0100"
status: "not_started"
tags:
  - "javascript"
  - "javascript/curso"
  - "javascript/js"
  - "javascript/try-catch"
  - "javascript/ejercicio/04"
  - "javascript/requerimiento-y-especificacion"
---
# Análisis y mejora del prompt: diagrama de pasos seguidos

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

Contexto del artefacto: `00-C-2-diagrama-de-pasos-seguidos.md` contiene uno o
varios diagramas Mermaid para visualizar los pasos seguidos, comenzando por
`01-requerimiento.md`.

## Problemas detectados

1. **Crear/actualizar sin bifurcar**: el encargo anterior asumía que `00-C-2` estaba vacío; no definía qué hacer si ya existe con diagramas incompletos, desactualizados o con sintaxis inválida.
2. **Actualización sin procedimiento**: no indicaba qué conservar, cómo regenerar nodos/flechas, cómo reflejar pasos nuevos o pendientes, ni cómo evitar diagramas obsoletos.
3. **Frontmatter fuera del flujo**: no exigía aplicar `00-A-1-frontmatter-PROMPT.md` tras crear o actualizar `00-C-2`, dejando el frontmatter sin garantía de creación o actualización.
4. **Fuente y alcance ambiguos**: no fijaba la precedencia entre `00-B-2` y los archivos `01` a `05`, ni prohibía consultar material fuera de `JS/014-try-catch/04-ejercicio`.
5. **Verificación insuficiente**: no pedía validar Mermaid, primer nodo, secuencia, marcado de pendientes ni ausencia de invenciones.

##Prompt mejorado

```text
Trabaja en la rama `js` (fuente única de `JS/`) y dentro de
`JS/014-try-catch/04-ejercicio/`. El objetivo es crear o actualizar
`requerimiento-y-especificacion/00-C-2-diagrama-de-pasos-seguidos.md`.

Alcance y restricciones:
- No modifiques `00-C-1-diagrama-de-pasos-seguidos-PROMPT.md`, ni los archivos
  `00-A-1`, `00-B-1`, `00-B-2`, `01` a `05` salvo lectura. No toques
  `AGENTS.md` ni las skills.
- No consultes ni modifiques nada fuera de `JS/014-try-catch/04-ejercicio`:
  ni sesiones guardadas, ni análisis de otras prácticas, ni auditorías, ni
  material de otras rutas.
- No ejecutes `05-prompt-mejorado.md`: no implementes la calculadora ni
  escribas código de aplicación. No inventes fechas, commits, aprobaciones ni
  resultados.

Fuentes permitidas: solo archivos presentes en
`JS/014-try-catch/04-ejercicio/requerimiento-y-especificacion/`. Si
`00-B-2-esquema-de-pasos-seguidos.md` contiene una lista de pasos válida, úsala
como secuencia principal; si está vacía, incompleta o ausente, deduce el orden
de `01` a `05` por numeración/nombre y completa con los artefactos 00-B/00-C
existentes. No inventes pasos.

1. Comprobar existencia de `00-C-2`
   - Si `requerimiento-y-especificacion/00-C-2-diagrama-de-pasos-seguidos.md`
     NO existe: créalo con esta estructura base:
       - Frontmatter YAML (se completará/normalizará en el paso 3).
       - `# Diagrama de pasos seguidos`
       - Párrafo de finalidad: contener uno o varios diagramas Mermaid para
         visualizar los pasos seguidos para el desarrollo, comenzando por
         `JS/014-try-catch/04-ejercicio/requerimiento-y-especificacion/01-requerimiento.md`.
       - Una línea en blanco lista para los diagramas generados en el paso 2.
   - Si SÍ existe: continúa con el paso 2 sin borrar el archivo.

2. Actualizar `00-C-2` (instrucciones completas de actualización)
   - Conserva siempre el título `# Diagrama de pasos seguidos`. Conserva el
     párrafo de finalidad; si falta o está incompleto, restáuralo con el texto
     canónico del paso 1.
   - Conserva el frontmatter si existe; su creación/normalización se hace en el
     paso 3. No dupliques frontmatters.
   - Revisa el contenido Mermaid existente: si hay bloques `mermaid` desactualizados,
     incompletos, con nodos huérfanos, orden incorrecto o sintaxis dudosa,
     sustitúyelos por diagramas regenerados. No dejes diagramas obsoletos debajo
     de los nuevos.
   - Regenera al menos un diagrama `flowchart TD` con un nodo por paso, en orden
     cronológico y unido por flechas. El primer nodo debe ser
     `01-requerimiento.md`. Cada nodo debe incluir el nombre del archivo y una
     frase breve de una línea sobre su aportación.
   - Secuencia mínima a representar: `01-requerimiento.md` →
     `02-prompt-para-especificaciones.md` → `03-roles-analisis.md` →
     `04-roles-desarrollo.md` → `05-prompt-mejorado.md` → `00-B-2` (esquema) →
     `00-C-2` (diagrama). Incluye `00-A-1-frontmatter-PROMPT.md` si está
     presente en la carpeta y forma parte del flujo.
   - Marca como pendiente la aprobación de la arquitectura de
     `05-prompt-mejorado.md` en el nodo/etiqueta correspondiente, salvo que
     exista aprobación explícita registrada en archivos de la ruta.
   - Si ayuda a la claridad, añade como máximo un segundo diagrama `flowchart LR`
     separando `Especificación` (`01` a `05`) y `Registro` (`00-A-1`, `00-B-*`,
     `00-C-*`, según existan). No añadas más de dos diagramas.
   - Usa solo bloques de código etiquetados `mermaid`. Etiquetas entrecomilladas
     cuando contengan caracteres especiales. No incluyas JavaScript, HTML
     ejecutable ni enlaces externos.

3. Crear o actualizar frontmatter invocando `00-A-1`
   - Después de crear o actualizar `00-C-2`, aplica las reglas de
     `requerimiento-y-especificacion/00-A-1-frontmatter-PROMPT.md` para crear o
     actualizar el frontmatter YAML de `00-C-2-diagrama-de-pasos-seguidos.md`.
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
   - Comprueba que `00-C-2` existe, empieza por frontmatter YAML válido, contiene
     `# Diagrama de pasos seguidos` y al menos un bloque `mermaid`.
   - Comprueba que el primer nodo del flujo principal es `01-requerimiento.md`,
     que las flechas siguen el orden de la fuente y que la aprobación de `05`
     aparece como pendiente si no hay aprobación explícita.
   - Comprueba que no hay más de dos diagramas, que no aparece material fuera de
     la ruta y que no se han inventado fechas/commits/aprobaciones.
   - Comprueba que el frontmatter de `00-C-2` cumple el esquema de `00-A-1`.
   - Confirma que no se ha creado `06-especificaciones.md` ni código de
     aplicación. Termina con un resumen breve: acción realizada (crear/actualizar),
     diagramas generados y estado de frontmatter.
```

## Cambios principales

- El prompt cubre ambos casos: crear `00-C-2` si no existe (paso 1) y actualizarlo si existe (paso 2) con instrucciones completas y verificables.
- El paso 2 detalla conservación, revisión/regeneración de Mermaid, secuencia mínima, marcado de pendientes, límite de diagramas y reglas de sintaxis.
- El paso 3 invoca explícitamente `00-A-1-frontmatter-PROMPT.md` para crear o actualizar el frontmatter de `00-C-2` tras cualquier cambio.
- Se mantiene la restricción de alcance a `JS/014-try-catch/04-ejercicio`, la prohibición de consultar material externo y la cláusula de no ejecución.
- Se añaden verificaciones concretas de estructura, Mermaid, secuencia, procedencia y frontmatter.
