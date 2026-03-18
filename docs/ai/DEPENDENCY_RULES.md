# Dependency Rules

## Purpose

This document defines allowed dependency directions in the Ardtire Platform monorepo.

## Core principles

1. Apps depend on packages, never on service internals.
2. Services may depend on packages, never on app internals.
3. Packages should remain leaf-like where practical and must not depend on apps or services.
4. Cross-service database access is forbidden.
5. Shared contracts belong in `packages/contracts`.
6. Shared auth helpers belong in `packages/auth`.
7. Shared config helpers belong in `packages/config`.
8. Shared API clients belong in `packages/governance-sdk`.
9. Shared UI primitives belong in `packages/ui` when introduced.
10. Avoid circular dependencies everywhere.

## Allowed dependency directions

### apps/web

May depend on:
- `packages/config`
- `packages/contracts`
- `packages/auth`
- `packages/governance-sdk`
- `packages/shared`
- `packages/ui`

Must not depend on:
- `services/governance-api/src/*`
- `services/workers/*`
- `apps/cms/*`

### apps/cms

May depend on:
- `packages/config`
- `packages/contracts` where DTO reuse is intentional
- `packages/shared`
- `packages/ui` only if explicitly desired later

Must not depend on:
- `apps/web/*`
- `services/governance-api/src/*`
- `services/workers/*`

### services/governance-api

May depend on:
- `packages/config`
- `packages/contracts`
- `packages/auth`
- `packages/shared`

Must not depend on:
- `apps/web/*`
- `apps/cms/*`
- `packages/governance-sdk`
- `packages/ui`

### services/workers

May depend on:
- `packages/config`
- `packages/contracts`
- `packages/shared`
- specific service-facing internal libraries only if they are deliberately extracted into packages

Must not depend on:
- `apps/web/*`
- `apps/cms/*`
- raw imports from app route/components layers

## Data ownership rules

- Governance canonical data belongs only to Governance API + governance database.
- Editorial canonical data belongs only to CMS + CMS database.
- Identity/authentication belongs only to Keycloak.
- Search indexes are derived only.
- Decidim is never the constitutional authority.

## Current implemented package usage

As of the current continuation point:
- `apps/web` consumes `@ardtire/governance-sdk`
- `@ardtire/governance-sdk` consumes `@ardtire/contracts`
- Governance API exposes typed read endpoints that the SDK calls

## Next dependency-safe expansion

1. Add `packages/shared` for pure utilities only.
2. Add `packages/ui` for reusable UI primitives only.
3. Keep command-side Governance API logic inside `services/governance-api` until a genuinely reusable package seam appears.
