# Ardtire Platform — Stack Reference

Version: 1.0  
Status: Canonical Technology Reference

This document defines the technology stack for the Ardtire Platform.

It exists to answer four questions for every major tool or technology:

1. What is it?
2. Why was it chosen?
3. Where is it used?
4. What does it depend on?

This document is intended for:

- engineers
- architects
- operators
- AI tools
- future maintainers

It complements:

- `docs/architecture/MASTER_ARCHITECTURE.md`
- `docs/architecture/overview.md`
- `docs/architecture/coding-standards.md`
- `docs/architecture/integration-manifest.md`

---

# 1. Stack Philosophy

The platform stack follows these principles:

- open-source or self-hostable where practical
- strong TypeScript support
- clean monorepo compatibility
- explicit system boundaries
- replaceable integrations
- moderate operational complexity
- good local development ergonomics

The stack is designed to support a governance-first platform rather than a generic CMS-first website.

---

# 2. Language Layer

## 2.1 TypeScript

**What it is**

Primary application programming language.

**Why it was chosen**

- strong type safety
- shared contracts across frontend and backend
- strong ecosystem
- excellent fit for monorepos
- good support for API contracts and validation

**Where it is used**

- `apps/web`
- `apps/cms`
- `services/governance-api`
- `services/workers`
- `packages/*`

**Depends on**

- Node.js runtime
- TypeScript compiler

---

## 2.2 SQL / PostgreSQL SQL

**What it is**

Database definition and migration language.

**Why it was chosen**

- relational integrity
- explicit schema control
- good fit for governance records
- strong transactional guarantees

**Where it is used**

- governance DB migrations
- CMS DB
- infrastructure bootstrap SQL

**Depends on**

- PostgreSQL

---

# 3. Runtime Layer

## 3.1 Node.js

**What it is**

Primary JavaScript/TypeScript runtime.

**Why it was chosen**

- required for the chosen TypeScript stack
- broad ecosystem
- good monorepo support
- shared runtime for frontend tooling, backend services, and CMS

**Where it is used**

- `apps/web`
- `apps/cms`
- `services/governance-api`
- `services/workers`
- build tooling

**Version guidance**

- LTS
- currently standardized around Node 20+

---

# 4. Package Management and Workspace Tooling

## 4.1 pnpm

**What it is**

Package manager and workspace tool.

**Why it was chosen**

- efficient workspace handling
- fast installs
- strong monorepo ergonomics
- deterministic lockfile behavior
- better disk efficiency than npm/yarn in many monorepo cases

**Where it is used**

- root workspace
- all apps
- all services
- all shared packages

**Depends on**

- Node.js

---

# 5. Frontend Stack

## 5.1 TanStack Start

**What it is**

Application framework for building the web frontend.

**Why it was chosen**

- modern routing/data-loading model
- strong TypeScript support
- flexible architecture
- good fit for a SolidJS frontend
- supports a structured route-oriented application

**Where it is used**

- `apps/web`

**Depends on**

- SolidJS
- TanStack Router
- Node.js tooling

---

## 5.2 SolidJS

**What it is**

Frontend UI library.

**Why it was chosen**

- strong performance
- reactive primitives
- lightweight mental model
- good fit for an application with many interactive governance views
- cleaner runtime profile than larger VDOM-heavy alternatives

**Where it is used**

- `apps/web`
- potentially shared UI components in `packages/ui`

**Depends on**

- TypeScript
- TanStack Start

---

## 5.3 TanStack Router

**What it is**

Routing system used in the frontend.

**Why it was chosen**

- type-safe route definitions
- strong integration with TanStack ecosystem
- good support for nested route architecture
- suitable for public/member/staff/admin route segregation

**Where it is used**

- `apps/web`

**Depends on**

- TanStack Start
- SolidJS

---

## 5.4 TanStack Query

**What it is**

Server-state fetching and caching library.

**Why it was chosen**

- structured API data fetching
- caching
- retries
- background refetching
- separation of server state from local UI state

**Where it is used**

- `apps/web`

**Depends on**

- frontend API client layer
- backend APIs

---

## 5.5 Tailwind CSS

**What it is**

Utility-first CSS framework.

**Why it was chosen**

- fast UI composition
- consistent spacing and layout
- easy design token integration
- good fit for a multi-area application (public/member/staff/admin)

**Where it is used**

