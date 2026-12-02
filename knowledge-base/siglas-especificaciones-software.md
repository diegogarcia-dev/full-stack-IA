# Siglas en especificaciones de desarrollo de software (EN/ES)

Referencia de nivel intermedio/alto para leer y escribir documentación técnica.
Cada entrada incluye: sigla, nombre en inglés y español, explicación, casos de
uso, artefactos típicos y relaciones con otras siglas.

> Nota: algunas siglas son polisémicas (p. ej. `TDD`, `SLA`). El significado
> depende del contexto; aquí se prioriza el uso en especificación y documentación
> de software.

## Índice rápido

| Sigla | Inglés | Español | Foco principal |
|---|---|---|---|
| ADR | Architecture Decision Record | Registro de decisión de arquitectura | Decisiones técnicas y su rationale |
| RFC | Request for Comments | Solicitud de comentarios | Propuesta técnica sometida a revisión |
| PRD | Product Requirements Document | Documento de requisitos de producto | Qué problema resolver y por qué |
| BRD | Business Requirements Document | Documento de requisitos de negocio | Necesidades y objetivos de negocio |
| SRS | Software Requirements Specification | Especificación de requisitos de software | Requisitos funcionales/no funcionales verificables |
| FSD / FRD | Functional Specification / Functional Requirements Document | Especificación funcional / Documento de requisitos funcionales | Comportamiento funcional detallado |
| TDD | Technical Design Document | Documento de diseño técnico | Cómo se implementará la solución |
| HLD | High-Level Design | Diseño de alto nivel | Arquitectura y componentes principales |
| LLD | Low-Level Design | Diseño de bajo nivel | Detalle interno, clases, interfaces, datos |
| NFR | Non-Functional Requirement | Requisito no funcional | Calidad: rendimiento, seguridad, disponibilidad |
| SLI | Service Level Indicator | Indicador de nivel de servicio | Métrica observada |
| SLO | Service Level Objective | Objetivo de nivel de servicio | Meta interna sobre un SLI |
| SLA | Service Level Agreement | Acuerdo de nivel de servicio | Compromiso contractual/externo |
| API | Application Programming Interface | Interfaz de programación de aplicaciones | Contrato de interacción entre sistemas |
| OpenAPI | OpenAPI Specification | Especificación OpenAPI | Contrato formal de API HTTP |
| C4 | Context, Containers, Components, Code | Contexto, contenedores, componentes, código | Modelo de diagramas arquitectónicos |
| UML | Unified Modeling Language | Lenguaje unificado de modelado | Modelado visual de software |
| BDD | Behavior-Driven Development | Desarrollo guiado por comportamiento | Especificación ejecutable por comportamiento |
| Gherkin | Gherkin | Gherkin | Lenguaje Given/When/Then para escenarios |
| DoR | Definition of Ready | Definición de preparado | Criterio para empezar trabajo |
| DoD | Definition of Done | Definición de hecho | Criterio para considerar trabajo terminado |
| RACI | Responsible, Accountable, Consulted, Informed | Responsable, Aprobador, Consultado, Informado | Matriz de responsabilidades |
| RTM | Requirements Traceability Matrix | Matriz de trazabilidad de requisitos | Trazar requisito ↔ diseño ↔ prueba ↔ entrega |
| RFC 2119 | RFC 2119 Keywords | Palabras clave RFC 2119 | Semántica MUST/SHOULD/MAY en specs |

### Normas ISO/IEC/IEEE relacionadas

| Norma | Nombre (EN/ES) | Foco en especificaciones |
|---|---|---|
| ISO/IEC/IEEE 29148 | Requirements engineering / Ingeniería de requisitos | Estructura y calidad de requisitos/SRS |
| ISO/IEC/IEEE 12207 | Software life cycle processes / Procesos del ciclo de vida del software | Procesos, documentación y trazabilidad |
| ISO/IEC/IEEE 15288 | System life cycle processes / Procesos del ciclo de vida del sistema | Visión de sistema, stakeholders, ciclo de vida |
| ISO/IEC 25010 | SQuaRE - System and software quality models / Modelos de calidad | Taxonomía de NFR/calidad |
| ISO/IEC/IEEE 42010 | Architecture description / Descripción de arquitectura | Vistas, viewpoints y descripción arquitectónica |
| ISO/IEC/IEEE 24765 | Systems and software engineering vocabulary / Vocabulario | Terminología consistente |
| ISO/IEC/IEEE 15289 | Content of life-cycle information items / Contenido de ítems de información | Contenido esperado de documentos |
| ISO/IEC 27001 | Information security management systems / Gestión de seguridad de la información | Requisitos/controles de seguridad |

