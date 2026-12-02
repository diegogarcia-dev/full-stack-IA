# ADR-0001: Adoptar documentación ligera de especificaciones

- **Estado:** Accepted
- **Fecha:** 2026-12-01
- **Decisores:** Equipo del ejercicio 04
- **Relacionado:** `../README.md`, `../../knowledge-base/plan-implementacion-documentacion.md`

## Contexto

El ejercicio 04 requiere un programa Node.js con operaciones aritméticas,
manejo de errores con `try-catch-finally`, principios SOLID, propuesta de
arquitectura aprobada por el usuario y pruebas smoke/unitarias/integración. El
material actual está repartido en requerimientos, prompts y roles, pero falta
una estructura documental mínima para especificar decisiones y criterios de
aceptación de forma trazable.

El plan de `knowledge-base/plan-implementacion-documentacion.md` propone varias
alternativas (piloto, consolidación, escalado) y distintos artefactos (ADR,
RFC, PRD, SRS, RTM, SLO, etc.). Hay que elegir una opción proporcional al
alcance del proyecto.

## Decisión

Adoptar la **Fase 1 — Piloto, variante pequeña** dentro de
`JS/014-try-catch/04-ejercicio/docs/`.

Se incluirán:

- **ADR:** para decisiones técnicas relevantes (arquitectura, formato, alcance).
- **Spec ligera:** para requisitos funcionales, errores, NFR mínimos y criterios
  de aceptación.
- **Plantillas:** para crear nuevos ADR y specs con formato consistente.

No se adoptan por ahora PRD, BRD, RFC formal obligatorio, RTM completa, SLO/SLA
ni documentación de gobierno compleja.

## Alternativas consideradas

1. **No documentar formalmente.** Rechazada: el ejercicio ya tiene ambigüedades
   y exige arquitectura aprobada y criterios de prueba.
2. **Adoptar el modelo completo (PRD, BRD, SRS, RFC, ADR, RTM, SLO).** Rechazada:
   exceso de burocracia para un ejercicio didáctico de una sola carpeta.
3. **Solo especificación, sin ADR.** Rechazada: perdería el rationale de
   decisiones como VSA, manejo de errores o formato de frontmatter.
4. **Piloto ligero con ADR + spec + plantillas.** Aceptada: equilibrio entre
   trazabilidad y coste de mantenimiento.

## Consecuencias

### Positivas

- Clarifica decisiones y criterios de aceptación antes de implementar.
- Deja plantillas reutilizables para otros ejercicios.
- Mantiene la documentación cerca del código y del requerimiento.

### Negativas / Costes

- Añade un mínimo de mantenimiento documental.
- La trazabilidad será ligera, no exhaustiva.
- Si el ejercicio crece, puede ser necesario escalar a RFC o RTM.

## Seguimiento

- Crear specs en `docs/specs/` cuando se definan requisitos implementables.
- Registrar nuevas decisiones relevantes como `ADR-0002`, `ADR-0003`, etc.
- Revisar esta decisión si el alcance supera el ejercicio individual.