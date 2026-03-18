# Repository Blueprint

This document is the high-level blueprint of the Ardtire Platform monorepo.

It is not a line-by-line file list. It is a structural overview for AI and humans.

## 1. Root

```text
/
├─ apps/
├─ services/
├─ packages/
├─ infra/
├─ tools/
├─ docs/
├─ package.json
├─ pnpm-workspace.yaml
├─ tsconfig.base.json
├─ biome.json
├─ .env.example
└─ README.md
````

---

## 2. Apps

### apps/web

Frontend application.

```text
apps/web/
├─ src/
│  ├─ routes/
│  ├─ modules/
│  ├─ components/
│  ├─ lib/
│  └─ main.tsx
├─ package.json
├─ tsconfig.json
└─ .env.example
```

### apps/cms

Payload CMS.

```text
apps/cms/
├─ src/
│  ├─ collections/
│  ├─ globals/
│  ├─ access/
│  ├─ hooks/
│  ├─ fields/
│  ├─ payload.config.ts
│  └─ server.ts
├─ package.json
├─ tsconfig.json
└─ .env.example
```

---

## 3. Services

### services/governance-api

```text
services/governance-api/
├─ prisma/
│  ├─ schema.prisma
│  ├─ migrations/
│  └─ seed.ts
├─ src/
│  ├─ config/
│  ├─ http/
│  ├─ auth/
│  ├─ audit/
│  ├─ health/
│  └─ modules/
│     ├─ constitution/
│     ├─ proposals/
│     ├─ ballots/
│     ├─ ratification/
│     ├─ members/
│     └─ applications/
├─ test/
├─ package.json
├─ tsconfig.json
└─ .env.example
```

### services/workers

```text
services/workers/
├─ src/
│  ├─ jobs/
│  ├─ handlers/
│  ├─ queue.ts
│  └─ main.ts
├─ package.json
├─ tsconfig.json
└─ .env.example
```

---

## 4. Packages

### packages/config

Typed env parsing and constants.

### packages/contracts

DTOs and shared API contracts.

### packages/auth

OIDC helpers, role helpers, guards.

### packages/shared

Generic utilities.

### packages/governance-sdk

Typed frontend/backend client for Governance API.

### packages/ui

Shared UI shell and reusable components.

---

## 5. Infra

```text
infra/
├─ docker/
├─ keycloak/
├─ nginx/
├─ postgres/
└─ env/
```

### docker

Local compose files for:

* local stack
* Keycloak
* search
* CMS

### keycloak

* realm export
* client configs

### nginx

* reverse proxy configs for web, CMS, governance API, Keycloak

### postgres

* init SQL

### env

* staging and production templates

---

## 6. Tools

Helper scripts for:

* waiting on services
* resetting local DB
* seeding data
* verifying env
* starting local stack
* build/test/release checks

---

## 7. Docs

```text
docs/
├─ architecture/
├─ governance/
├─ product/
├─ data/
├─ runbooks/
├─ adr/
└─ ai/
```

### architecture

System design, service architecture, auth, web, CMS, search, integrations.

### governance

Constitutional model, versioning, proposal lifecycle, ballot rules, ratification, publication.

### product

Routes, membership, ownership, permissions.

### data

Database manifests.

### runbooks

Deployments, local development, operations.

### adr

Architecture decision records.

### ai

AI helper documents.

---

## 8. Domain Flow Summary

The governance system is built around this flow:

```text
proposal
→ review
→ admissibility
→ ballot
→ vote
→ certification
→ ratification
→ constitutional materialization
→ promulgation/publication
```

This must remain the canonical institutional flow.

---

## 9. Build Strategy

Implementation proceeds in strict order:

1. root
2. docs
3. shared packages
4. governance API
5. CMS
6. web
7. infra
8. workers
9. CI/CD
10. refinement

The repo should always remain incrementally buildable.

---

## 10. AI Usage Rule

When AI continues work on this repository:

* it must use this blueprint together with:

  * `PROJECT_CONTEXT.md`
  * `AI_RULES.md`
  * `FILE_IMPLEMENTATION_ORDER.md`

These four files are the canonical AI continuation pack.
