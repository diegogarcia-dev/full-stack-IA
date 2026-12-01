# Análisis y mejora del prompt: esquema de pasos seguidos

## Encargo original

> # Esquema de pasos seguidos
>
> La finalidad de este archivo es que funcione como un registro cronologico de
> todos los pasos seguidos para el desarrollo de esta aplicacion comenzando por
> el primero de ellos
> `JS/014-try-catch/04-ejercicio/requerimiento-y-especificacion/01-requerimiento.md`
>
> ## Lista de pasos seguidos

## Problemas detectados

1. **Plantilla vacía**: `## Lista de pasos seguidos` no contiene ninguna entrada; el encargo no explica qué información debe tener cada paso.
2. **«Cronológico» sin criterio**: no define si el orden es por fecha, por creación de archivos o por dependencia; como los archivos no aportan fechas verificables, inventarlas sería una fabricación.
3. **Alcance sin delimitar**: no dice qué pasos cuentan, qué hacer con los pendientes (la arquitectura de `05` sigue sin aprobación) ni prohíbe consultar material externo a la ruta.
4. **Formato sin definir**: no especifica campos por entrada ni nivel de detalle, por lo que el resultado no sería verificable.
5. **Sin reglas de conservación**: no indica que deban mantenerse el título, el párrafo de finalidad y el encabezado ya presentes en `00-B-2`.

##Prompt mejorado

```text
Trabaja en la rama `js` (fuente única de `JS/`) y dentro de
`JS/014-try-catch/04-ejercicio/`. Completa únicamente
`requerimiento-y-especificacion/00-B-2-esquema-de-pasos-seguidos.md`.
No modifiques `00-B-1-esquema-de-pasos-seguidos-PROMPT.md`, los archivos `01` a
`05` de esa carpeta, `AGENTS.md` ni las skills. No consultes ni modifiques nada
fuera de `JS/014-try-catch/04-ejercicio`: ni sesiones guardadas, ni análisis de
otras prácticas, ni auditorías, ni material de otras rutas. No ejecutes este
prompt ni el de `05-prompt-mejorado.md`: no implementes la calculadora ni
escribas código de aplicación.

1. Conserva tal cual el título `# Esquema de pasos seguidos`, el párrafo de
   finalidad y el encabezado `## Lista de pasos seguidos` de `00-B-2`. Sustituye
   solo el espacio en blanco que sigue a ese encabezado por la lista.

2. Usa como única fuente los archivos de
   `JS/014-try-catch/04-ejercicio/requerimiento-y-especificacion/`: `01`, `02`,
   `03`, `04` y `05`. No inventes fechas, commits, aprobaciones ni resultados.
   El orden cronológico se deduce de la secuencia documentada de los archivos.

3. Escribe una lista numerada en orden cronológico, empezando por
   `01-requerimiento.md`. Cada entrada tendrá estos campos:
   - `Paso N. <archivo>: <qué aportó al desarrollo>`
   - `Entrada: ...`
   - `Salida: ...`
   - `Estado: completado | pendiente (motivo)`
   Deja una línea en blanco entre entradas. Incluye como último paso la
   creación de este esquema (`00-B-2`) y marca como pendiente la aprobación de
   la arquitectura registrada en `05-prompt-mejorado.md`.

4. La lista debe cubrir, como mínimo: `01-requerimiento.md` (enunciado:
   operaciones, `try-catch-finally`, pruebas y Node.js),
   `02-prompt-para-especificaciones.md` (encargo de mejorar el prompt),
   `03-roles-analisis.md` (roles de análisis justificados),
   `04-roles-desarrollo.md` (roles de desarrollo justificados),
   `05-prompt-mejorado.md` (prompt socrático con SOLID y VSA, a la espera de
   aprobación) y `00-B-2` (registro cronológico).

5. Verificación: comprueba que la primera entrada es `01-requerimiento.md`, que
   los números son consecutivos, que no aparece material de fuera de la ruta y
   que no se ha creado `06-especificaciones.md` ni código de aplicación.
   Termina con un resumen breve del archivo completado.
```

## Cambios principales

- Entregable único y ruta exacta: `00-B-2-esquema-de-pasos-seguidos.md`, sin tocar el propio prompt ni los archivos `01` a `05`.
- Prohibición estricta de consultar fuera de `JS/014-try-catch/04-ejercicio` (sesiones guardadas, otros análisis, auditorías, etc.).
- Cronología definida por la secuencia de archivos, sin fechas ni datos inventados, con estados `completado` o `pendiente`.
- Formato verificable por entrada: archivo, aportación, entrada, salida y estado, con numeración consecutiva.
- Reglas de conservación del título, el párrafo de finalidad y el encabezado existentes.
- Cláusula de no ejecución: solo se completa el esquema; no se implementa la calculadora.
