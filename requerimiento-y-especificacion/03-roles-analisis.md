---
name: "03-roles-analisis.md"
description: "Roles para el análisis del requerimiento"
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
# Roles para el análisis del requerimiento

Roles asumidos para analizar en profundidad
`JS/014-try-catch/04-ejercicio/requerimiento-y-especificacion/01-requerimiento.md`.
Cada rol se justifica por una necesidad concreta del encargo.

| Rol | Por qué se necesita | Resultado del análisis |
|---|---|---|
| **Analista de requisitos** | El enunciado es una lista de viñetas sin criterios de aceptación: «un número indeterminado de números» no dice cómo se introducen, cuántos ni en qué orden se operan. Este rol convierte cada viñeta en una pregunta verificable. | Lista de ambigüedades y decisiones pendientes: entrada de datos, operadores, división por cero y formato de salida. |
| **Experto en dominio (calculadora)** | Da por supuesta la semántica aritmética: evaluación izquierda-a-derecha, división entre cero, entradas no numéricas y lista vacía. Sin este rol el prompt mejorado heredaría esas lagunas. | Reglas de cálculo y casos límite formulados como preguntas al usuario. |
| **Agente socrático / facilitador** | El encargo pide orientar, no decidir: las respuestas deben surgir del usuario. Este rol evita inventar decisiones y garantiza que cada elección quede registrada como aprobada o pendiente. | Secuencia de preguntas socráticas y registro de aprobaciones. |
| **Arquitecto (SOLID y Vertical Slice Architecture)** | El propio encargo exige ambos enfoques; analizar su impacto antes de escribir el prompt evita contradecirlos después. | Propuesta de cuatro slices verticales más un núcleo compartido, con justificación. |
| **Estratega de pruebas / QA** | «Smoke, unitarios e integración» son etiquetas sin alcance: este rol delimita qué se comprueba en cada nivel para un programa de consola. | Mapa de pruebas: smoke (arranque y CLI), unit (cada operación y sus errores), integración (CLI + slices + núcleo). |
| **Prompt engineer / documentador** | El entregable es un prompt reutilizable, no una solución: convierte el análisis en instrucciones con rutas, nombres y restricciones explícitas, y vigila que no se ejecute el prompt resultante. | `05-prompt-mejorado.md` con la sección `##Prompt mejorado`. |

## Cómo se coordinan

1. El **analista de requisitos** y el **experto en dominio** extraen las lagunas del enunciado.
2. El **agente socrático** transforma cada laguna en una pregunta y recoge la respuesta del usuario.
3. El **arquitecto** propone la estructura (VSA + SOLID) y la somete a aprobación.
4. El **estratega de pruebas** traduce los tres niveles de test en criterios observables.
5. El **prompt engineer** escribe el prompt mejorado sin ejecutarlo.