---

## 1. ADR — Architecture Decision Record / Registro de decisión de arquitectura

**Qué es.** Documento breve e inmutable en la práctica (se sustituye por otro ADR,
no se reescribe silenciosamente) que captura una decisión arquitectónica
importante, su contexto, las opciones consideradas, la decisión tomada y sus
consecuencias.

**Nivel intermedio/alto.** Un ADR no es un acta de reunión: es un artefacto de
gobernanza técnica. Debe permitir que un equipo futuro entienda *por qué* se
eligió una opción cuando el contexto original ya no esté presente. La madurez
está en registrar trade-offs, restricciones, consecuencias negativas aceptadas y
condiciones de reversión.

**Estructura típica.** Título, estado (`Proposed`, `Accepted`, `Superseded`,
`Deprecated`), contexto, decisión, alternativas consideradas, consecuencias,
referencias.

**Casos de uso.**
- Elegir Vertical Slice Architecture frente a capas tradicionales.
- Decidir usar `stat` del sistema frente a una librería de metadatos.
- Registrar por qué no se usa una base de datos en un ejercicio didáctico.
- Documentar una excepción a una regla de seguridad o rendimiento.

**Relación.** Alimenta HLD/TDD; se referencia desde RFC; puede justificar NFR.

## 2. RFC — Request for Comments / Solicitud de comentarios

**Qué es.** Propuesta técnica escrita para revisión colaborativa antes de tomar
una decisión o implementar un cambio significativo. En ingeniería de software,
el término se usa por analogía con los RFC de IETF, pero el proceso es interno.

**Nivel intermedio/alto.** Un buen RFC define problema, alcance, no-objetivos,
diseño propuesto, alternativas, riesgos, plan de rollout, compatibilidad y
criterios de aceptación. Su valor no es “tener un documento”, sino reducir el
costo de descubrir desacuerdos antes de codificar.

**Casos de uso.**
- Proponer un nuevo formato de frontmatter para todo el repositorio.
- Evaluar migración de CommonJS a ESM.
- Diseñar una API pública antes de implementarla.
- Introducir un cambio incompatible con plan de deprecación.

**Relación.** Puede terminar en uno o varios ADR; referencia SRS/NFR; genera tareas.

## 3. PRD — Product Requirements Document / Documento de requisitos de producto

**Qué es.** Documento orientado a producto que describe el problema del usuario,
objetivos, alcance, métricas de éxito, personas/escenarios y requisitos de alto
nivel.

**Nivel intermedio/alto.** El PRD responde “qué valor entregamos y cómo sabremos
que funcionó”; no debe caer en diseño de implementación prematuro. En equipos
maduros incluye hipótesis, riesgos, dependencias, exclusiones explícitas y
métricas de resultado (outcome), no solo salida (output).

**Casos de uso.**
- Definir una calculadora CLI para prácticas de manejo de errores.
- Especificar una funcionalidad nueva antes de descomponerla en historias.
- Alinear producto, diseño y ingeniería sobre el alcance.

**Relación.** Se descompone en BRD/SRS/FSD; se valida con métricas/SLO.

## 4. BRD — Business Requirements Document / Documento de requisitos de negocio

**Qué es.** Documento que captura necesidades del negocio, objetivos, reglas,
restricciones, stakeholders, alcance y criterios de éxito desde la perspectiva
organizacional.

**Nivel intermedio/alto.** Útil cuando el costo de malinterpretar el dominio es
alto (regulatorio, financiero, operativo). Un BRD maduro separa objetivo de
negocio, proceso actual, proceso futuro, reglas de negocio y supuestos.

**Casos de uso.**
- Formalizar reglas de validación de una operación contable.
- Documentar requisitos de cumplimiento/auditoría.
- Justificar por qué una funcionalidad existe antes de escribir el SRS.

**Relación.** Precede o alimenta PRD/SRS; sus reglas se trazan en RTM.

## 5. SRS — Software Requirements Specification / Especificación de requisitos de software

**Qué es.** Especificación formal de lo que el sistema debe hacer y bajo qué
restricciones. Describe requisitos funcionales, NFR, interfaces, reglas,
supuestos y criterios de aceptación verificables.

