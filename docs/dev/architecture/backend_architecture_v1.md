## File: `docs/dev/architecture/backend_architecture_v1.md`

# backend_architecture_v1.md

# Ardtire Society Civic Digital Governance Platform
## Backend Architecture v1

## Document Status

- Version: v1
- Purpose: define the recommended backend architecture for the platform
- Scope: backend runtime architecture, backend layers, execution model, data flow, integration model, cross-cutting concerns, and deployment-oriented backend structure
- Audience: backend engineers, architects, full-stack engineers, DevOps, and technical planners

---

# 1. Purpose of This Document

This document defines the recommended backend architecture for the Ardtire Society Civic Digital Governance Platform.

Its purpose is to establish the backend system shape that can faithfully support:

- identity-aware participation,
- membership progression,
- governance workflow,
- proposal lifecycle management,
- voting,
- authoritative draft management,
- publication,
- moderation,
- auditability,
- notifications,
- and long-term institutional memory.

This is not a low-level implementation file and not a final infrastructure deployment diagram. It is the architectural source of truth for how the backend should be organized and how responsibility should be distributed within it.

---

# 2. Executive Recommendation

The recommended backend architecture for v1 is:

## A domain-modular backend centered on a Governance API service, implemented as a strongly modular monolith first, with explicit internal bounded contexts and event-driven seams for later service extraction if needed.

In plain terms:

- start with one primary backend application for the core civic platform;
- organize it internally into strict domain modules;
- expose a single coherent API surface to the frontend;
- integrate with external systems such as Keycloak and Payload through adapters;
- use PostgreSQL as the canonical source of truth for core governance data;
- use explicit domain events and an outbox pattern so that the system can scale into more distributed boundaries later without rewriting the entire core.

This recommendation is based on the platform’s needs:

- the workflows are tightly interdependent,
- strong transactional integrity matters,
- auditability matters,
- institutional state must remain coherent,
- and premature microservice fragmentation would add a great deal of operational and conceptual complexity.

---

# 3. Backend Architecture Goals

The backend must:

1. preserve explicit civic workflow states;
2. preserve durable institutional history;
3. keep identity, membership, governance, voting, publication, and audit concepts distinct;
4. enforce permissions consistently server-side;
5. support high-trust administrative and operator workflows;
6. expose a stable API to the frontend;
7. make significant actions auditable;
8. support notifications, activity feeds, and derived views through event-driven mechanisms;
9. remain evolvable as the platform grows in constitutional seriousness.

---

# 4. Architecture Principles

## 4.1 Backend truth must be authoritative

The backend is the source of truth for:
- workflow state,
- permissions,
- membership standing,
- vote validity,
- current authoritative draft state,
- and institutional record.

The frontend may present and optimize, but it must not invent institutional truth.

## 4.2 Domain boundaries should be explicit internally

Even in a modular monolith, the codebase should respect clear boundaries among:
- access,
- membership,
- governance,
- voting,
- drafting,
- publication,
- moderation,
- audit,
- notifications.

## 4.3 Business actions should be modeled explicitly

Important civic actions should not be treated as vague updates.

Examples:
- approve application
- return proposal for revision
- open vote
- certify outcome
- publish authoritative draft

These should be explicit backend commands/use cases.

## 4.4 Durable history is a core backend responsibility

The backend must preserve:
- state transitions,
- revision history,
- decision records,
- audit records,
- and event history where appropriate.

## 4.5 Integration boundaries should be adapter-based

External systems such as:
- Keycloak,
- Payload CMS,
- email providers,
- Decidim if later integrated operationally,

should be accessed through clearly bounded adapters, not allowed to leak deep into core domain logic.

## 4.6 Extraction-ready design without premature distribution

The backend should be structured so that later extraction into separate services is possible, but not required for v1.

---

# 5. Recommended High-Level Backend Topology

The recommended high-level topology is:

1. Frontend Web App
2. Core Governance API
3. PostgreSQL database
4. Keycloak for authentication/identity provider
5. Payload CMS for editorial/public content management
6. Background job / worker process
7. Notification delivery infrastructure
8. Optional search / indexing later
9. Observability stack

Conceptually:

```text
Frontend Web App
    |
    v
Governance API
    |
    +--> PostgreSQL
    +--> Keycloak adapter
    +--> Payload adapter
    +--> Background Jobs / Workers
    +--> Notification Delivery
    +--> Audit / Outbox / Event Processing
````

---

# 6. Primary Backend Runtime Components

# 6.1 Core Governance API

## Purpose

This is the main backend application serving the platform’s core logic.

It should own:

* membership workflows,
* governance workflows,
* voting and outcomes,
* authoritative draft state,
* moderation,
* admin operations,
* audit/event emission,
* notifications orchestration,
* and role-aware query surfaces for the frontend.

## Recommended implementation direction

* Hono-based TypeScript service
* structured by domain modules
* Prisma as canonical schema/application modeling layer
* PostgreSQL as main persistent store

---

# 6.2 Identity Provider Integration Layer

## Purpose

Provide authentication and identity assertions through Keycloak while preserving local application-specific participation and role state.

## Important note

The platform should distinguish between:

* identity/authentication from Keycloak,
* local user record,
* local access status,
* local membership standing,
* local governance/operator permissions.

That means Keycloak should not become the entire business-permission model.

---

# 6.3 CMS Integration Layer

## Purpose

Allow public/editorial content and official publication workflows to integrate with Payload without collapsing the governance core into the CMS.

## Important note

The CMS should manage editorial/public content concerns, but core civic workflow truth should remain in the governance backend.

A publication item may be surfaced via CMS-related interfaces, but:

* proposal workflow,
* vote outcomes,
* membership,
* and authoritative draft state

should not depend on the CMS as the primary source of institutional state.

---

# 6.4 Background Worker

## Purpose

Process asynchronous or deferred tasks such as:

* notification delivery,
* event fanout,
* search indexing later,
* cache invalidation,
* derived read-model updates,
* scheduled vote opening/closing,
* reminder generation,
* reconciliation tasks.

## Recommendation

Run workers separately from the request-serving API process, even if they share the same codebase and database.

---

# 6.5 Notification Delivery Layer

## Purpose

Translate backend events into user-facing notifications.

Examples:

* application approved
* more info requested
* proposal opened for discussion
* voting window opened
* outcome certified
* authoritative draft updated

This layer should be event-driven and not tightly embedded into every primary use case implementation.

---

# 6.6 Audit and Event Infrastructure

## Purpose

Ensure important actions create:

* durable audit records,
* domain events,
* outbox entries,
* activity feed material where appropriate.

This is one of the most important backend cross-cutting concerns.

---

# 7. Recommended Architectural Style

# 7.1 Preferred style for v1

## Modular monolith with bounded contexts

This means:

* one deployable core backend service for the main governance logic,
* strict internal module boundaries,
* explicit application services/use cases,
* explicit domain entities and repositories,
* outbox/domain event patterns internally.

## Why this is the right first shape

Because the platform has:

* strong cross-domain workflow coupling,
* many transaction-sensitive flows,
* no need yet for independent horizontal scaling of many domains,
* high complexity cost if split too early,
* and strong need for a unified institutional source of truth.

---

# 7.2 What to avoid initially

Avoid beginning with:

* many independent microservices,
* separate databases per tiny concern,
* duplicated role/permission logic across services,
* event-only consistency for core synchronous workflows,
* overly generic CRUD backends with workflow handled ad hoc in controllers.

---

# 8. Recommended Backend Layering

Within the Governance API, the backend should be layered roughly as follows:

1. Transport layer
2. Auth/context resolution layer
3. Application layer
4. Domain layer
5. Persistence layer
6. Integration/adapters layer
7. Event/outbox layer

---

# 9. Transport Layer

## Purpose

Expose:

* HTTP APIs,
* route handlers,
* request validation,
* response shaping.

## Responsibilities

* parse requests
* validate input contracts
* attach authenticated user context
* invoke application use cases
* translate domain/application results into HTTP responses

## Should not do

* heavy business logic
* workflow rules
* direct multi-table orchestration beyond trivial cases
* permission rules scattered inline

---

# 10. Auth / Request Context Layer

## Purpose

Resolve:

* current authenticated user
* local user record
* access status
* membership standing
* role assignments
* request-scoped permissions context

## Responsibilities

* integrate with Keycloak/session identity
* map external identity to local user
* load current permission-bearing state
* provide a normalized authorization context to the application layer

## Important rule

The backend should never assume that external identity equals internal platform authority.

---

# 11. Application Layer

## Purpose

Coordinate use cases and commands.

This is where explicit business actions should live.

## Example use cases

* RegisterUser
* StartMembershipApplication
* SubmitMembershipApplication
* ApproveMembershipApplication
* CreateProposalDraft
* SubmitProposal
* ReturnProposalForRevision
* OpenProposalDiscussion
* MarkProposalReadyForVote
* OpenVoteWindow
* CastBallot
* CloseVoteWindow
* CertifyOutcome
* PublishCurrentAuthoritativeDraft
* HideComment
* RestrictUserParticipation

## Responsibilities

* orchestrate domain operations
* enforce application-level invariants
* manage transactions
* trigger audit/event emission
* return structured results

## Should not do

* raw HTTP concerns
* direct UI formatting logic
* undisciplined SQL orchestration spread everywhere

---

# 12. Domain Layer

## Purpose

Express the platform’s institutional concepts and rules.

## Contains

* domain entities
* value objects
* state machines
* domain services
* domain rules
* domain events

## Example concepts

* MembershipApplication
* MembershipRecord
* Proposal
* ProposalRevision
* VoteWindow
* Ballot
* ProposalOutcome
* AuthoritativeDraftState
* ModerationReport

## Responsibilities

* model civic concepts
* protect invariants
* represent state transitions
* emit meaningful domain events

## Important rule

The domain layer should speak in business language, not transport or ORM language.

---

# 13. Persistence Layer

## Purpose

Persist and retrieve canonical state from PostgreSQL.

## Contains

* Prisma schema/models
* repositories or persistence services
* transaction helpers
* query objects for lists/detail views
* outbox persistence

## Responsibilities

* durable storage
* relationship integrity
* history preservation
* efficient query support

## Important rule

Persistence should support the domain model, not define it accidentally.

---

# 14. Integration / Adapter Layer

## Purpose

Isolate external systems and non-core dependencies.

## External integrations include

* Keycloak
* Payload CMS
* email provider
* job queue infrastructure
* search provider later
* Decidim later if any formal bridge exists

## Responsibilities

* translate between external APIs and internal models
* protect the core domain from vendor leakage
* enable testing with mocks/fakes
* support future replacement of providers

---

# 15. Event / Outbox Layer

## Purpose

Provide durable domain-event recording and downstream processing.

## Responsibilities

* persist domain events into outbox inside same transaction as core state change
* publish/process events asynchronously
* feed notifications/activity/audit/indexing

## Why this matters

Without transactional outbox discipline, the platform risks:

* missing notifications,
* inconsistent activity feeds,
* lost derived events,
* or discrepancies between business state and downstream reactions.

---

# 16. Backend Domain Module Layout

Within the core backend, recommended first-class modules are:

1. identity-access
2. membership
3. governance
4. voting
5. drafting
6. publication
7. moderation
8. notifications
9. audit
10. admin
11. search later
12. readmodels later

Each module should own:

* use cases
* domain types
* persistence concerns
* validation rules
* events
* permission-aware operations relevant to that domain

---

# 17. Request Flow Pattern

A typical request flow should look like:

1. HTTP request enters route handler
2. auth context resolved
3. request validated
4. relevant application use case invoked
5. use case checks permissions/state
6. domain objects loaded or created
7. domain invariants evaluated
8. transaction executes
9. state changes persisted
10. audit/event/outbox records persisted
11. structured response returned
12. background event consumers process derived work later

This pattern should be consistent across all serious workflow actions.

---

# 18. Query vs Command Backend Pattern

The backend should clearly distinguish:

## Commands

Actions that change institutional state.

Examples:

* approve application
* submit proposal
* cast ballot
* publish draft

## Queries

Read operations optimized for displaying state.

Examples:

* dashboard summaries
* queue lists
* proposal detail
* application detail
* vote detail
* archive timelines

This distinction is especially important because command endpoints must preserve strong invariants, while query endpoints often need richer aggregation.

---

# 19. Transaction Strategy

## 19.1 Strong transactional boundaries required

Use database transactions for:

* membership decisions
* proposal submission and state changes
* vote-window lifecycle changes
* ballot recording
* outcome creation
* authoritative draft publication
* moderation actions affecting restricted access
* admin overrides

## 19.2 Transaction should include

Where appropriate:

* canonical state updates
* transition/history row creation
* audit event creation
* outbox event persistence

## 19.3 Avoid split-brain updates

Do not:

* commit core state,
* then separately “try” to write audit/event records outside the same consistency boundary.

---

# 20. Backend Authorization Model

The backend must evaluate permissions using a combination of:

* authenticated identity
* local access status
* local membership standing
* local role assignments
* object state
* timing/eligibility conditions
* policy/rule references where needed

## Important implication

A valid session is not enough to authorize:

* proposal submission
* application review
* vote opening
* publication
* moderation
* admin overrides

---

# 21. Rule Evaluation Strategy

The backend should centralize important business-rule checks.

Examples:

* may user apply for membership now?
* may this proposal move to ReadyForVote?
* may this member vote on this window?
* may this draft state become current?
* may this moderator restrict this user?

These rules should not be duplicated inconsistently across handlers.

---

# 22. Scheduled and Asynchronous Backend Jobs

The backend will need scheduled/background execution for tasks such as:

* opening scheduled vote windows
* closing vote windows at deadline
* sending reminder notifications
* digest generation later
* outbox dispatch
* projection rebuilding later
* stale workflow detection later
* maintenance/reconciliation jobs

A worker process should own these responsibilities, not ad hoc cron logic scattered in request handlers.

---

# 23. Read-Model / Projection Strategy

For v1, it is acceptable to serve many screens from normalized relational queries.

However, the architecture should anticipate future derived read models for:

* user dashboard summaries
* membership review queue summaries
* governance queue summaries
* active vote list
* proposal timelines
* archive timeline views
* admin dashboard summaries

These can be built from events and/or direct projection jobs later.

---

# 24. Search Strategy

Search does not need to become a separate service immediately.

Recommended path:

## v1

* PostgreSQL-backed search for proposals/publications/archive as practical
* domain-aware query endpoints

## later

* optional dedicated search indexing pipeline driven by outbox/domain events

The key is that search should remain a read concern, not a source of institutional truth.

---

# 25. Audit Strategy

The backend should treat audit as a first-class institutional responsibility.

Important actions must create audit records including:

* actor
* target object
* previous state
* new state
* reason if applicable
* timestamp
* related IDs

Audit writes should occur within the transaction boundary of the action.

---

# 26. Notification Strategy

Notifications should be event-driven.

Recommended pattern:

1. business action succeeds
2. domain event persisted to outbox
3. worker consumes outbox
4. notification records created
5. delivery channel executes as needed

This prevents notification code from bloating every use case.

---

# 27. Error Handling Strategy

The backend should distinguish among:

* validation errors
* authentication failures
* authorization failures
* not found
* invalid state transitions
* domain conflicts
* timing/eligibility failures
* infrastructure failures

Error responses should be:

* structured
* machine-readable
* meaningful to the frontend
* safe to expose

---

# 28. Backend Observability Requirements

The backend should support:

* structured logging
* per-request correlation IDs
* causation/correlation IDs for workflow chains
* metrics for key workflow actions
* error tracking
* background job monitoring
* outbox processing monitoring
* audit visibility

This is especially important because institutional workflows must be reconstructable when something goes wrong.

---

# 29. Security Architecture Requirements

The backend should enforce at minimum:

* strong authentication integration
* server-side authorization
* CSRF/session safety where relevant
* input validation
* rate limiting on public/auth endpoints
* secure secret handling
* audit trail for sensitive actions
* defense against privilege escalation
* separation of external identity from internal authority
* careful handling of vote and membership privacy

---

# 30. Data Privacy and Sensitivity Zones

The backend should recognize different data sensitivity levels:

## Public

* public pages
* public publications
* public archive items

## Authenticated private

* user profile/security
* membership application drafts
* personal notifications

## Member-internal

* member proposal discussions
* votes list visibility as policy allows
* governance workspace

## Operator-sensitive

* application review details
* moderation reports
* restrictions
* admin actions

## High-sensitivity institutional

* audit trails
* admin overrides
* security logs
* certain vote-related internal details depending policy

The backend should enforce these distinctions consistently.

---

# 31. Deployment-Oriented Backend Shape

For v1, a strong backend deployment shape is:

* one core Governance API deployment
* one worker deployment
* one PostgreSQL instance/cluster
* Keycloak deployment
* Payload deployment
* optional reverse proxy / ingress
* observability components

This is operationally realistic without premature fragmentation.

---

# 32. Evolution Path

The architecture should allow later extraction if needed.

Likely extraction candidates in the future, if scale/complexity demands it, are:

* notifications delivery service
* search/indexing service
* publication service
* audit/activity projection service
* identity/account service wrapper around IdP integration
* analytics/reporting service

But these should not be split prematurely.

---

# 33. Anti-Patterns to Avoid

## 33.1 Thin routes directly manipulating ORM everywhere

This leads to business logic sprawl.

## 33.2 Role checks duplicated inconsistently across handlers

This causes authorization drift.

## 33.3 CMS becoming the governance source of truth

This weakens civic integrity.

## 33.4 Keycloak becoming the full membership/authority system

Authentication and internal authority are not the same.

## 33.5 Missing outbox/event discipline

This weakens downstream consistency.

## 33.6 Over-splitting into many services too early

This adds operational drag without solving current problems.

---

# 34. MVP-Critical Backend Capabilities

The backend must credibly support the following before the platform is institutionally real:

1. registration + local user provisioning
2. membership application lifecycle
3. membership approval -> member activation
4. proposal draft + submission lifecycle
5. proposal discussion + revision
6. vote opening + ballot casting + vote closing
7. outcome creation
8. current authoritative draft update
9. reviewer/operator/admin actions
10. audit + notification foundations

---

# 35. Summary

The recommended backend architecture is a domain-modular Governance API built first as a strong modular monolith, integrated with Keycloak and Payload through adapters, backed by PostgreSQL, and reinforced by audit, outbox, background workers, and explicit workflow use cases.

The central architectural rule is:

**the backend must preserve institutional truth, explicit workflow, durable history, and clean domain boundaries from the very beginning.**

