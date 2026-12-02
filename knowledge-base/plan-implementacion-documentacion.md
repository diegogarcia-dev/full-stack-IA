# Plan para implementar documentación de especificaciones en cualquier proyecto

Este plan describe cómo introducir, de forma gradual y sostenible, una práctica
de documentación de especificaciones (ADR, RFC, SRS, NFR, etc.) en un proyecto
de software. Está pensado para adaptarse a proyectos pequeños, medianos o
grandes.

## 1. Objetivo

Establecer un sistema documental mínimo que permita:

- Tomar decisiones trazables.
- Especificar requisitos verificables antes de implementar.
- Reducir ambigüedad entre negocio, producto, ingeniería y QA.
- Mantener la documentación viva, versionada y cercana al código.

## 2. Principios de implementación

1. **Empezar pequeño.** No crear todos los artefactos el primer día; introducir
   solo los que resuelven un dolor real.
2. **Documentar decisiones, no burocracia.** Cada documento debe tener un
   propietario, un propósito y un disparador claro.
3. **Versionar junto al código.** Preferir Markdown en el repositorio, revisado
   por pull/merge request.
4. **Verificabilidad.** Requisitos y criterios con lenguaje observable; usar RFC
   2119 cuando aporte precisión.
5. **Trazabilidad ligera.** Vincular requisito → decisión → diseño → prueba →
   cambio, sin crear matrices imposibles de mantener.
6. **Evolución controlada.** Los documentos tienen estado: borrador, aprobado,
   obsoleto, reemplazado.

## 3. Diagnóstico inicial (Semana 0)

### 3.1 Preguntas de evaluación

| Pregunta | Señal de necesidad |
|---|---|
| ¿Se repiten discusiones técnicas ya decididas? | Falta ADR |
| ¿Los cambios grandes llegan sin diseño revisado? | Falta RFC/TDD |
| ¿QA descubre ambigüedades tarde? | Falta SRS/FSD/BDD |
| ¿No se sabe por qué existe un requisito? | Falta BRD/PRD/RTM |
| ¿Hay incidentes por calidad no definida? | Falta NFR/SLI/SLO |
| ¿Nadie sabe quién aprueba qué? | Falta RACI/DoR/DoD |

### 3.2 Inventario mínimo

- Repositorio y estructura actual.
- Stakeholders: producto, ingeniería, QA, operaciones, seguridad, negocio.
- Tipos de cambio: bugfix, feature, cambio arquitectónico, cambio contractual.
- Herramientas disponibles: Git, CI, wiki, gestor de incidencias, Obsidian/IDE.

### 3.3 Entregable

Un diagnóstico de una página con: dolores, artefactos candidatos, responsables
propuestos y alcance del piloto.

## 4. Diseño del sistema documental

### 4.1 Estructura de carpetas sugerida

```text
docs/
  README.md
  adr/
    0001-use-vertical-slice.md
    template.md
  rfc/
    0001-frontmatter-automation.md
    template.md
  specs/
    prd/
    brd/
    srs/
    fsd/
  design/
    hld/
    lld/
    tdd/
  quality/
    nfr.md
    slo.md
  traceability/
    rtm.md
  templates/
  glossary.md
```

Para proyectos pequeños, puede reducirse a:

```text
docs/
  adr/
  rfc/
  specs/
  templates/
```

### 4.2 Convenciones

| Elemento | Convención recomendada |
|---|---|
| Nombres | `NNNN-titulo-corto.md` para ADR/RFC; nombres estables para specs |
| Estado | `Draft`, `Proposed`, `Accepted`, `Approved`, `Superseded`, `Deprecated` |
| Identificadores | `REQ-001`, `NFR-001`, `ADR-001`, `RFC-001` |
| Idioma | Uno principal; glosario EN/ES si el equipo es bilingüe |
| Palabras clave | RFC 2119: MUST/SHOULD/MAY, definidas en el documento |
| Metadatos | Frontmatter YAML: título, estado, fecha, autores, tags, relacionados |

### 4.3 Plantillas mínimas

**ADR**
- Estado
- Contexto
- Decisión
- Alternativas consideradas
- Consecuencias
- Referencias

**RFC**
- Resumen
- Problema
- No objetivos
- Propuesta
- Alternativas
- Riesgos y mitigaciones
- Plan de implementación/rollout
- Preguntas abiertas

**SRS/FSD**
- Contexto y alcance
- Requisitos funcionales (`REQ-*`)
- Requisitos no funcionales (`NFR-*`)
- Casos de error
- Criterios de aceptación
- Trazabilidad

## 5. Roles y responsabilidades (RACI)

| Artefacto | Responsible | Accountable | Consulted | Informed |
|---|---|---|---|---|
| PRD/BRD | Product/Business Analyst | Product Owner | Ingeniería, QA, Negocio | Equipo |
| SRS/FSD | Analista/Ingeniería | Product Owner o Tech Lead | QA, UX, Seguridad | Equipo |
| RFC | Autor técnico | Tech Lead/Arquitecto | Equipo afectado | Stakeholders |
| ADR | Autor técnico | Arquitecto/Tech Lead | Equipo | Organización técnica |
| TDD/HLD/LLD | Ingeniería | Tech Lead | QA, Ops, Seguridad | Equipo |
| NFR/SLO | Ingeniería/Ops | Tech Lead | Producto, Seguridad | Equipo |
| RTM | QA/Ingeniería | Responsable de entrega | Producto | Auditoría/Equipo |

