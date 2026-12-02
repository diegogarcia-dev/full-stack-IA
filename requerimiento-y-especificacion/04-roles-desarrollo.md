---
name: "04-roles-desarrollo.md"
description: "Roles para desarrollar la solución"
creation: "2026-12-01 09:49:13.046709093 +0100"
modified: "2026-12-01 09:49:13.046709093 +0100"
status: "not_started"
tags:
  - "javascript"
  - "javascript/curso"
  - "javascript/js"
  - "javascript/try-catch"
  - "javascript/ejercicio/04"
  - "javascript/requerimiento-y-especificacion"
---
# Roles para desarrollar la solución

Roles que se asumirían para implementar el programa de `01-requerimiento.md`
(calculadora de operaciones con `try-catch-finally` en Node.js) una vez aprobada
la especificación. Cada rol se justifica por una necesidad del desarrollo.

| Rol | Por qué se necesita | Entregable |
|---|---|---|
| **Arquitecto (VSA)** | Añadir una operación o una regla de error debe afectar solo a un slice; la arquitectura vertical por operación garantiza ese aislamiento y requiere la aprobación del usuario antes de programar. | Propuesta de arquitectura aprobada y `src/` organizado por slices. |
| **Ingeniero de dominio** | Las reglas aritméticas y los errores («operando no válido», «división por cero») deben vivir fuera de la consola para probarse sin E/S. | Contrato `Operacion`, validación de operandos y errores de dominio en `src/core/`. |
| **Implementador de slices** | Cada operación es una unidad independiente: separar suma, resta, multiplicación y división reduce el acoplamiento (S) y permite añadir otra sin modificar las existentes (O). | `src/slices/sumar/`, `restar/`, `multiplicar/` y `dividir/`, con un caso de uso por slice. |
| **Ingeniero de infraestructura / CLI** | El enunciado exige un programa Node.js: alguien debe leer los argumentos, convertirlos en operandos y despachar el slice, sin mezclar esa lógica con el cálculo (D). | `index.js` con composición, despacho de operación y bloque `try / catch / finally`. |
| **Presentador / formateador de errores** | Los `catch` no pueden estar vacíos y el usuario debe ver errores comprensibles; centralizar la salida evita repetir `console.log` en cada slice (I). | Adaptador con `mostrarResultado` y `mostrarError`; mensaje final en `finally`. |
| **Ingeniero de pruebas (QA)** | El requisito exige superar pruebas smoke, unitarias y de integración; sin un rol responsable los tres niveles quedarían sin delimitar. | `test/smoke.test.js`, `test/unit.test.js` y `test/integration.test.js`. |
| **Revisor SOLID y de errores** | Es fácil que un slice importe `process` o que un `catch` trague el error original; la revisión garantiza L, D y el uso de `{ cause }`. | Lista de correcciones aplicadas antes de entregar. |

## Cómo se coordinan

1. El **arquitecto** presenta la propuesta y espera la aprobación del usuario.
2. El **ingeniero de dominio** fija contrato, validación y errores.
3. Los **implementadores de slices** escriben un caso de uso por operación.
4. **Infraestructura** y **presentación** conectan la CLI con los slices mediante inyección.
5. **QA** cubre los tres niveles; el **revisor** comprueba SOLID y `try-catch-finally`.
6. Se entregan código, pruebas y un resumen breve, sin crear nueva documentación de especificación.
