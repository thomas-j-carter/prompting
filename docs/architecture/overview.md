FILE: `docs/architecture/overview.md`

```md
# Architecture Overview

This document describes the intended architecture of the Ardtire Society Civic Governance Platform at a system level.

It is meant to answer five questions clearly:

1. What is the system?
2. What are its major parts?
3. What owns which responsibilities?
4. How do the major flows move through the system?
5. What architectural principles constrain future implementation?

Unless explicitly verified in the current environment, this document should be treated as an architecture target and source-of-truth guide, not proof that every component is already implemented.

---

## 1. Architectural Goal

The platform must function as a serious digital operating environment for a membership-based civic institution.

The architecture must support:

- formal governance workflows
- role-aware and standing-aware access
- explicit lifecycle transitions
- durable records
- auditability and traceability
- public transparency with proper scoping
- strong separation between governance state, editorial content, and participation surfaces
- long-term maintainability by a small but serious engineering team

The architecture should feel institutional, durable, and procedurally disciplined rather than startup-like or socially improvisational.

---

## 2. Architecture Style

### Primary Architecture Style

The recommended implementation style is:

- **modular monolith first**
- strong bounded contexts
- contract-driven APIs
- explicit domain workflows
- cloud-first deployment
- separate operational surfaces where appropriate

This means the system should behave like one coherent platform while still respecting strong module boundaries internally.

### Why Modular Monolith First

The platform has substantial complexity, but it does not initially require speculative distributed microservice complexity.

A modular monolith first approach provides:

- lower operational complexity
- easier local development
- simpler transaction handling
- clearer domain ownership
- easier refactoring during the early lifecycle
- fewer early cross-service consistency problems

The architecture should leave room for future extraction where justified, but it should not assume that decomposition is automatically better.

---

## 3. Major System Surfaces

The platform consists of the following primary surfaces.

### 3.1 Public Website

Purpose:

- communicate institutional identity
- present public records and notices
- publish public-facing governance outputs
- provide a serious public information architecture

Technology direction:

- TanStack Start + SolidJS
- CMS-driven content integration where appropriate
- conservative read access to public governance data where appropriate

### 3.2 Member Portal

Purpose:

- give authenticated members a clear operating surface
- show standing, permissions, notices, proposals, and participation opportunities
- provide access to governance actions appropriate to member status

Technology direction:

- same primary web application surface as the public site
- route and visibility separation for authenticated content
- governance API as canonical data/action source

### 3.3 Officer / Administrative Workspace

Purpose:

- handle operational governance tasks
- supervise workflows
- manage memberships, bodies, offices, and records
- review audits and maintain institutional order

Technology direction:

- same main web surface or strongly shared frontend foundation
- higher-privilege routes and route guards
- explicit permission and authority evaluation

### 3.4 Canonical Governance API

Purpose:

- serve as the authoritative mutation layer for governance state
- enforce domain rules, lifecycle rules, and permission checks
- expose contract-defined endpoints for internal frontend consumption
- provide conservative public reads where appropriate

Technology direction:

- Hono-based TypeScript API
- OpenAPI-driven contract discipline
- validation at the boundary
- strong coordination with domain and database packages

### 3.5 Content / Publication Layer

Purpose:

- manage public pages, notices, news, governance information, and institutional materials
- support editorial workflow
- separate content management from governance mutation logic

Technology direction:

- Payload CMS
- clear boundary between editorial content and governance state

### 3.6 Supporting Infrastructure

Includes:

- PostgreSQL
- object storage
- transactional email
- worker/background jobs
- Keycloak
- observability tooling
- CI/CD automation
- optional Decidim boundary integration

---

## 4. System Context

At a high level, the platform sits in the center of several responsibilities:

- identity and access
- governance workflows
- public communication
- institutional records
- member interaction
- admin oversight
- publication management
- integrations

### External Systems

The architecture must account for these major external systems:

#### Keycloak
Owns authentication and identity federation concerns.

#### PostgreSQL
Owns canonical relational persistence for governance state and institutional records.

#### Payload CMS
Owns editorial content and content publication workflows.

#### S3-Compatible Storage
Owns document/media/blob storage needs.

#### Transactional Email Provider
Owns outbound notification email delivery.

#### Decidim
May support participation or discussion integration at the boundary.

#### Observability Stack
Owns metrics, logs, health, and error tracking aggregation.

The system must use these integrations without letting them become ambiguous owners of governance state.

---

## 5. Core Bounded Contexts

The architecture should preserve explicit bounded contexts. At a minimum, the following contexts matter:

### Identity and Authentication

Concerns:

- login/session identity
- provider integration
- account context

Non-goals of this context:

- it should not be treated as the owner of membership standing or governance legitimacy by itself

### Authorization and Policy

Concerns:

- role-aware access
- standing-aware access
- office-aware access
- workflow-stage-aware access
- visibility enforcement

This is a major architectural concern, not a minor middleware detail.

### Membership and Standing

Concerns:

- applications
- approvals/rejections
- suspensions/restorations
- resignations
- lifecycle and standing state

### Governance Structures

Concerns:

- bodies
- offices
- office holders
- authority periods
- appointments and terms

### Proposals and Measures

Concerns:

- governance instruments
- proposal types
- authorship/sponsorship
- lifecycle movement
- readiness for voting

### Voting and Outcomes

Concerns:

- voting windows
- eligibility
- quorum/threshold rules
- vote capture
- result determination
- certification
- ratification

### Records, Notices, and Publication

Concerns:

- public notices
- governance outputs
- records
- registers
- publication states
- archival behavior

### Audit and Rule Context

Concerns:

- actor
- action
- prior state
- next state
- reason
- role/authority context
- rule version references

### Content Management

Concerns:

- public pages
- institutional information
- editorial publication
- structured content collections

This context must remain separate from canonical governance mutation logic.

---

## 6. Source-of-Truth Boundaries

One of the most important architectural rules is clear ownership.

### 6.1 Governance API Owns Canonical Domain Operations

The governance API is the canonical owner of:

- membership lifecycle mutations
- proposal lifecycle mutations
- governance action mutations
- voting and outcome mutations
- certification and ratification actions
- publication state transitions where governance logic applies

### 6.2 Database Owns Canonical Persistence

The primary relational database is the canonical persistence layer for:

- governance state
- institutional records
- audit context
- workflow state
- permissions-related state where modeled internally

### 6.3 CMS Owns Editorial Content

The CMS owns:

- page content
- news
- informational content
- public institutional reference material
- editorial metadata

The CMS does **not** own canonical governance mutation behavior.

### 6.4 Keycloak Owns Identity Authentication

Keycloak owns:

- authentication
- realm/client configuration
- token issuance and identity federation

Keycloak does **not** automatically define institutional standing or governance authority.

### 6.5 Decidim Is a Boundary, Not a Source of Canonical Governance State

If used, Decidim should support participation or consultation workflows at the boundary, without becoming the canonical owner of governance state transitions.

---

## 7. Data Ownership Model

The system should avoid ambiguous data ownership. At a high level:

### Database-Owned Domains

- memberships
- standing states
- governance bodies
- offices
- office holders
- proposals
- votes
- outcomes
- certifications
- ratifications
- records
- audit events
- rule-version references
- publication state where governance-owned

### CMS-Owned Content

- public pages
- notices where editorial-only
- institutional overview content
- governance reference material
- news and updates
- public navigation content

### Shared/Integrated Concerns

Some surfaces will combine governance and content data for presentation, but ownership must remain explicit.

---

## 8. Authn and Authz Model

### Authentication

Authentication should be handled through Keycloak, with the platform consuming identity/session context from the auth layer.

### Authorization

Authorization must be more nuanced than simple global roles.

The system should evaluate combinations of:

- identity
- membership standing
- platform role
- office-held authority
- workflow stage
- visibility level
- action type

This is especially important because governance legitimacy depends on more than whether a user is “logged in.”

### Practical Rule

Do not collapse all governance authority decisions into a simplistic role-only matrix if the actual institutional model is more nuanced.

---

## 9. State Machines and Rule Versioning

The architecture must support explicit lifecycle/state-machine-driven governance workflows.

Especially important areas include:

- membership application lifecycle
- membership standing lifecycle
- proposal lifecycle
- voting lifecycle
- certification lifecycle
- ratification lifecycle
- publication lifecycle
- archival lifecycle

These workflows should preserve:

- allowed transitions
- guards
- side effects
- terminal states
- actor context
- rule-version references where applicable

Outcome records should be able to answer not only “what happened,” but “under which procedural regime did it happen.”

---

## 10. Typical Request and Workflow Flows

### 10.1 Public Read Flow

1. Public visitor requests a page or public record
2. Web app resolves public route/content
3. CMS content and/or conservative public governance data is fetched
4. Response is rendered with only public-safe data

### 10.2 Authenticated Member Read Flow

1. User authenticates through Keycloak
2. Session/identity context is established
3. Web app resolves member route
4. Governance API evaluates visibility, standing, and permissions
5. Member-safe data is returned
6. UI renders the member-facing experience

### 10.3 Governance Mutation Flow

1. User initiates a governance action
2. Web app submits request to governance API
3. API validates input
4. API resolves identity and authority context
5. API evaluates lifecycle rules and domain invariants
6. API performs canonical state change
7. Audit context is written
8. Result is returned
9. Notifications and downstream effects may be triggered

### 10.4 Publication Flow

1. Record or notice is created internally
2. Internal workflow advances it toward publication readiness
3. Required review/certification/ratification rules are checked where applicable
4. Publication state transitions
5. Public-facing surfaces expose the now-published result
6. Archival and discoverability rules continue to apply

---

## 11. Monorepo Structure and Dependency Direction

The monorepo should encourage clean dependency direction.

A typical intended direction is:

- apps depend on packages
- higher-level packages may depend on lower-level shared packages
- domain logic should not depend on frontend concerns
- database access should not be tightly coupled to presentation concerns
- API handlers should orchestrate domain operations, not own all domain logic themselves

A healthy direction generally looks like:

- `packages/config` and `packages/types` are foundational
- `packages/validation`, `packages/domain`, `packages/db`, and `packages/auth` build on shared foundations
- `apps/gov-api` uses domain/db/auth/config packages
- `packages/gov-client` is generated from or aligned to API contracts
- `apps/web` consumes `gov-client`, auth, types, validation, and shared UI packages
- `apps/cms` remains content-focused
- `apps/worker` executes background or asynchronous platform tasks

---

## 12. Deployment Topology

The architecture is intended to support separate deployable units for:

- web application
- governance API
- worker
- CMS
- Keycloak
- PostgreSQL
- optionally Decidim

Even with separate services, the architecture should still feel like one coherent platform.

The deployment model should support:

- local
- test
- staging
- production

with secrets management, HTTPS, backups, health checks, logging, and environment isolation.

---

## 13. Observability and Operations

The architecture should support operations from the beginning, not only after feature completion.

At minimum, plan for:

- structured application logs
- health/readiness endpoints
- metrics where practical
- error tracking
- deployment visibility
- audit log access for governance-critical actions

Operational clarity matters because this is an institutional platform, not a disposable prototype.

---

## 14. Testing Strategy at the Architecture Level

Testing must reflect the layered structure of the system.

### Unit Tests
For:
- domain invariants
- state transitions
- rule evaluation
- helper logic

### Integration Tests
For:
- API routes + persistence
- permission enforcement
- lifecycle transition behavior
- auth-aware request handling

### Contract Tests
For:
- OpenAPI coherence
- typed client/API agreement

### End-to-End Tests
For:
- critical member workflows
- proposal workflows
- admin workflows
- public browsing flows
- authentication-sensitive navigation

See `docs/testing/testing-strategy.md` for the more detailed test model.

---

## 15. Architecture Risks to Watch

The architecture is especially vulnerable to the following mistakes:

### Generic CRUD Drift
If governance workflows are modeled as plain CRUD records without lifecycle meaning, procedural legitimacy degrades.

### Permission Oversimplification
If role checks substitute for standing, office authority, or workflow-stage-aware logic, access control will become inaccurate.

### CMS Boundary Drift
If the CMS starts owning governance state, source-of-truth boundaries blur and operational correctness suffers.

### Premature Distributed Complexity
If too many services are introduced too early, the system becomes harder to develop, test, and reason about.

### Weak Rule-Version Tracking
If the system cannot trace which rule context governed an outcome, governance auditability weakens.

---

## 16. Current Architectural Assumptions

This architecture currently assumes:

- modular monolith first
- TypeScript-led application surfaces
- PostgreSQL as primary system of record
- Hono as governance API framework
- TanStack Start + SolidJS for the main frontend
- Payload for CMS
- Keycloak for auth
- OpenAPI as API contract discipline
- strong domain modeling before broad UI expansion

These assumptions should remain stable unless a better decision is explicitly introduced and propagated coherently.

---

## 17. What This Document Does Not Claim

This document does **not** claim that:

- every service is already implemented
- every dependency is installed
- every deployment target is operational
- auth is fully integrated
- the system has already passed its full test suite
- the platform is production-verified

It defines the architecture the repository should converge toward and the constraints implementation should respect.
````