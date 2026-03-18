# File Implementation Order

This document tracks the deterministic creation order of the monorepo.

It is intended for AI-assisted implementation and human coordination.

## 1. Purpose

The platform is being implemented in a strict order so that:

- foundational files are created before dependent files
- services become incrementally buildable
- architecture stays consistent
- implementation remains manageable

## 2. High-Level Phases

### Phase 0 — Root setup

- repo root
- package manager
- tsconfig
- formatter/linter
- env examples
- root README

### Phase 1 — Docs

- architecture docs
- governance docs
- product docs
- data docs
- runbooks

### Phase 2 — Shared packages

- `packages/config`
- `packages/contracts`
- `packages/auth`
- `packages/shared`
- `packages/governance-sdk`
- `packages/ui`

### Phase 3 — Governance API

- bootstrap
- auth
- DB schema
- constitution module
- proposals module
- members module
- ballots
- ratification
- audit

### Phase 4 — CMS

- Payload bootstrap
- collections
- globals
- access
- hooks

### Phase 5 — Web app

- bootstrap
- routes
- loaders/actions
- auth routes
- member routes
- staff/admin routes

### Phase 6 — Infra and local ops

- Docker compose
- Postgres init
- Keycloak export
- proxy config
- helper scripts

### Phase 7 — Workers and search

- worker bootstrap
- indexing jobs
- sync handlers
- async materialization

### Phase 8 — CI/CD and ADRs

- CI workflows
- PR template
- architecture decision records

---

## 3. Current Working Sequence

Use this section to track the current implementation tranche.

### Completed Steps

- Step 2A — file order 1–50
- Step 2B — file order 51–100
- Step 2C — file order 101–170
- Step 2D — file order 171–250
- Step 2E — file order 251–350

### Content Writing Progress

Example format:

```text
Completed content:
- Step 3A: files 1–10
- Step 3B: files 11–20
- Step 3C: files 21–30
- Step 3D: files 31–40

Next:
- Step 3E: files 41–50
````

Update this section as implementation progresses.

---

## 4. Working Rule for AI

When continuing implementation:

1. Read `PROJECT_CONTEXT.md`
2. Read `AI_RULES.md`
3. Read this file
4. Continue from the next unfinished file range
5. Generate full contents in order
6. Do not skip ahead unless explicitly asked

---

## 5. File Order Summary

### Files 1–10

Root files:

* package.json
* pnpm-workspace.yaml
* tsconfig.base.json
* biome.json
* .gitignore
* .editorconfig
* .node-version
* .npmrc
* .env.example
* README.md

### Files 11–20

Core docs:

* architecture overview
* system boundaries
* auth
* governance API
* web
* database entity manifest
* constitutional model
* canonical versioning
* proposal lifecycle
* route map

### Files 21–30

Shared config and contracts bootstrap.

### Files 31–40

Contracts continuation, auth package bootstrap, governance API package bootstrap.

### Files 41–50

Governance API bootstrap files, Prisma schema, web package bootstrap.

### Files 51–100

Web bootstrap, auth routes, governance SDK, governance API auth/config, constitution/proposal read modules, local infra bootstrap.

### Files 101–170

Migrations, seed data, member module, contract expansion, env/role config, route loaders, local scripts.

### Files 171–250

Ballots, applications, proposal lifecycle services/tests, voting UI, membership application flow, CMS bootstrap and initial collections.

### Files 251–350

Ratification, versioning/materialization, staff/admin routes, audit UI, workers, proxy/CI/ADR, UI package.

---

## 6. Updating This File

Whenever a step is completed, append:

* completion date
* last completed range
* next range

This keeps new AI chats aligned with the current implementation point.