> Regla: un solo Accountable por artefacto o decisión.

## 6. Flujo de trabajo

### 6.1 Flujo recomendado

1. **Intake**: se detecta necesidad (feature, riesgo, deuda, incidente).
2. **Clasificación**: se decide el artefacto adecuado.
   - Cambio grande/reversible costoso → RFC.
   - Decisión arquitectónica tomada → ADR.
   - Comportamiento de producto/sistema → PRD/SRS/FSD.
   - Calidad operativa → NFR/SLO.
3. **Borrador**: autor crea documento desde plantilla.
4. **Revisión**: comentarios asíncronos o reunión corta; se registran decisiones.
5. **Aprobación**: el Accountable cambia estado.
6. **Implementación**: tareas enlazadas al documento.
7. **Verificación**: pruebas y evidencia enlazadas a requisitos.
8. **Cierre**: estado actualizado; si se reemplaza, marcar `Superseded` y enlazar.

### 6.2 Disparadores

| Disparador | Artefacto |
|---|---|
| Nueva feature con impacto en usuario | PRD + SRS/FSD |
| Cambio de arquitectura o dependencia clave | RFC → ADR |
| Requisito de rendimiento/seguridad/disponibilidad | NFR + SLO/SLI |
| Regla de negocio compleja o regulada | BRD + RTM |
| Criterios de aceptación ambiguos | BDD/Gherkin |

## 7. Integración con el ciclo de desarrollo

### 7.1 Control de versiones

- Documentos en el mismo repositorio que el código cuando sea posible.
- Cambios por PR con revisión.
- Referencias cruzadas: `Refs: ADR-0003`, `Implements: REQ-012`.

### 7.2 Definition of Ready / Done

**DoR sugerida**
- Problema y alcance definidos.
- Criterios de aceptación escritos.
- NFR relevantes identificados.
- Dependencias y riesgos conocidos.

**DoD sugerida**
- Implementación completada.
- Pruebas relevantes pasando.
- Documentación/spec actualizada.
- ADR/RFC actualizados si hubo decisión relevante.
- Trazabilidad mínima registrada.

### 7.3 Automatización útil

- Lint de Markdown y enlaces rotos.
- Validación de frontmatter.
- Plantillas en `docs/templates/`.
- Comprobación CI: todo ADR/RFC nuevo tiene estado y propietario.
- Generación de índice de documentos.

## 8. Plan de adopción por fases

### Fase 1 — Piloto (2-4 semanas)

- Elegir 1 equipo o 1 flujo crítico.
- Introducir solo **ADR + plantilla de spec ligera**.
- Documentar 3 decisiones reales y 1 especificación.
- Medir: tiempo de revisión, ambigüedades encontradas, reutilización.

### Fase 2 — Consolidación (1-2 meses)

- Añadir RFC para cambios grandes y NFR básicos.
- Definir DoR/DoD documental.
- Crear glosario y convenciones de estado/IDs.
- Capacitar al equipo con ejemplos buenos y malos.

### Fase 3 — Escalado (trimestral)

- Incorporar RTM ligera o enlaces automatizados.
- Añadir BDD/Gherkin donde el negocio lo necesite.
- Revisar métricas y podar artefactos que no aporten valor.
- Auditar documentos obsoletos.

## 9. Métricas de éxito

| Métrica | Qué indica | Señal de alerta |
|---|---|---|
| % de cambios grandes con RFC/ADR | Adopción de gobernanza | Decisiones importantes sin registro |
| Defectos por ambigüedad de requisito | Calidad de especificación | Re-trabajo frecuente |
| Tiempo desde propuesta a decisión | Agilidad del proceso | RFC estancados |
| % de requisitos con criterio de aceptación | Verificabilidad | Requisitos vagos |
| Documentos obsoletos | Salud documental | Specs sin mantenimiento |

## 10. Riesgos y mitigaciones

| Riesgo | Mitigación |
|---|---|
| Sobredocumentación | Empezar por artefactos de mayor dolor; revisar valor trimestral |
| Documentos desactualizados | Versionar con código, owner, estado y revisión periódica |
| Lenguaje ambiguo | Usar RFC 2119, ejemplos, casos de error y criterios verificables |
| Aprobaciones difusas | Matriz RACI con un solo Accountable |
| Resistencia del equipo | Plantillas cortas, automatización y evidenciar beneficio |
| Trazabilidad manual costosa | Empezar con enlaces simples antes de RTM completa |

## 11. Checklist de arranque

- [ ] Crear `docs/` y `docs/templates/`.
- [ ] Definir estados y convenciones de ID.
- [ ] Publicar plantillas ADR, RFC y spec ligera.
- [ ] Asignar owners y Accountables.
- [ ] Definir DoR/DoD documental.
- [ ] Elegir piloto y plazo.
- [ ] Medir resultados y ajustar.

## 12. Resultado esperado

Al final del piloto, el proyecto debe ser capaz de responder:

- ¿Qué se va a construir y por qué? (PRD/SRS)
- ¿Cómo se va a construir? (TDD/HLD/LLD)
- ¿Por qué se tomó esta decisión? (ADR/RFC)
- ¿Cómo se verifica? (BDD/RTM/DoD)
- ¿Qué calidad se exige? (NFR/SLI/SLO)