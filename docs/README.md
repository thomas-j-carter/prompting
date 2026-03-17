## FILE: `README.md`

# Ardtire Society Civic Governance Platform

The Ardtire Society Civic Governance Platform is a production-minded civic governance web platform for managing membership, governance bodies, proposals, deliberation, voting, certification, publication, records, transparency, and institutional administration across public, member, officer, and administrative experiences.

This repository is intended to become the Society’s canonical digital operating environment for structured civic self-governance.

---

## Repository Status

This repository is intended to house a serious, implementation-first platform with:

- a public institutional website
- an authenticated member portal
- an officer and administrative workspace
- a canonical governance API
- a content-management boundary
- explicit governance workflows
- auditability and traceability
- production-minded deployment and testing foundations

Unless explicitly verified in the current environment, documentation in this repository should be read as **implementation-target documentation**, not as proof that every service is already running, tested, or production-ready.

Use the distinction below consistently:

- **Generated**: files and implementation artifacts exist
- **Reviewed**: artifacts have been manually checked for coherence
- **Verified**: artifacts have been run, tested, or validated in the real environment

Do not treat generated work as verified work without explicit verification.

---

## Product Purpose

The platform exists to replace fragmented governance operations, ad hoc recordkeeping, and disconnected institutional workflows with one coherent system for:

- identity and standing management
- membership intake and status changes
- governance bodies and offices
- proposal and measure workflows
- voting and outcome handling
- certification and ratification
- notices, records, and official publication
- archives and institutional memory
- public transparency
- administrative control

This is not a generic social platform, forum, or content website. It is a governance platform for a real institution.

---

## Core Principles

The implementation should consistently reflect the following principles:

- institutional legitimacy
- explicit process
- procedural clarity
- role-aware and standing-aware access control
- canonical governance state
- transparency with proper scope
- traceability and accountability
- durable institutional memory
- separation of concerns
- software-enforced governance discipline
- production seriousness
- reproducible engineering communication

---

## Expected Product Surfaces

The platform is expected to include the following major surfaces:

### Public Civic Website

The public-facing surface for:

- institutional information
- constitutional materials
- notices
- public records
- published governance outputs
- transparency materials
- public communications

### Member Portal

The authenticated member experience for:

- standing and participation context
- active governance matters
- member notices
- proposal review
- discussion access where permitted
- voting access where eligible
- records access where permitted

### Officer and Administrative Workspace

The internal operational surface for:

- membership case handling
- governance body administration
- office-holder administration
- proposal supervision
- publication review
- records management
- moderation support
- audit review
- configuration and oversight

### Canonical Governance API

The authoritative domain mutation and rule-enforcement layer for:

- governance state changes
- administrative actions
- permissions and lifecycle enforcement
- canonical data access patterns
- contract-driven integration with frontend and internal consumers

### CMS and Publication Layer

The editorial and content-management layer for:

- public pages
- governance information
- notices
- news
- institutional materials
- content publication workflows

The CMS is not the canonical source of truth for governance state mutations.

---

## Intended High-Level Architecture

The project is expected to follow a modular-monolith-first architecture in a polyglot monorepo, centered on TypeScript for the main application surfaces.

### Preferred Stack

- **Frontend:** TanStack Start with SolidJS and TypeScript
- **Backend:** Hono-based TypeScript governance API
- **Database:** PostgreSQL
- **ORM / schema tooling:** Prisma
- **Authentication / SSO:** Keycloak
- **CMS:** Payload
- **Participation integration boundary:** Decidim
- **Object storage:** S3-compatible storage
- **Testing:** unit, integration, end-to-end, and contract testing
- **Package manager:** pnpm
- **Repository style:** polyglot monorepo without Bazel
- **CI/CD:** GitHub Actions
- **Deployment style:** cloud-first, containerized

---

## Expected Repository Layout

The repository is intended to use a structure similar to the following:

```text
apps/
  web/           # public + member + admin web application
  gov-api/       # canonical governance API
  cms/           # Payload CMS
  worker/        # background jobs, scheduled work, async processing
  auth-config/   # Keycloak config, realms, clients, automation support

packages/
  config/        # shared configuration and environment helpers
  types/         # shared domain and DTO types
  validation/    # shared validation schemas
  domain/        # core domain logic and state machine logic
  db/            # Prisma schema, database access, repositories
  auth/          # auth/session/policy helpers
  gov-client/    # typed governance API client
  ui/            # shared UI primitives and design-system building blocks
  testing/       # test utilities, fixtures, helpers

docs/
  architecture/
  setup/
  testing/
  deployment/
  reference/
  ai/
````

Actual contents may evolve, but major boundary changes should be intentional and documented.

---

## Canonical Source-of-Truth Boundaries

The system should preserve the following source-of-truth boundaries:

### Governance API

The governance API is the canonical mutation layer for governance state changes.

It should own:

* proposal lifecycle mutations
* membership lifecycle mutations
* voting state changes
* certification and ratification operations
* audit-relevant governance actions
* visibility and workflow enforcement at the domain level

### Database

The primary relational database is the canonical persistence layer for governance state and institutional records.

### CMS

The CMS owns editorial content and content presentation management, but not canonical governance mutations.

### Keycloak

Keycloak owns identity/authentication concerns, but not institutional standing or governance-specific authority rules.

### Decidim

Decidim may support participation workflows at the boundary, but canonical governance state must remain coherent within the primary platform.

---

## Core Governance Workflows

The platform is expected to support the following major workflows:

* public information workflow
* membership application workflow
* membership status administration workflow
* member access workflow
* proposal authoring workflow
* proposal advancement workflow
* deliberation workflow
* voting workflow
* certification workflow
* ratification workflow
* publication workflow
* archival and recordkeeping workflow
* administrative workflow

These workflows should be represented as explicit domain processes rather than loose UI-only interactions.

---

## Local Development

See:

* `docs/setup/local-development.md`
* `docs/reference/environment-variables.md`

At a high level, local development is expected to involve:

1. installing Node.js and pnpm
2. configuring local environment variables
3. bringing up required services such as PostgreSQL and Keycloak
4. installing dependencies
5. running the web app, API, CMS, and supporting services in development mode

Actual scripts and commands should match the implementation in the repo. Do not assume a command works unless it has been verified in the current environment.

---

## Testing

See:

* `docs/testing/testing-strategy.md`

The project should eventually support:

* domain-level unit tests
* API integration tests
* OpenAPI contract tests
* end-to-end tests for critical workflows
* migration and seed validation from clean state
* environment and boot verification for critical services

Testing should be added throughout implementation, not only at the end.

---

## Deployment

See:

* `docs/deployment/deployment-overview.md`

The platform is intended to support at least:

* local
* test
* staging
* production

with separate deployable surfaces for:

* web
* governance API
* Keycloak
* CMS
* PostgreSQL
* worker
* optional Decidim deployment

---

## Documentation Index

### Core docs

* `README.md`
* `docs/architecture/overview.md`
* `docs/setup/local-development.md`
* `docs/testing/testing-strategy.md`
* `docs/deployment/deployment-overview.md`
* `docs/reference/environment-variables.md`

### AI and workflow docs

* `docs/ai/PHASE_EXIT_CHECKLISTS.md`
* `docs/ai/RECOMMENDED_EXECUTION_ORDER.md`
* prompt-stack files in `docs/ai/`

---

## Engineering Standards

The implementation should favor:

* strict typing
* explicit validation at boundaries
* end-to-end coherence
* explicit assumptions
* production-minded simplicity
* deterministic repository structure
* clear bounded contexts
* testability
* observability
* honest documentation about what is assumed versus verified

Avoid:

* hand-waving
* accidental architectural drift
* hidden coupling between apps and packages
* generic CRUD modeling where governance semantics matter
* overstating production readiness before verification

---

## Verification Notes

When reviewing implementation progress, explicitly distinguish between:

* what is designed
* what is generated
* what is reviewed
* what is actually verified

Claims such as “working,” “production-ready,” “tested,” or “fully integrated” should only be used when that status has actually been established.

---

## Next Recommended Documentation Companion

If this repo is being built from scratch, the next docs to create or maintain alongside implementation are:

* a domain model reference
* a state-machine reference
* an API contract overview
* a seed-data strategy document
* a runbook and operations guide
* a security and permissions model reference