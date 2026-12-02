---
name: "estructura-monorepo-full-stack.md"
description: "Estructura típica de repositorio full stack (monorepo)"
creation: "2026-12-02 09:29:16.301418245 +0100"
modified: "2026-12-02 09:29:16.301418245 +0100"
status: "not_started"
tags:
  - "javascript"
  - "javascript/curso"
  - "javascript/js"
  - "javascript/try-catch"
  - "javascript/ejercicio/04"
---
# Estructura típica de repositorio full stack (monorepo)

> Documento de referencia. **No es código de aplicación.** Describe la
> disposición habitual de un monorepo full stack con **HTML5**, **CSS3**,
> **JavaScript/TypeScript**, **Angular** (frontend), **Express** + **Node.js**
> (backend) y **base de datos (BBDD)**.

## 1. Visión general

Un monorepo agrupa varios paquetes/aplicaciones en un solo repositorio Git,
normalmente gestionado con *workspaces* (npm/yarn/pnpm) y, opcionalmente, una
herramienta de orquestación (**Nx**, **Turborepo**, **Lerna**). Separación
típica:

- `apps/` — aplicaciones desplegables: `web` (Angular) y `api` (Express/Node.js).
- `packages/` (o `libs/`) — código compartido: tipos TS, utilidades, contratos,
  componentes UI reutilizables.
- `db/` (o `database/`) — esquema, migraciones y semillas de la BBDD.
- Raíz — configuración común del workspace, CI, documentación.

## 2. Estructura de directorios tipica

```text
monorepo/
├── apps/
│   ├── web/                          # Frontend Angular (HTML5 + CSS3 + TS)
│   │   ├── src/
│   │   │   ├── app/
│   │   │   │   ├── core/             # servicios singleton, guards, interceptors
│   │   │   │   ├── shared/           # componentes/pipes/directivas reutilizables
│   │   │   │   ├── features/         # feature modules / standalone components
│   │   │   │   ├── layouts/
│   │   │   │   └── app.component.{ts,html,css,spec.ts}
│   │   │   │   └── app.config.ts     # (Angular standalone) providers
│   │   │   │   └── app.routes.ts     # rutas
│   │   │   ├── assets/               # imágenes, fuentes, iconos (HTML5/CSS3)
│   │   │   ├── styles/               # CSS3 global
│   │   │   │   ├── styles.css        # (o .scss) estilos globales
│   │   │   │   ├── _variables.css
│   │   │   │   ├── _reset.css        # normalización / reset CSS3
│   │   │   │   └── _theme.css
│   │   │   ├── index.html            # documento HTML5 raíz
│   │   │   ├── favicon.ico
│   │   │   └── main.ts               # bootstrap Angular
│   │   ├── public/                   # assets estáticos servidos tal cual
│   │   ├── angular.json              # configuración del workspace Angular
│   │   ├── tsconfig.json             # TS del proyecto Angular
│   │   ├── tsconfig.app.json
│   │   ├── tsconfig.spec.json
│   │   ├── karma.conf.js             # (o Jest/Vitest) tests unitarios
│   │   ├── package.json              # scripts/deps del frontend
│   │   └── README.md
│   │
│   └── api/                          # Backend Express + Node.js
│       ├── src/
│       │   ├── config/               # variables de entorno, conexión BBDD
│       │   ├── routes/               # definición de endpoints
│       │   ├── controllers/          # manejo req/res (delgado)
│       │   ├── services/             # lógica de negocio
│       │   ├── models/               # entidades / acceso a BBDD
│       │   │   └── ...               # (ORM: Prisma/TypeORM/Sequelize/Mongoose)
│       │   ├── repositories/         # capa de persistencia (opcional)
│       │   ├── middlewares/          # auth, validación, manejo de errores, CORS
│       │   ├── dto/                  # DTOs / schemas de validación (zod, Joi)
│       │   ├── utils/
│       │   ├── app.ts                # creación de la app Express
│       │   └── server.ts             # arranque HTTP (listen)
│       ├── tests/                    # pruebas unit/integración (Jest/Vitest + Supertest)
│       ├── .env.example              # plantilla de variables de entorno
│       ├── tsconfig.json             # TS del backend (CommonJS o ESM)
│       ├── package.json              # scripts/deps del backend
│       └── README.md
│
├── packages/                         # (o libs/) código compartido
│   ├── shared/                       # tipos TS, contratos, utils comunes
│   │   ├── src/
│   │   ├── package.json
│   │   └── tsconfig.json
│   ├── ui/                           # librería de componentes Angular reutilizables (opcional)
│   └── config/                       # configs compartidas (eslint, tsconfig base)
│
├── db/                               # (o database/) BBDD
│   ├── migrations/                   # migraciones versionadas
│   ├── seeds/                        # datos semilla
│   ├── schema.sql                    # (o .prisma) esquema inicial
│   └── README.md
│
├── docs/                             # documentación (ADR, specs, arquitectura)
├── scripts/                          # scripts de build/deploy/utilidades
├── .github/
│   └── workflows/                    # CI/CD
├── node_modules/                     # dependencias instaladas (NO versionar)
├── docker-compose.yml                # BBDD + servicios en local (opcional)
├── .gitignore
├── .editorconfig
├── .eslintrc.* / eslint.config.*     # linting
├── .prettierrc                       # formateo
├── package.json                      # raíz: workspaces + scripts comunes
├── package-lock.json / pnpm-lock.yaml / yarn.lock
├── tsconfig.base.json                # TS base compartido
├── nx.json / turbo.json              # orquestación del monorepo (opcional)
└── README.md                         # visión general del monorepo
```

