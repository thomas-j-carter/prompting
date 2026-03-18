# Ardtire Platform — Project Context

## 1. Project Overview

The Ardtire Platform is a digital governance platform for a constitutional civic institution.

It supports:

- public institutional presence
- constitutional governance
- member proposals and ballots
- ratification of constitutional amendments
- official publication and gazette-like notices
- civic participation
- institutional transparency
- historical traceability of governance actions

The platform must preserve:

- governance integrity
- deterministic constitutional evolution
- auditable institutional history
- clean separation between systems

---

## 2. Monorepo Structure

The project uses a pnpm monorepo.

```text
/
apps/
  web
  cms

services/
  governance-api
  workers

packages/
  config
  contracts
  auth
  shared
  governance-sdk
  ui

infra/
  docker
  keycloak
  nginx
  postgres

tools/
  scripts

docs/
  architecture
  governance
  product
  data
  runbooks
  ai
````

---

## 3. Core Systems

### apps/web

Frontend application.

Stack:

* TanStack Start
* SolidJS
* TypeScript
* Tailwind
* TanStack Router
* TanStack Query

Responsibilities:

* public website
* member portal
* proposal browsing and submission
* ballot viewing and voting
* staff/admin governance screens

The web app owns no canonical institutional data.

---

### services/governance-api

Canonical governance backend.

Stack:

* Node
* Fastify
* Prisma
* PostgreSQL
* Zod

Responsibilities:

* constitution records
* constitutional versions
* proposal lifecycle
* ballots and votes
* ratification events
* members and applications
* governance audit logs

This is the canonical authority for governance data.

---

### apps/cms

Editorial CMS.

Stack:

* Payload CMS
* PostgreSQL

Responsibilities:

* public pages
* news
* publications
* events
* offices
* committees
* navigation/site settings
* media

CMS does not own governance records.

---

### Keycloak

Identity provider.

Responsibilities:

* authentication
* OIDC
* SSO
* sessions
* MFA
* client registration

Keycloak authenticates users but does not determine governance rights.

---

### Decidim

Civic participation platform.

Responsibilities:

* assemblies
* consultations
* debates
* participatory processes
* public civic discussion

Decidim does not own constitutional authority.

---

### Search

Search indexes public content and public governance records.

Search data is derived, not canonical.

---

### Workers

Background job system for:

* search indexing
* publication/revalidation sync
* constitution materialization
* notifications
* async governance side effects

---

## 4. Governance Domain Model

### Constitution

* constitution_documents
* constitution_versions
* constitution_sections

### Proposals

* proposals
* proposal_revisions
* amendment_operations

### Ballots

* ballots
* ballot_votes
* ballot_results

### Ratification

* ratification_events

### Membership

* users
* members
* membership_applications

### Audit

* audit_logs

---

## 5. Governance Lifecycle

The high-level constitutional governance workflow is:

```text
proposal draft
→ submitted
→ under review
→ admissible
→ scheduled for vote
→ ballot
→ vote
→ certification
→ ratification
→ constitutional version materialization
→ promulgation/publication
```

---

## 6. Constitutional Versioning Rules

The constitution evolves by ratified amendment operations.

Rules:

* exactly one effective constitutional version at a time
* historical versions are immutable
* amendment application must be deterministic
* new constitutional versions are generated from ratified proposals
* constitutional publication must reflect the currently effective version

---

## 7. Ownership Rules

### Governance API owns

* constitution
* proposals
* ballots
* votes
* ratification
* membership
* audit

### CMS owns

* editorial content
* publications
* informational pages
* media metadata

### Keycloak owns

* user authentication
* sessions
* identity claims

### Decidim owns

* civic participation content
* debates
* participatory spaces

### Search owns

* search indexes only

The web app owns no canonical persistent domain records.

---

## 8. Architecture Principles

The platform follows these principles:

1. Single source of truth per domain
2. API-first system boundaries
3. Governance authority isolated from editorial and civic systems
4. Immutable historical governance records where required
5. Deterministic governance workflows
6. Strict TypeScript
7. Clean package boundaries
8. No direct cross-service DB writes
9. Derived data is never canonical

---

## 9. Authentication and Authorization

Authentication:

* Keycloak
* OIDC Authorization Code Flow + PKCE

Authorization:

* enforced in Governance API
* based on:

  * authenticated identity
  * local user mapping
  * membership status
  * role/permission mapping
  * resource ownership
  * lifecycle state

Authentication is centralized.
Authorization is local to platform services.

---

## 10. Route Areas

### Public

* homepage
* informational pages
* constitution
* proposals
* ballots
* gazette
* publications
* news
* search

### Member

* dashboard
* profile
* membership status
* proposal creation
* proposal list
* voting pages

### Staff

* application review
* proposal review
* ballot certification
* promulgation queue
* constitution versions
* audit

### Admin

* dashboard
* role management
* integrations
* system config

---

## 11. Documentation Set

Key docs already defined for the project include:

### Architecture

* overview.md
* system-boundaries.md
* auth-keycloak.md
* governance-api.md
* web.md
* cms.md
* decidim-integration.md
* search.md
* api-contract-manifest.md
* integration-manifest.md
* non-functional-requirements.md
* coding-standards.md

### Governance

* constitutional-model.md
* canonical-versioning.md
* proposal-lifecycle.md
* publication-flow.md
* ratification.md
* ballot-rules.md

### Product

* content-ownership.md
* membership.md
* route-map.md
* roles-and-permissions.md
* route-manifest.md

### Data

* database-entity-manifest.md

### Runbooks

* local-development.md
* deploy-web.md
* deploy-governance-api.md
* deploy-cms.md
* rotate-keycloak-secrets.md
* certify-constitutional-ballot.md

---

## 12. Current Implementation Strategy

The repository is being implemented file-by-file in deterministic order.

Approximate total:

* ~350 files

The implementation is being organized into steps such as:

* Step 2A, 2B, 2C...
* Step 3A, 3B, 3C...

The pattern is:

1. define the file order
2. write file contents in exact order
3. maintain architectural consistency while building

---

## 13. How AI Should Continue Work

When continuing implementation:

* follow the architecture docs
* follow the ownership model
* do not invent alternate architecture
* keep strong boundaries
* write strict TypeScript
* keep public/member/staff/admin areas distinct
* treat Governance API as canonical institutional backend
* treat CMS as editorial-only
* treat Decidim as participatory-only
* prefer explicit modules, DTOs, schemas, mappers, and services

---

## 14. Current Working State Placeholder

Update this section as the project progresses.

Example:

```text
Current implementation step: Step 3E
Last completed files: 1–40
Next files to write: 41–50
```
