# `docs/architecture/MASTER_ARCHITECTURE.md`

# Ardtire Platform — Master Architecture Specification

Version: 1.0  
Status: Canonical Architecture Document

This document provides the complete architectural description of the Ardtire Platform.

It consolidates the architecture defined across the architecture documentation set and serves as the authoritative system overview.

---

# 1. Platform Mission

The Ardtire Platform is a digital governance system supporting a constitutional civic institution.

The platform provides infrastructure for:

- constitutional governance
- member proposals and ballots
- ratification of amendments
- institutional publication
- civic participation
- transparent governance records

The platform must support long-term institutional continuity and governance integrity.

---

# 2. Architectural Goals

The platform architecture must provide:

**Governance Integrity**

Constitutional authority must be preserved and auditable.

**Deterministic Governance**

Governance workflows must produce deterministic outcomes.

**Institutional Transparency**

Public governance records must remain accessible.

**Domain Separation**

Editorial content, governance authority, identity, and civic participation must remain separate.

**Historical Preservation**

All constitutional history must remain immutable.

---

# 3. System Overview

The platform consists of the following major systems:

| System | Purpose |
|------|------|
| Web Application | Public website and governance UI |
| Governance API | Canonical governance backend |
| CMS | Editorial content management |
| Keycloak | Identity provider |
| Decidim | Civic participation platform |
| Search | Indexing and discovery |
| Workers | Asynchronous background processing |

These systems interact through defined API boundaries.

---

# 4. Repository Architecture

The project uses a pnpm monorepo.

```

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

```

The repository is structured to isolate domains and maintain clean system boundaries.

---

# 5. System Components

## 5.1 Web Application

Location:

```

apps/web

```

Technology stack:

- TanStack Start
- SolidJS
- TypeScript
- Tailwind
- TanStack Router
- TanStack Query

Responsibilities:

- public institutional website
- constitutional viewing
- proposal browsing
- ballot voting interface
- member portal
- staff/admin governance interface

The web application is a presentation layer and does not own canonical institutional data.

---

## 5.2 Governance API

Location:

```

services/governance-api

```

Technology stack:

- Node.js
- Fastify
- Prisma ORM
- PostgreSQL
- Zod validation

Responsibilities:

- constitution records
- constitutional versions
- proposal lifecycle
- ballots and voting
- ratification events
- membership management
- governance audit logs

This service is the **canonical governance authority**.

No other system may mutate governance records.

---

## 5.3 CMS

Location:

```

apps/cms

```

Technology stack:

- Payload CMS
- PostgreSQL

Responsibilities:

- informational pages
- news
- publications
- events
- offices
- committees
- site navigation
- media assets

The CMS manages editorial content and does not own governance records.

---

## 5.4 Identity Provider

System:

Keycloak

Responsibilities:

- authentication
- OIDC login
- SSO
- user sessions
- MFA
- client registration

Keycloak authenticates users but does not determine governance permissions.

---

## 5.5 Civic Participation Platform

System:

Decidim

Responsibilities:

- assemblies
- consultations
- participatory processes
- civic debates

Decidim facilitates civic participation but does not control constitutional authority.

---

## 5.6 Search System

Search indexes public platform content including:

- CMS pages
- publications
- news
- public governance records

Search data is derived and not canonical.

---

## 5.7 Worker Services

Location:

```

services/workers

```

Responsibilities:

- search indexing
- publication synchronization
- constitution materialization
- notification dispatch
- asynchronous governance side effects

---

# 6. Domain Model

The governance domain contains six major entity groups.

---

## Constitution

Entities:

- constitution_documents
- constitution_versions
- constitution_sections

The constitution is versioned.

Exactly one version may be effective at a time.

Historical versions remain immutable.

---

## Proposals

Entities:

- proposals
- proposal_revisions
- amendment_operations

Proposals define potential constitutional amendments.

Amendments target specific constitutional sections.

---

## Ballots

Entities:

- ballots
- ballot_votes
- ballot_results

Ballots represent voting events where members vote on proposals.

Results are certified before ratification.

---

## Ratification

Entities:

- ratification_events

Ratification formally adopts a proposal after successful ballot certification.

---

## Membership

Entities:

- users
- members
- membership_applications

User identity originates in Keycloak.

Members represent institutional participants with governance rights.

---

## Audit

Entities:

- audit_logs

Audit logs record governance actions and must remain immutable.

---

