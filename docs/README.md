# Documentación del ejercicio 04

Este directorio adopta una versión **ligera/piloto** del plan descrito en
`../knowledge-base/plan-implementacion-documentacion.md`, ajustada a la
naturaleza y dimensiones del proyecto: un ejercicio didáctico de Node.js sobre
`try-catch-finally`, sin equipo distribuido, sin release pública y sin
regulación contractual.

## Alternativa adoptada

**Fase 1 — Piloto (variante pequeña)**, con el mínimo de artefactos que aporta
valor real:

| Artefacto | Uso aquí | Estado |
|---|---|---|
| ADR | Registrar decisiones técnicas relevantes | Adoptado |
| Spec ligera | Definir comportamiento, errores y criterios de aceptación | Adoptado |
| NFR mínimos | Calidad básica: portabilidad, claridad de errores, verificabilidad | Dentro de la spec |
| RFC | Solo si aparece un cambio grande con alternativas reales | Opcional |
| RTM completa | No necesaria; trazabilidad ligera por enlaces | No adoptada |
| PRD/BRD/SLO/SLA | Excesivos para el alcance del ejercicio | No adoptados |

## Estructura

```text
docs/
  README.md
  adr/
    0001-adoptar-documentacion-ligera.md
  specs/
    .gitkeep
  templates/
    adr-template.md
    spec-ligera-template.md
```

## Convenciones

- **Estado:** `Draft`, `Proposed`, `Accepted`, `Superseded`, `Deprecated`.
- **Identificadores:** `ADR-0001`, `REQ-001`, `NFR-001`.
- **Palabras clave:** RFC 2119 (`MUST`, `SHOULD`, `MAY`) cuando se busque precisión.
- **Trazabilidad ligera:** enlazar spec ↔ ADR ↔ pruebas/código cuando existan.
- **Frontmatter:** puede añadirse con `../scripts/frontmatter_md.py` o siguiendo
  `../requerimiento-y-especificacion/00-A-1-frontmatter-PROMPT.md`.

## Criterio de revisión

La documentación se actualiza cuando cambia el comportamiento, una decisión
técnica o un criterio de aceptación. Si un artefacto deja de aportar valor, se
marca como `Deprecated` o se elimina en una revisión explícita.