**Nivel intermedio/alto.** La calidad de un SRS se mide por verificabilidad,
consistencia, trazabilidad y ausencia de ambigüedad. Cada requisito debería ser
identificable, testeable y no contradictorio. Evita lenguaje vago (“rápido”,
“fácil”, “robusto”) sin umbrales.

**Casos de uso.**
- Definir el comportamiento de una CLI de cálculo con errores controlados.
- Especificar un servicio antes de contratar o implementar.
- Base contractual/técnica para validación y pruebas.

**Relación.** Deriva de PRD/BRD; alimenta TDD/HLD/LLD; se traza con RTM.

## 6. FSD / FRD — Functional Specification / Functional Requirements Document
## Especificación funcional / Documento de requisitos funcionales

**Qué es.** Detalle del comportamiento funcional esperado: entradas, salidas,
reglas, estados, errores, casos límite y flujos de usuario/sistema.

**Nivel intermedio/alto.** Se centra en comportamiento observable. Un FSD útil
evita dictar implementación interna salvo restricción necesaria, pero es
suficientemente preciso para que diseño, desarrollo y QA converjan.

**Casos de uso.**
- Describir cómo responde la calculadora ante división por cero.
- Definir validaciones de formulario, mensajes y transiciones de estado.
- Acordar el contrato funcional antes del TDD.

**Relación.** Refina SRS; se apoya en BDD/Gherkin para ejemplos ejecutables.

## 7. TDD — Technical Design Document / Documento de diseño técnico

**Qué es.** Documento que describe cómo se implementará una solución: arquitectura,
componentes, modelos de datos, interfaces, flujos, riesgos técnicos, migración,
observabilidad y pruebas.

**Nivel intermedio/alto.** No confundir con *Test-Driven Development*. El TDD de
diseño baja de requisitos a decisiones implementables. Debe exponer trade-offs,
límites, compatibilidad, seguridad, rendimiento y plan de despliegue/rollback.

**Casos de uso.**
- Diseñar la estructura de slices, puertos y adaptadores de un ejercicio.
- Planificar la incorporación de frontmatter automatizado en un repositorio.
- Definir migración de datos o cambio de contrato API.

**Relación.** Consume SRS/PRD; genera ADR; detalla HLD/LLD.

## 8. HLD / LLD — High-Level / Low-Level Design
## Diseño de alto nivel / Diseño de bajo nivel

**HLD.** Vista macro: componentes, límites, integraciones, flujos principales,
tecnologías, despliegue y NFR clave. Responde “cómo se organiza el sistema”.

**LLD.** Vista micro: clases/módulos, esquemas, contratos internos, algoritmos,
errores, pseudocódigo, secuencias detalladas. Responde “cómo funciona por dentro”.

**Casos de uso.**
- HLD: decidir capas/slices y dependencias entre dominio, aplicación e infraestructura.
- LLD: definir la firma de `Operacion`, validaciones y estructura de errores.

**Relación.** HLD suele vivir en TDD; LLD alimenta implementación y pruebas unitarias.

## 9. NFR — Non-Functional Requirement / Requisito no funcional

**Qué es.** Requisito que define atributos de calidad o restricciones del sistema:
rendimiento, seguridad, disponibilidad, mantenibilidad, accesibilidad, usabilidad,
observabilidad, portabilidad, cumplimiento.

**Nivel intermedio/alto.** Debe ser medible. “Debe ser rápido” es débil; “el p95
de respuesta debe ser < 200 ms con 100 RPS” es verificable. Los NFR afectan la
arquitectura tanto o más que los requisitos funcionales.

**Casos de uso.**
- La CLI debe responder en menos de 1 s para entradas locales.
- El script no debe usar `shell=True` y debe manejar rutas con espacios.
- El sistema debe registrar errores sin exponer secretos.

**Relación.** Se concreta en SLO/SLA; se verifica en pruebas no funcionales; se traza en RTM.

## 10. SLI / SLO / SLA — Indicador / Objetivo / Acuerdo de nivel de servicio

**SLI.** Métrica que mide un aspecto del servicio (latencia p95, tasa de errores,
disponibilidad).

**SLO.** Meta interna para un SLI (99.9% de solicitudes exitosas en 30 días).

**SLA.** Compromiso externo/contractual; suele incluir consecuencias si no se cumple.

**Nivel intermedio/alto.** La cadena correcta es: medir bien (SLI), fijar objetivo
realista (SLO), prometer con margen (SLA). Definir SLA sin SLI confiables genera
riesgo contractual.