# 7. Governance Workflow

The constitutional amendment lifecycle follows this process:

```

proposal draft
→ proposal submission
→ institutional review
→ admissibility determination
→ ballot scheduling
→ voting period
→ ballot certification
→ ratification
→ constitutional version generation
→ promulgation/publication

```

Each stage must be enforced through explicit state transitions.

---

# 8. Constitutional Versioning

The constitution evolves through ratified amendment operations.

Rules:

- exactly one effective constitutional version exists
- historical versions remain immutable
- amendment application must be deterministic

Version generation process:

```

ratified proposal
→ extract amendment operations
→ apply operations to current version
→ validate structural integrity
→ generate new constitutional version
→ mark version effective

```

The public constitution always reflects the effective version.

---

# 9. Authentication and Authorization

Authentication is provided by Keycloak using OIDC.

Identity key:

```

sub

```

Authorization is enforced by platform services based on:

- membership status
- governance roles
- resource ownership
- workflow stage

Authentication and authorization are intentionally separated.

---

# 10. System Boundaries

Each system owns a specific domain.

### Governance API owns

- constitution
- proposals
- ballots
- votes
- ratification
- membership
- audit

### CMS owns

- pages
- publications
- news
- events
- offices
- committees

### Keycloak owns

- authentication
- sessions
- identity claims

### Decidim owns

- civic participation content
- assemblies
- debates

### Search owns

- search indexes only

The web application owns no canonical persistent data.

---

# 11. Route Domains

The web application contains four route areas.

### Public

- homepage
- informational pages
- constitution
- proposals
- ballots
- publications
- news
- search

### Member

- dashboard
- membership status
- proposal creation
- proposal browsing
- voting interface

### Staff

- membership application review
- proposal review
- ballot certification
- promulgation management
- constitution version management

### Admin

- role management
- integration configuration
- system administration

---

# 12. Architectural Principles

The platform follows these design rules.

1. Single source of truth per domain
2. API-first system boundaries
3. Deterministic governance workflows
4. Immutable historical governance records
5. Strict TypeScript across services
6. Clear separation of identity, governance, editorial, and civic systems
7. No cross-service database writes
8. Derived data must not be treated as canonical

---

# 13. Deployment Architecture

Production deployments typically include:

- web application
- governance API
- CMS
- Keycloak
- Decidim
- PostgreSQL databases
- reverse proxy
- search service
- worker services

Each service may scale independently.

---

# 14. Security Considerations

Recommended controls include:

- MFA for privileged users
- strict token validation
- secure secret management
- database encryption at rest
- audit logging of governance actions
- role-based access control enforcement

---

# 15. Documentation Hierarchy

The architecture documentation set includes:

### Architecture

- overview.md
- system-boundaries.md
- governance-api.md
- web.md
- cms.md
- search.md
- decidim-integration.md
- coding-standards.md
- integration-manifest.md

### Governance

- constitutional-model.md
- canonical-versioning.md
- proposal-lifecycle.md
- publication-flow.md
- ratification.md

### Product

- membership.md
- route-map.md
- content-ownership.md

### Data

- database-entity-manifest.md

### Runbooks

- local-development.md
- deploy-web.md
- deploy-governance-api.md
- deploy-cms.md
- rotate-keycloak-secrets.md
- certify-constitutional-ballot.md

---

# 16. Evolution Policy

Architecture changes must follow these principles:

- maintain domain boundaries
- preserve canonical data ownership
- maintain deterministic governance workflows
- document changes through architecture updates and ADRs

---

# 17. Implementation Strategy

The repository is implemented incrementally using a deterministic file creation order.

Approximately 350 files will be created.

The implementation phases include:

1. repository bootstrap
2. documentation
3. shared packages
4. governance API
5. CMS
6. web application
7. infrastructure
8. workers
9. CI/CD

The repository should remain buildable at each stage.

---

# 18. Future Extensions

Possible future enhancements include:

- additional governance processes
- enhanced civic participation integrations
- expanded publication systems
- additional institutional record systems
- analytics and reporting systems

Future changes must preserve the core architectural principles.

---

# 19. Summary

The Ardtire Platform architecture separates governance authority, editorial content, identity, and civic participation into distinct systems.

The Governance API acts as the canonical institutional backend, while the web application provides the user interface.

This architecture ensures:

- governance integrity
- institutional transparency
- deterministic constitutional evolution
- long-term maintainability