## 3. Tecnologías y dónde viven

| Tecnología | Ubicación típica | Notas |
|---|---|---|
| **HTML5** | `apps/web/src/index.html`, `apps/web/src/app/**/*.component.html`, `apps/web/src/assets/` | Documento raíz + plantillas de componentes Angular; semántica HTML5. |
| **CSS3** | `apps/web/src/styles/`, `apps/web/src/app/**/*.component.css`, `apps/web/src/assets/` | Estilos globales + estilos por componente (encapsulación Angular); SCSS opcional. |
| **JavaScript / TypeScript** | `apps/web/src/`, `apps/api/src/`, `packages/shared/src/` | JS vanilla donde no aplique TS; TS en Angular, Express y paquetes compartidos. |
| **Angular** | `apps/web/` | `angular.json`, `app.routes.ts`, `core/`, `shared/`, `features/`; build con Angular CLI. |
| **Express** | `apps/api/src/` | `app.ts`, `routes/`, `controllers/`, `middlewares/`, `services/`. |
| **Node.js** | `apps/api/`, raíz del workspace | Runtime del backend; *workspaces* para gestionar el monorepo. |
| **BBDD** | `db/` + `apps/api/src/models/` o `repositories/` | SQL (PostgreSQL/MySQL/SQLite) o NoSQL (MongoDB); migraciones + seeds; `docker-compose.yml` para local. |

## 4. Convenciones habituales

- **Fuente única por paquete**: cada `apps/*` y `packages/*` tiene su propio
  `package.json`, `tsconfig.json` y `README.md`.
- **TS compartido**: `tsconfig.base.json` en raíz; cada paquete extiende de él.
- **Código compartido** en `packages/shared` (tipos, contratos de API, validación).
- **`.env`** por app (`apps/api/.env`, `apps/web/src/environments/` en Angular);
  versionar solo `.env.example`.
- **No versionar** `node_modules/`, `dist/`, `.angular/`, coverage.
- **Pruebas**: unitarias junto al código (`*.spec.ts` / `*.test.ts`); e2e en
  `apps/web/e2e/`; integración de API con Supertest; BBDD de test aislada.
- **Nombrado**: `kebab-case` para carpetas/archivos; `PascalCase` clases
  Angular/TS; `camelCase` variables/funciones.
- **Lint/format**: ESLint + Prettier compartidos; Husky + lint-staged opcional.
- **Contratos**: OpenAPI/JSON Schema o tipos TS compartidos entre `web` y `api`.
- **BBDD**: migraciones versionadas; nunca editar migraciones ya aplicadas.

## 5. Flujo tipico

1. `apps/web` (Angular) consume la API REST de `apps/api` (Express/Node.js).
2. `apps/api` accede a la **BBDD** vía `models/`/`repositories/` (ORM o SQL).
3. Lógica reutilizable → `packages/shared`.
4. CI en `.github/workflows/`: instalar workspace, `lint`, `test`, `build` de
   `web` y `api`, migraciones de BBDD.