**Casos de uso.**
- Servicio API: disponibilidad mensual, latencia, tasa de errores.
- Script batch: porcentaje de ejecuciones exitosas y tiempo máximo.

**Relación.** Operacionalizan NFR; requieren observabilidad.

## 11. API / OpenAPI — Interfaz de programación de aplicaciones / Especificación OpenAPI

**API.** Contrato que define cómo interactúan componentes o sistemas: endpoints,
operaciones, entradas, salidas, errores, autenticación y versionado.

**OpenAPI.** Formato estándar para describir APIs HTTP de forma legible por humanos
y máquinas.

**Nivel intermedio/alto.** Una especificación madura incluye ejemplos, códigos de
error, idempotencia, paginación, límites, compatibilidad y estrategia de
versionado. El contrato es fuente de verdad para generación de clientes, mocks y
pruebas de contrato.

**Casos de uso.**
- Definir un endpoint antes de implementar frontend y backend.
- Generar documentación y pruebas de contrato.
- Detectar cambios incompatibles en CI.

**Relación.** Parte de SRS/TDD; se valida con pruebas de contrato; se gobierna con ADR/RFC.

## 12. C4 — Context, Containers, Components, Code / Contexto, Contenedores, Componentes, Código

**Qué es.** Modelo para visualizar arquitectura en cuatro niveles de zoom, evitando
diagramas ambiguos.

**Nivel intermedio/alto.** C4 no reemplaza el diseño; lo hace comunicable. El valor
está en usar el nivel adecuado para la audiencia: contexto para negocio, contenedores
para arquitectura, componentes para equipos técnicos, código solo cuando aporta.

**Casos de uso.**
- Explicar un sistema a stakeholders no técnicos (Context).
- Mostrar servicios, bases de datos y colas (Containers).
- Documentar un slice y sus adaptadores (Components).

**Relación.** Complementa HLD/TDD; convive con UML.

## 13. UML — Unified Modeling Language / Lenguaje unificado de modelado

**Qué es.** Conjunto de notaciones para modelar estructura y comportamiento:
clases, secuencia, casos de uso, estados, actividades, componentes, despliegue.

**Nivel intermedio/alto.** Útil cuando el modelo reduce ambigüedad; nocivo cuando se
convierte en burocracia desactualizada. Se recomienda usar diagramas mínimos,
versionados junto al código o la especificación.

**Casos de uso.**
- Diagrama de secuencia para un flujo `try/catch/finally`.
- Diagrama de clases para entidades y puertos.
- Diagrama de estados para un ciclo de vida.

**Relación.** Apoya SRS/TDD/LLD; C4 cubre arquitectura a mayor zoom.

## 14. BDD / Gherkin — Behavior-Driven Development / Desarrollo guiado por comportamiento

**BDD.** Práctica de especificar comportamiento mediante ejemplos colaborativos
comprensibles por negocio y técnicos.

**Gherkin.** Lenguaje estructurado para esos ejemplos: `Given / When / Then`
(Dado / Cuando / Entonces).

**Nivel intermedio/alto.** BDD no es solo “usar Cucumber”: es alinear lenguaje ubicuo
y criterios de aceptación. Los escenarios deben describir comportamiento observable,
no detalles de UI frágiles ni implementación interna.

**Casos de uso.**
- Dado un divisor cero, cuando se ejecuta la división, entonces se devuelve error controlado.
- Definir criterios de aceptación antes de automatizar pruebas.

**Relación.** Refina FSD/SRS; alimenta pruebas de aceptación; se traza en RTM.

## 15. DoR / DoD — Definition of Ready / Definition of Done
## Definición de preparado / Definición de hecho

**DoR.** Condiciones mínimas para que un ítem pueda entrar a desarrollo (claro,
estimable, con dependencias conocidas, criterios de aceptación).

**DoD.** Condiciones mínimas para dar el trabajo por terminado (código, pruebas,
revisión, documentación, despliegue, observabilidad según aplique).

**Nivel intermedio/alto.** Evitan ambigüedad operativa. Una DoD débil genera “hecho”
sin calidad; una DoR rígida puede bloquear descubrimiento. Deben adaptarse al
contexto del equipo y del riesgo.

**Casos de uso.**
- DoR: la especificación tiene criterios de aceptación y casos de error.
- DoD: hay pruebas smoke/unit/integración, docs actualizadas y revisión hecha.

