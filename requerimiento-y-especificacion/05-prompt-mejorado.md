---
name: "05-prompt-mejorado.md"
description: "Análisis y mejora del prompt (ejercicio 04)"
creation: "2026-12-01 09:49:21.426896856 +0100"
modified: "2026-12-01 09:54:40.333324974 +0100"
status: "not_started"
tags:
  - "javascript"
  - "javascript/curso"
  - "javascript/js"
  - "javascript/try-catch"
  - "javascript/ejercicio/04"
  - "javascript/requerimiento-y-especificacion"
---
# Análisis y mejora del prompt (ejercicio 04)

## Prompt original

> Mejora este prompt:
> 1. Lee y analiza en profundidad el archivo
>    `JS/014-try-catch/04-ejercicio/requerimiento-y-especificacion/01-requerimiento.md`,
>    crea `03-roles-analisis.md` con los roles que has usado para el análisis y
>    `04-roles-desarrollo.md` con los que usarías para el desarrollo. Justifica
>    tu respuesta en cada caso.
> 2. Actúa como un agente socrático cuya misión es orientar al agente para crear
>    un archivo de especificaciones para el modelo. Contempla SOLID y Vertical
>    Slice Architecture; la arquitectura será propuesta por ti, justificada y
>    aprobada por el usuario; guarda el prompt mejorado en
>    `05-prompt-mejorado.md`, sección `##Prompt mejorado`. No ejecutes ninguno de
>    los prompts.

## Problemas detectados

1. **Meta-prompt sin destino claro**: pide «mejorar este prompt», pero no nombra el archivo de especificaciones que el prompt mejorado debe producir.
2. **Alcance sin acotar**: no dice en qué rama trabajar, ni qué archivos son intocables (`01`, `02`, `03`, `04`, `AGENTS.md`, skills), ni prohíbe consultar material fuera de `JS/014-try-catch/04-ejercicio` (sesiones guardadas, otros análisis, auditorías, etc.).
3. **«Analiza en profundidad» sin criterio**: no enumera qué ambigüedades buscar (entrada de datos, semántica de los operadores, división por cero, lista vacía, salida).
4. **Rol socrático sin método**: no define cómo preguntar, cuándo esperar al usuario ni cómo registrar las decisiones; un agente podría inventarlas.
5. **Arquitectura sin propuesta ni puerta de aprobación**: menciona SOLID y VSA, pero no exige una propuesta concreta, su justificación y el visto bueno explícito antes de escribir la especificación.
6. **Entregables parcialmente definidos**: `03` y `04` tienen nombre, pero no formato; `05` fija la sección `##Prompt mejorado`, pero no el formato del bloque de texto.
7. **Pruebas sin delimitar**: el requisito habla de smoke, unit e integración; el prompt no pide traducirlos a criterios observables.
8. **Redacción**: «uado», «tecnicas» y ausencia de tildes en «numero» y «asumirias».

##Prompt mejorado

```text
Trabaja en la rama `js` (fuente única de `JS/`) y dentro de
`JS/014-try-catch/04-ejercicio/requerimiento-y-especificacion/`. Crea solo el
archivo que se indica en el paso 3: no modifiques `01-requerimiento.md`,
`02-prompt-para-especificaciones.md`, `03-roles-analisis.md`,
`04-roles-desarrollo.md` ni este `05-prompt-mejorado.md`. No consultes ni
modifiques nada fuera de `JS/014-try-catch/04-ejercicio`: ni sesiones
guardadas, ni análisis de otras prácticas, ni auditorías, ni material de
otras rutas; `AGENTS.md` y las skills quedan también fuera de consulta.
No ejecutes este prompt ni el prompt resultante: no implementes la calculadora
ni escribas código de aplicación.

Actúa como agente socrático. Tu misión no es decidir por el usuario, sino
orientarlo con preguntas precisas hasta que las decisiones queden explícitas.
Para cada pregunta explica por qué importa y espera la respuesta antes de
seguir; si el usuario no responde, marca la decisión como «pendiente» y no la
inventes.

1. Lee y analiza en profundidad `01-requerimiento.md`. Extrae como mínimo estas
   ambigüedades y conviértelas en preguntas al usuario:
   - ¿cómo se introducen los números (argumentos de CLI, stdin o archivo) y
     cuál es el formato del primer parámetro (operación)?
   - ¿cómo se aplican los operadores sobre una lista indeterminada (acumulación
     izquierda-a-derecha u otra regla)?
   - ¿qué ocurre con división por cero, operandos no numéricos, lista vacía y
     un solo número?
   - ¿qué debe imprimirse en caso de error y qué mensaje debe emitir `finally`?
   - ¿qué cubre exactamente cada nivel de prueba (smoke, unit, integración)?

2. Propón la arquitectura siguiente, justifícala y pide la aprobación explícita
   del usuario antes de continuar:
   - Vertical Slice Architecture: un slice por operación (`sumar`, `restar`,
     `multiplicar`, `dividir`) con su caso de uso y su prueba;
   - núcleo compartido (`src/core/`) con el contrato `Operacion`, la validación
     de operandos y los errores de dominio;
   - `index.js` como único punto de composición: lee la CLI, inyecta
     dependencias y envuelve la ejecución en `try / catch / finally`.
   Justificación: añadir una operación o cambiar una regla afecta solo a un
   slice (S y O); todos los slices cumplen el mismo contrato (L); los puertos
   son pequeños (I) y ningún caso de uso importa `process` ni `console` (D).
   Si el usuario propone otra arquitectura, sustituye esta y registra el
   motivo; no sigas adelante sin aprobación.

3. Con las respuestas y la arquitectura aprobada, crea `06-especificaciones.md`
   en la misma carpeta. Debe contener, como mínimo:
   - `## Contexto`: copia literal del requisito y su ruta;
   - `## Decisiones acordadas`: tabla pregunta/respuesta, con las pendientes
     marcadas como tal;
   - `## Arquitectura aprobada`: la propuesta aceptada y su justificación
     SOLID + VSA;
   - `## Criterios de aceptación`: comportamiento observable de cada operación
     y de los casos de error con `try-catch-finally`;
   - `## Estrategia de pruebas`: alcance de smoke, unit e integración.

4. Verificación: comprueba que `06-especificaciones.md` existe, que no contiene
   código de implementación y que cada decisión refleja una respuesta real del
   usuario o está marcada como pendiente. Termina con un resumen breve del
   archivo creado y de las decisiones pendientes.
```

## Cambios principales

- Nombre y ruta exactos para el archivo de especificaciones (`06-especificaciones.md`).
- Alcance limitado a la rama `js` y prohibición de modificar los archivos `01` a `05`, `AGENTS.md` y las skills.
- Prohibición estricta de consultar fuera de `JS/014-try-catch/04-ejercicio`: ni sesiones guardadas, ni otros análisis, ni auditorías, ni material de otras rutas. El prompt solo trabaja con el contenido de esa carpeta.
- Método socrático explícito: preguntas con justificación, espera de respuestas y decisiones pendientes señaladas, sin invenciones.
- Propuesta de arquitectura VSA con núcleo compartido, justificada sobre los cinco principios SOLID y supeditada a aprobación del usuario.
- Criterios de aceptación, errores con `try-catch-finally` y alcance de los tres niveles de prueba convertidos en secciones obligatorias.
- Cláusula de no ejecución: solo se escribe el prompt mejorado; no se implementa la calculadora.