- `apps/web`
- potentially `packages/ui`

**Depends on**

- build tooling in frontend app

---

# 6. Backend API Stack

## 6.1 Fastify

**What it is**

HTTP framework for Node.js.

**Why it was chosen**

- strong performance
- clean plugin model
- good TypeScript ergonomics
- lightweight enough for a focused governance service
- simpler than heavier opinionated backend frameworks

**Where it is used**

- `services/governance-api`

**Depends on**

- Node.js
- TypeScript

---

## 6.2 Zod

**What it is**

TypeScript-first validation library.

**Why it was chosen**

- strong fit with strict TypeScript
- easy schema reuse
- supports request validation and data parsing
- useful at API boundaries

**Where it is used**

- `services/governance-api`
- potentially `apps/web` for forms
- shared contract validation patterns

**Depends on**

- TypeScript

---

# 7. Database Stack

## 7.1 PostgreSQL

**What it is**

Primary relational database.

**Why it was chosen**

- strong transactional guarantees
- relational integrity
- excellent fit for governance and membership records
- mature ecosystem
- suitable for both Governance API and CMS

**Where it is used**

- governance database
- CMS database
- optional additional service databases later

**Depends on**

- database infrastructure

---

## 7.2 Prisma

**What it is**

ORM and schema/migration tool.

**Why it was chosen**

- TypeScript-friendly
- good schema ergonomics
- strong tooling support
- useful for rapid service development
- suitable for a governance-first backend where the schema is explicit

**Where it is used**

- `services/governance-api`

**Depends on**

- PostgreSQL
- Node.js
- TypeScript

---

# 8. CMS Stack

## 8.1 Payload CMS

**What it is**

Headless CMS and admin UI framework.

**Why it was chosen**

- self-hostable
- TypeScript-native
- flexible schema system
- strong fit for editorial content
- good monorepo integration
- API-first architecture

**Where it is used**

- `apps/cms`

**Depends on**

- PostgreSQL
- Node.js
- TypeScript

---

# 9. Identity Stack

## 9.1 Keycloak

**What it is**

Identity and access management system.

**Why it was chosen**

- open-source
- self-hostable
- robust OIDC support
- strong SSO capabilities
- admin UI for identity management
- MFA support
- supports multiple application clients

**Where it is used**

- external identity provider for:
  - `apps/web`
  - `apps/cms`
  - `services/governance-api` token validation
  - Decidim SSO

**Depends on**

- its own runtime and storage
- OIDC-compatible clients

---

# 10. Civic Participation Stack

## 10.1 Decidim

**What it is**

Open-source civic participation platform.

**Why it was chosen**

- purpose-built for participatory governance
- supports assemblies, consultations, debates
- well aligned with the platform’s civic participation requirements
- can remain separate from constitutional authority

**Where it is used**

- external participatory platform
- accessible via dedicated subdomain
- linked from main platform

**Depends on**

- its own Ruby/PostgreSQL/Redis stack
- OIDC SSO with Keycloak

---

# 11. Search Stack

## 11.1 Meilisearch

**What it is**

Search engine for indexing and querying public content.

**Why it was chosen**

- easy to deploy
- fast
- good default relevance
- lighter operational burden than larger search clusters
- appropriate for early and moderate-scale platform needs

**Where it is used**

- search service
- indexed by workers
- consumed by `apps/web`

**Depends on**

- worker indexing pipeline
- public content and governance data sources

---

# 12. Worker / Async Processing Stack

## 12.1 Worker Service (Node-based)

**What it is**

Background processing service for async jobs.

**Why it was chosen**

- keeps long-running or side-effect-heavy tasks out of request paths
- supports indexing, notification dispatch, publication sync, and constitution materialization
- aligns with same TS/Node ecosystem as main apps/services

**Where it is used**

- `services/workers`

**Depends on**

- event/job triggering
- backend services
- optional queue/storage system

---

# 13. Shared Package Layer

## 13.1 `packages/config`

**Purpose**

- typed env parsing
- shared constants
- route constants
- feature flags

**Why it exists**

Prevents duplicated config logic and inconsistent env handling.

---

## 13.2 `packages/contracts`

**Purpose**

- DTOs
- API metadata types
- error codes
- shared request/response shapes

**Why it exists**

Maintains typed contract consistency between frontend and backend.

---

## 13.3 `packages/auth`