**Relación.** Operacionaliza SRS/FSD; se verifica en CI y revisión.

## 16. RACI — Responsible, Accountable, Consulted, Informed
## Responsable, Aprobador, Consultado, Informado

**Qué es.** Matriz para clarificar roles en una decisión o entregable.

**Nivel intermedio/alto.** Evita dos fallos comunes: nadie decide (sin Accountable)
o demasiados aprueban. Debe haber un solo Accountable por decisión/entregable.

**Casos de uso.**
- Definir quién aprueba la arquitectura en `05-prompt-mejorado.md`.
- Aclarar responsables de PRD, TDD, ADR y validación QA.

**Relación.** Complementa RFC/ADR; útil en planes de implementación.

## 17. RTM — Requirements Traceability Matrix / Matriz de trazabilidad de requisitos

**Qué es.** Tabla que vincula requisitos con diseño, implementación, casos de prueba,
resultado y evidencia.

**Nivel intermedio/alto.** Su valor aparece en auditorías, cambios y regresiones:
permite responder qué pruebas cubren un requisito y qué requisitos se ven afectados
por un cambio. Debe mantenerse ligera o automatizada; una RTM manual gigante se
vuelve obsoleta.

**Casos de uso.**
- Trazar “división por cero devuelve error controlado” hasta su test.
- Demostrar cobertura de requisitos en entregas reguladas.

**Relación.** Conecta BRD/SRS/FSD/BDD con pruebas y releases.

## 18. RFC 2119 — Palabras clave normativas / RFC 2119 keywords

**Qué es.** Convención para indicar nivel de obligatoriedad en especificaciones:
`MUST`, `MUST NOT`, `SHOULD`, `SHOULD NOT`, `MAY`.

**Nivel intermedio/alto.** Mejora la precisión contractual/técnica. Debe usarse solo
cuando el documento define claramente estos términos; de lo contrario, genera falsa
sensación de rigor.

**Casos de uso.**
- “The CLI MUST validate numeric operands.”
- “The script SHOULD warn when birth time is unavailable.”

**Relación.** Mejora SRS/FSD/TDD/API specs; útil en ADR/RFC.

## 19. Normas ISO/IEC/IEEE relevantes

Estas normas no sustituyen a los artefactos del proyecto (ADR, SRS, TDD), pero
proporcionan vocabulario, estructura y criterios de calidad reconocidos. En
proyectos pequeños se usan como referencia selectiva; en contextos regulados o
contractuales pueden ser obligatorias.

### ISO/IEC/IEEE 29148 — Requirements engineering / Ingeniería de requisitos

**Qué cubre.** Procesos y buenas prácticas para elicitar, analizar, especificar,
validar y gestionar requisitos. Describe características de buenos requisitos y
orientación sobre el contenido de documentos como SRS o StRS.

**Uso en especificaciones.**
- Definir estructura mínima de un SRS: alcance, contexto, funciones, interfaces,
  NFR, restricciones, criterios de verificación.
- Revisar calidad de requisitos: necesarios, no ambiguos, verificables,
  consistentes, trazables y viables.
- Separar requisitos de negocio, de stakeholders, de sistema y de software.

**Caso de uso.** Auditar `01-requerimiento.md`/`06-especificaciones.md` para
detectar ambigüedades antes de implementar.

### ISO/IEC/IEEE 12207 — Software life cycle processes / Procesos del ciclo de vida del software

**Qué cubre.** Marco de procesos para el ciclo de vida del software: acuerdo,
organizacionales, técnicos, soporte y gestión. No prescribe una metodología,
sino procesos y resultados esperados.

**Uso en especificaciones.**
- Ubicar la especificación dentro del ciclo de vida (análisis, diseño,
  implementación, verificación, mantenimiento).
- Justificar artefactos de soporte: documentación, gestión de configuración,
  aseguramiento de calidad, verificación y validación.
- Definir cuándo un documento pasa de borrador a aprobado u obsoleto.

**Caso de uso.** Definir el flujo documental del ejercicio: requerimiento →
roles → especificación → diseño → implementación → pruebas.

### ISO/IEC/IEEE 15288 — System life cycle processes / Procesos del ciclo de vida del sistema

**Qué cubre.** Procesos de ciclo de vida a nivel sistema, incluyendo interacción
entre hardware, software, personas y entorno. Es más amplio que 12207.

