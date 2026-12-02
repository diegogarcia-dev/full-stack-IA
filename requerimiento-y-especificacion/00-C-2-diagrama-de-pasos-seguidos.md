---
name: "00-C-2-diagrama-de-pasos-seguidos.md"
description: "Diagrama de pasos seguidos"
creation: "2026-12-01 10:05:56.897305851 +0100"
modified: "2026-12-01 12:53:52.813589990 +0100"
status: "not_started"
tags:
  - "javascript"
  - "javascript/curso"
  - "javascript/js"
  - "javascript/try-catch"
  - "javascript/ejercicio/04"
  - "javascript/requerimiento-y-especificacion"
---
# Diagrama de pasos seguidos

La finalidad de este archivo es que contenga uno o varios diagramas mermaid para visualizar los pasos seguidos para el desarrollo de esta aplicacion comenzando por el primero de ellos JS/014-try-catch/04-ejercicio/requerimiento-y-especificacion/01-requerimiento.md

## Flujo cronológico

```mermaid
flowchart TD
    P01["01-requerimiento.md<br/>Enunciado: operaciones, try-catch-finally, pruebas, Node.js"]
    P02["02-prompt-para-especificaciones.md<br/>Encargo: mejorar prompt y orientar especificación"]
    P03["03-roles-analisis.md<br/>Roles para analizar el requerimiento"]
    P04["04-roles-desarrollo.md<br/>Roles para desarrollar la solución"]
    P05["05-prompt-mejorado.md<br/>Prompt socrático SOLID + VSA<br/>aprobación arquitectura: pendiente"]
    P06["00-A-1-frontmatter-PROMPT.md<br/>Prompt para crear/actualizar frontmatter"]
    P07["00-B-1-esquema-de-pasos-seguidos-PROMPT.md<br/>Prompt para crear/actualizar el esquema"]
    P08["00-B-2-esquema-de-pasos-seguidos.md<br/>Registro cronológico de pasos"]
    P09["00-C-1-diagrama-de-pasos-seguidos-PROMPT.md<br/>Prompt para crear/actualizar el diagrama"]
    P10["00-C-2-diagrama-de-pasos-seguidos.md<br/>Diagrama Mermaid de pasos"]

    P01 --> P02 --> P03 --> P04 --> P05 --> P06 --> P07 --> P08 --> P09 --> P10

    classDef pendiente fill:#fff3cd,stroke:#b58900,color:#333;
    class P05 pendiente;
```

## Agrupación por tipo

```mermaid
flowchart LR
    subgraph ESP["Especificación"]
        E01["01-requerimiento.md"]
        E02["02-prompt-para-especificaciones.md"]
        E03["03-roles-analisis.md"]
        E04["04-roles-desarrollo.md"]
        E05["05-prompt-mejorado.md<br/>aprobación pendiente"]
    end

    subgraph REG["Registro"]
        R01["00-A-1-frontmatter-PROMPT.md"]
        R02["00-B-1-esquema-pasos-PROMPT.md"]
        R03["00-B-2-esquema-pasos.md"]
        R04["00-C-1-diagrama-pasos-PROMPT.md"]
        R05["00-C-2-diagrama-pasos.md"]
    end

    E01 --> E02 --> E03 --> E04 --> E05
    E05 --> R01 --> R02 --> R03 --> R04 --> R05

    classDef pendiente fill:#fff3cd,stroke:#b58900,color:#333;
    class E05 pendiente;
```