**Purpose**

- OIDC helpers
- Keycloak config helpers
- role/permission helpers
- auth guards

**Why it exists**

Centralizes shared auth concerns and avoids duplicated identity logic.

---

## 13.4 `packages/shared`

**Purpose**

- generic utilities
- date formatting
- slug generation
- text helpers

**Why it exists**

Keeps common utilities out of app/service internals.

---

## 13.5 `packages/governance-sdk`

**Purpose**

- typed Governance API client
- centralized request handling
- error mapping

**Why it exists**

The web app should not hand-roll API requests everywhere.

---

## 13.6 `packages/ui`

**Purpose**

- shared shells
- navigation
- reusable layout and feedback components
- governance-oriented UI primitives

**Why it exists**

Supports consistency across public/member/staff/admin experiences.

---

# 14. Infra and Ops Stack

## 14.1 Docker / Compose

**What it is**

Local orchestration and optional container deployment support.

**Why it was chosen**

- easy local stack bootstrap
- reproducible service startup
- useful for local Keycloak/Postgres/search

**Where it is used**

- `infra/docker`

---

## 14.2 Nginx / Reverse Proxy Layer

**What it is**

Reverse proxy configuration layer.

**Why it was chosen**

- TLS termination
- routing multiple services
- security headers
- clean public domain separation

**Where it is used**

- `infra/nginx`

---

## 14.3 PostgreSQL Init SQL

**What it is**

Bootstrap SQL scripts for local/dev DB initialization.

**Why it was chosen**

- fast local setup
- reproducible DB bootstrap

**Where it is used**

- `infra/postgres`

---

# 15. Tooling Stack

## 15.1 Biome

**What it is**

Formatting and linting tool.

**Why it was chosen**

- fast
- modern
- simpler toolchain consolidation
- good fit for TypeScript monorepo projects

**Where it is used**

- entire repo

**Depends on**

- Node.js

---

## 15.2 TypeScript Compiler

**What it is**

Compiler and type checker.

**Why it was chosen**

- required for strict TS codebase
- foundational to all apps/services/packages

**Where it is used**

- all TS code

---

# 16. Testing Direction

Current intended testing layers:

- unit tests for domain logic
- integration tests for key governance workflows
- optional E2E tests later

Highest priority test targets:

- proposal state transitions
- vote counting
- ballot certification
- ratification flow
- constitutional version materialization
- membership approval

Likely runtime:

- Node native test runner or Vitest, depending later repo standardization

---

# 17. CI/CD Direction

Core CI responsibilities:

- install dependencies
- typecheck
- lint
- run tests
- build apps/services
- validate migrations where appropriate

Expected workflow files:

- `.github/workflows/ci.yml`
- `.github/workflows/web.yml`
- `.github/workflows/governance-api.yml`
- `.github/workflows/cms.yml`

---

# 18. Technology Exclusions / Non-Goals

The current architecture intentionally avoids or defers:

- multi-language backend stack complexity
- event sourcing as default persistence model
- blockchain anchoring of governance records
- service mesh
- multi-region deployment
- highly complex microservice fragmentation
- letting CMS become governance authority
- letting Decidim become constitutional authority

These may be revisited later, but are intentionally not part of the baseline system.

---

# 19. Stack Dependency Summary

## Web

- Node.js
- pnpm
- TypeScript
- TanStack Start
- SolidJS
- TanStack Router
- TanStack Query
- Tailwind
- Governance SDK
- Keycloak integration

## Governance API

- Node.js
- TypeScript
- Fastify
- Prisma
- PostgreSQL
- Zod
- Keycloak token validation

## CMS

- Node.js
- TypeScript
- Payload CMS
- PostgreSQL

## Workers

- Node.js
- TypeScript
- job/event execution layer
- search + sync integrations

## Infra

- Docker / Compose
- PostgreSQL
- Nginx
- Keycloak
- Search engine
- optional Decidim stack

---

# 20. Summary

The Ardtire Platform stack is deliberately structured around:

- strict TypeScript development
- a canonical governance backend
- a separate editorial CMS
- centralized identity via Keycloak
- separate civic participation via Decidim
- derived search and worker infrastructure
- a monorepo with shared packages for consistency

This stack is intended to optimize for:

- governance integrity
- maintainability
- clear boundaries
- incremental implementation
- strong AI-assisted development workflows