**Uso en especificaciones.**
- Aclarar límites del sistema y stakeholders cuando el software interactúa con
  operadores, servicios externos u otros sistemas.
- Tratar requisitos de sistema antes de descomponer en requisitos de software.
- Gestionar interfaces, integración y validación en contexto.

**Caso de uso.** Cuando la calculadora CLI depende de entrada del usuario,
sistema operativo y filesystem, 15288 ayuda a definir el sistema completo.

### ISO/IEC 25010 — SQuaRE: System and software quality models / Modelos de calidad del producto

**Qué cubre.** Modelo de calidad del producto software con características como
adecuación funcional, eficiencia de desempeño, compatibilidad, usabilidad,
fiabilidad, seguridad, mantenibilidad y portabilidad.

**Uso en especificaciones.**
- Convertir “NFR vagos” en categorías y criterios medibles.
- Seleccionar atributos de calidad relevantes y definir métricas/umbrales.
- Justificar decisiones de arquitectura por su impacto en calidad.

**Caso de uso.** Definir NFR para el script de frontmatter: fiabilidad ante
birth time ausente, mantenibilidad por modularidad, portabilidad Linux/macOS/Windows.

### ISO/IEC/IEEE 42010 — Architecture description / Descripción de arquitectura

**Qué cubre.** Principios para describir arquitecturas mediante stakeholders,
preocupaciones, viewpoints, vistas y modelos.

**Uso en especificaciones.**
- Estructurar ADR/HLD con vistas claras (componentes, despliegue, datos,
  secuencia) según la preocupación de cada stakeholder.
- Evitar diagramas sin propósito: cada vista responde a una preocupación.
- Mantener consistencia entre narrativa arquitectónica y diagramas.

**Caso de uso.** Justificar la vista de slices en VSA y el diagrama Mermaid de
pasos como vistas para distintas preocupaciones.

### ISO/IEC/IEEE 24765 — Systems and software engineering vocabulary / Vocabulario

**Qué cubre.** Vocabulario común para ingeniería de sistemas y software.

**Uso en especificaciones.**
- Evitar disputas por términos ambiguos como “validación”, “verificación”,
  “requisito”, “componente” o “arquitectura”.
- Mantener un glosario consistente entre SRS, TDD, pruebas y ADR.

**Caso de uso.** Definir en el glosario del proyecto la diferencia entre
“validar” (necesidad correcta) y “verificar” (implementación conforme).

### ISO/IEC/IEEE 15289 — Content of life-cycle information items / Contenido de ítems de información

**Qué cubre.** Orientación sobre el contenido de documentos/information items
generados durante el ciclo de vida.

**Uso en especificaciones.**
- Comprobar que un plan, especificación o descripción de diseño contiene las
  secciones esperadas.
- Evitar documentos vacíos o excesivos: incluir solo lo pertinente al proyecto.
- Servir como checklist de completitud documental.

**Caso de uso.** Revisar que el plan de implementación documental incluya
propósito, alcance, roles, proceso, artefactos y riesgos.

### ISO/IEC 27001 — Information security management systems / Gestión de seguridad de la información

**Qué cubre.** Requisitos para establecer, implementar, mantener y mejorar un
sistema de gestión de seguridad de la información (SGSI). Se apoya en controles
(normalmente detallados en ISO/IEC 27002).

**Uso en especificaciones.**
- Derivar NFR de seguridad: control de acceso, registro, gestión de secretos,
  respaldo, respuesta a incidentes.
- Exigir tratamiento seguro de datos sensibles en scripts y documentación.
- Definir criterios de aceptación de seguridad y evidencia de cumplimiento.

**Caso de uso.** Excluir secretos del frontmatter, evitar `shell=True` con
entrada no confiable y no exponer rutas/credenciales en logs.

## Cómo aplicar estas normas sin burocracia

1. **Seleccionar por riesgo.** No adoptar todo: elegir normas según dominio,
   regulación y tamaño del equipo.
2. **Usarlas como checklist.** Convertir cláusulas relevantes en criterios de
   revisión, no en papeleo.
3. **Trazar livianamente.** Referenciar la norma en el requisito o ADR
   (`Refs: ISO/IEC 25010 - Reliability`) cuando aporte valor.
4. **Adaptar al contexto.** En un ejercicio didáctico, la norma guía el formato;
   en un sistema regulado, puede definir evidencia obligatoria.
5. **Revisar periódicamente.** Las normas se actualizan; mantener la referencia
   de versión cuando la conformidad sea contractual.
