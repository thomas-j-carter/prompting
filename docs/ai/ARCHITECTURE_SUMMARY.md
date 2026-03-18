# Ardtire Platform — Architecture Summary

This document is a compressed technical summary of the entire Ardtire Platform architecture.

It exists so AI systems and engineers can rapidly reconstruct the project context.

This file should be used together with:

- docs/ai/PROJECT_CONTEXT.md
- docs/ai/AI_RULES.md
- docs/ai/FILE_IMPLEMENTATION_ORDER.md
- docs/ai/REPO_BLUEPRINT.md

---

# 1. Platform Mission

The Ardtire Platform provides digital infrastructure for a constitutional civic institution.

The platform supports:

- constitutional governance
- member proposals and ballots
- ratification of constitutional amendments
- institutional publication
- civic participation
- public transparency
- historical governance records

The system must maintain:

- deterministic governance workflows
- immutable constitutional history
- strong domain boundaries
- auditability of governance actions

---

# 2. Monorepo Structure

The repository uses a pnpm workspace.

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

# 3. System Components

## Web Application

Location:

```
apps/web
```

Stack:

* TanStack Start
* SolidJS
* TypeScript
* Tailwind
* TanStack Router
* TanStack Query

Responsibilities:

* public institutional website
* member portal
* governance participation UI
* staff/admin governance interface

The web app does not own canonical data.

---

## Governance API

Location:

```
services/governance-api
```

Stack:

* Node
* Fastify
* Prisma
* PostgreSQL
* Zod validation

Responsibilities:

* constitution records
* constitutional versions
* proposal lifecycle
* ballots and votes
* ratification events
* membership
* governance audit logs

The Governance API is the canonical institutional backend.

---

## CMS

Location:

```
apps/cms
```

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
* navigation configuration
* media assets

CMS manages editorial content only.

---

## Identity Provider

System:

Keycloak

Responsibilities:

* authentication
* OIDC login
* SSO
* sessions
* MFA
* client registration

Authentication occurs centrally.

Authorization occurs in platform services.

---

## Civic Participation

System:

Decidim

Responsibilities:

* assemblies
* consultations
* participatory processes
* civic discussion spaces

Decidim does not own constitutional authority.

---

## Search

Search indexes public platform content.

Indexed sources include:

* CMS pages
* publications
* news
* public governance records

Search stores derived data only.

---

## Workers

Location:

```
services/workers
```

Responsibilities:

* search indexing
* publication synchronization
* constitution materialization
* notification dispatch
* asynchronous governance processing

---

# 4. Governance Domain Model

The governance domain contains six major entity groups.

---

## Constitution

Entities:

* constitution_documents
* constitution_versions
* constitution_sections

The constitution is versioned.

Exactly one constitutional version may be effective at a time.

Historical versions are immutable.

---

## Proposals

Entities:

* proposals
* proposal_revisions
* amendment_operations

Proposals may include structured amendment operations targeting constitutional sections.

---

## Ballots

Entities:

* ballots
* ballot_votes
* ballot_results

Ballots represent voting events.

Votes are cast by members.

Results are certified.

---

## Ratification

Entities:

* ratification_events

Ratification represents formal adoption after successful ballot certification.

---

## Membership

Entities:

* users
* members
* membership_applications

User identity originates in Keycloak.

Members are platform-level institutional participants.

---

## Audit

Entities:

* audit_logs

Audit logs record governance actions.

They must remain immutable.

---

# 5. Governance Lifecycle

The constitutional amendment lifecycle follows this process.

```text
proposal draft
→ submitted
→ under review
→ admissible
→ ballot scheduled
→ ballot opens
→ voting
→ ballot closes
→ certification
→ ratification
→ constitutional materialization
→ promulgation/publication
```

Each stage must be enforced through explicit state transitions.

---

# 6. Constitutional Versioning

Constitutional evolution follows strict rules.

Principles:

* single effective version
* immutable history
* deterministic amendment application

Materialization process:

```text
ratified proposal
→ extract amendment operations
→ select base version
→ apply operations
→ validate structural integrity
→ generate new constitutional version
→ mark effective
```

The effective constitution always reflects the latest promulgated version.

---

# 7. System Boundaries

Each system has a clearly defined domain.

---

## Governance API owns

* constitution
* proposals
* ballots
* votes
* ratification
* membership
* audit

---

## CMS owns

* pages
* publications
* news
* events
* offices
* committees
* navigation configuration
* media metadata

---

## Keycloak owns

* authentication
* sessions
* identity claims

---

## Decidim owns

* civic participation content
* participatory discussions
* assemblies and consultations

---

## Search owns

* search indexes only

---

# 8. Authentication and Authorization

Authentication:

Keycloak using OIDC Authorization Code Flow + PKCE.

Identity key:

```
sub
```

Authorization:

enforced by Governance API.

Permissions depend on:

* membership status
* governance roles
* proposal ownership
* ballot eligibility
* lifecycle stage

---

# 9. Route Domains

The web app contains four major route areas.

---

## Public

* homepage
* institutional pages
* constitution
* proposals
* ballots
* publications
* news
* search

---

## Member

* dashboard
* profile
* membership status
* proposal creation
* proposal browsing
* voting interface

---

## Staff

* membership applications
* proposal review
* ballot certification
* promulgation management
* constitutional version management
* governance audit

---

## Admin

* system configuration
* role management
* integration configuration

---

# 10. Architecture Principles

The platform follows these design rules.

1. Single source of truth per domain
2. API-first boundaries
3. Deterministic governance workflows
4. Immutable historical governance records
5. Strict TypeScript
6. Explicit service boundaries
7. No cross-service database writes
8. Derived data is not canonical

---

# 11. Implementation Strategy

The repository is implemented in deterministic order.

Implementation phases:

1. root setup
2. architecture docs
3. shared packages
4. governance API
5. CMS
6. web
7. infra
8. workers
9. CI/CD

Approximate total files:

~350.

Files are written sequentially in numbered steps.

---

# 12. AI Continuation Instructions

When AI continues work on this repository:

1. read the AI context documents
2. determine the current implementation step
3. generate the next files in sequence
4. maintain architectural boundaries
5. avoid inventing alternate architecture

---

# 13. AI Context Files

The AI continuation pack consists of:

```
docs/ai/PROJECT_CONTEXT.md
docs/ai/AI_RULES.md
docs/ai/FILE_IMPLEMENTATION_ORDER.md
docs/ai/REPO_BLUEPRINT.md
docs/ai/ARCHITECTURE_SUMMARY.md
```

These documents together allow the full project architecture to be reconstructed in new AI chats.

---

# 14. Current Progress Placeholder

Example:

```
Current step: Step 3E
Files completed: 1–40
Next files: 41–50
```

Update this section as implementation progresses.

---

# Your AI continuation pack is now complete

You now have **five files that make large-project AI work dramatically easier**:

docs/ai/PROJECT_CONTEXT.md
docs/ai/AI_RULES.md
docs/ai/FILE_IMPLEMENTATION_ORDER.md
docs/ai/REPO_BLUEPRINT.md
docs/ai/ARCHITECTURE_SUMMARY.md