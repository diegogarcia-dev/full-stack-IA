# Análisis y mejora del prompt: diagrama de pasos seguidos

## Encargo original

> # Diagrama de pasos seguidos
>
> La finalidad de este archivo es que contenga uno o varios diagramas mermaid
> para visualizar los pasos seguidos para el desarrollo de esta aplicacion
> comenzando por el primero de ellos
> `JS/014-try-catch/04-ejercicio/requerimiento-y-especificacion/01-requerimiento.md`

## Problemas detectados

1. **Sin diagramas**: el archivo solo enuncia su finalidad; no contiene ningún bloque Mermaid ni un lugar reservado para él.
2. **«Uno o varios» sin criterio**: no dice cuándo basta un diagrama ni cuándo conviene varios, ni qué tipo de diagrama usar.
3. **Fuente sin declarar**: no indica si los pasos se toman del esquema `00-B-2` o de los archivos `01` a `05`; un agente podría inventar pasos.
4. **Alcance sin delimitar**: no prohíbe consultar material externo a la ruta (sesiones guardadas, otros análisis, auditorías, etc.) ni protege los archivos vecinos.
5. **Resultado no verificable**: no define nodos, orden, etiquetas ni cómo representar la aprobación pendiente de la arquitectura de `05`.
6. **Sin reglas de conservación**: no pide mantener el título y el párrafo de finalidad ya presentes en `00-C-2`.

##Prompt mejorado

```text
Trabaja en la rama `js` (fuente única de `JS/`) y dentro de
`JS/014-try-catch/04-ejercicio/`. Completa únicamente
`requerimiento-y-especificacion/00-C-2-diagrama-de-pasos-seguidos.md`.
No modifiques `00-C-1-diagrama-de-pasos-seguidos-PROMPT.md`, los archivos
`00-B-1`, `00-B-2`, `01` a `05`, `AGENTS.md` ni las skills. No consultes ni
modifiques nada fuera de `JS/014-try-catch/04-ejercicio`: ni sesiones guardadas,
ni análisis de otras prácticas, ni auditorías, ni material de otras rutas.
No ejecutes este prompt ni el de `05-prompt-mejorado.md`: no implementes la
calculadora ni escribas código de aplicación.

1. Conserva tal cual el título `# Diagrama de pasos seguidos` y el párrafo de
   finalidad de `00-C-2`. Añade debajo los diagramas, sin alterar ese texto.

2. Usa como única fuente los archivos de
   `JS/014-try-catch/04-ejercicio/requerimiento-y-especificacion/`. Si
   `00-B-2-esquema-de-pasos-seguidos.md` contiene la lista de pasos, úsala como
   secuencia; si está vacía, deduce el orden de `01` a `05` por su numeración.
   No inventes fechas, commits, aprobaciones ni resultados.

3. Crea un primer diagrama `flowchart TD` con un nodo por paso, en orden
   cronológico y unido por flechas. El primer nodo debe ser
   `01-requerimiento.md`. Etiqueta cada nodo con el nombre del archivo y una
   frase breve de una línea sobre su aportación. La secuencia mínima es:
   `01-requerimiento.md` → `02-prompt-para-especificaciones.md` →
   `03-roles-analisis.md` → `04-roles-desarrollo.md` →
   `05-prompt-mejorado.md` → `00-B-2` (esquema) → `00-C-2` (diagrama).

4. Marca la aprobación de la arquitectura de `05-prompt-mejorado.md` como
   pendiente en el nodo correspondiente. Si necesitas un segundo diagrama,
   usa un `flowchart LR` que separe dos grupos: `Especificación` (archivos
   `01` a `05`) y `Registro` (`00-B-2` y `00-C-2`). No añadas más de dos
   diagramas. Usa bloques de código etiquetados como `mermaid`; no incluyas
   código JavaScript ni enlaces a archivos externos.

5. Verificación: comprueba que la sintaxis Mermaid es válida (nodos, flechas
   y etiquetas entrecomilladas), que el primer nodo es `01-requerimiento.md`,
   que la numeración y las flechas siguen el orden de la fuente y que no
   aparece material de fuera de la ruta. Confirma que no se ha creado
   `06-especificaciones.md` ni código de aplicación. Termina con un resumen
   breve de los diagramas añadidos.
```

## Cambios principales

- Entregable único y ruta exacta: `00-C-2-diagrama-de-pasos-seguidos.md`, sin tocar el propio prompt ni los archivos vecinos.
- Prohibición estricta de consultar fuera de `JS/014-try-catch/04-ejercicio` (sesiones guardadas, otros análisis, auditorías, etc.).
- Fuente declarada: el esquema `00-B-2` si está completo; si no, la numeración de `01` a `05`, sin fechas ni datos inventados.
- Formato definido: uno o dos diagramas `flowchart`, primer nodo `01-requerimiento.md`, etiquetas breves y aprobación pendiente señalizada.
- Reglas de conservación del título y el párrafo de finalidad existentes.
- Cláusula de no ejecución: solo se escriben los diagramas; no se implementa la calculadora.
