# service_boundaries_v1.md

# Ardtire Society Civic Digital Governance Platform
## Service Boundaries v1

## Document Status

- Version: v1
- Purpose: define the recommended service boundaries and integration boundaries for the platform
- Scope: runtime services, bounded contexts, external system roles, ownership lines, extraction seams, and inter-service relationships
- Audience: architects, backend engineers, platform engineers, and technical planners

---

# 1. Purpose of This Document

This document defines the recommended service boundaries for the Ardtire Society Civic Digital Governance Platform.

Its purpose is to answer:

- what should be one service versus a separate system;
- what the core Governance API should own;
- what external systems should remain external;
- where adapters are required;
- which internal bounded contexts exist even if not yet separate deployables;
- and which boundaries should remain stable as the platform grows.

This document is especially important because the platform spans:
- identity,
- governance workflow,
- editorial/public content,
- notifications,
- audit,
- and future civic integrations.

Without clear boundaries, the system will drift into responsibility confusion.

---

# 2. Boundary Design Principles

## 2.1 Business ownership matters more than technical convenience

A boundary should exist because one part of the system clearly owns a concern.

## 2.2 External identity should remain separate from internal civic authority

Authentication is externalized to Keycloak, but civic participation status and permissions remain internal to the platform.

## 2.3 Editorial content should remain separate from civic workflow truth

Payload may own editorial/public content management, but not the canonical governance workflow.

## 2.4 Start with deployable simplicity, keep conceptual separation

Internal bounded contexts can exist inside one deployable service before later extraction.

## 2.5 Extract only where there is a real operational or ownership advantage

Do not split for the sake of architectural style alone.

---

# 3. Recommended Runtime Service Map

For v1, the recommended runtime service map is:

1. Frontend Web App
2. Governance API
3. Background Worker
4. Keycloak
5. Payload CMS
6. PostgreSQL
7. Notification delivery providers
8. Optional future integrations

This is the primary boundary recommendation.

---

# 4. Service Boundary Overview

# 4.1 Frontend Web App

## Role
User-facing interface for:
- public visitors,
- registered users,
- members,
- operators.

## Does not own
- business truth,
- core workflow enforcement,
- final permissions,
- vote validity,
- canonical current draft state.

## Depends on
- Governance API
- Keycloak/session integration patterns
- possibly CMS-fed public content

---

# 4.2 Governance API

## Role
Primary application service for the civic platform.

## Owns
- local user record
- access status
- membership state
- proposal lifecycle
- revision history
- discussion state
- vote windows and ballots
- outcomes
- authoritative draft states
- moderation records
- admin operations
- audit event generation
- notification generation orchestration

## Does not own directly
- external authentication credentials
- full CMS rendering lifecycle
- email/SMS provider internals

## This is the system’s core institutional boundary.

---

# 4.3 Background Worker

## Role
Asynchronous execution service.

## Owns
- outbox consumption
- notification creation/delivery orchestration
- scheduled vote open/close logic
- projection/rebuild jobs
- future search indexing jobs
- maintenance/reconciliation tasks

## Does not own
- canonical workflow decisions independently of Governance API rules

It executes deferred work on behalf of the core platform.

---

# 4.4 Keycloak

## Role
External identity and authentication provider.

## Owns
- login/authentication
- identity sessions/tokens
- user authentication credentials
- SSO and auth policy concerns

## Does not own
- membership approval
- civic participation rights
- proposal permissions
- moderation permissions
- authoritative governance roles in the platform’s business sense

## Critical boundary rule
Keycloak identity must be translated into local application context, not treated as the full civic truth.

---

# 4.5 Payload CMS

## Role
Editorial/public content management system.

## Owns
- public informational pages
- editorial publication content where chosen
- content authoring workflow for public pages
- potentially some official publication presentation layers

## Does not own
- proposal lifecycle
- voting outcomes
- current member status
- canonical proposal discussions
- authoritative drafting state as institutional truth

## Important note
Some publication surfaces may read from Governance API data, but the governance core should not be subordinated to the CMS.

---

# 4.6 PostgreSQL

## Role
Canonical datastore for civic platform truth.

## Owns
- source-of-truth persistence for Governance API domains
- history tables
- audit records
- outbox records
- notifications
- local membership/governance/publication state

## Does not own alone
Business logic. It stores truth, but application rules must be enforced by the backend.

---

# 4.7 Notification Providers

## Role
External delivery channels such as email and possibly later push/SMS.

## Owns
- transport delivery only

## Does not own
- notification decision logic
- workflow awareness
- institutional state meaning

---

# 5. Internal Bounded Contexts Inside Governance API

Even if the Governance API is one deployable service, it should contain strict internal bounded contexts.

Recommended contexts:

1. Access Context
2. Membership Context
3. Governance Context
4. Voting Context
5. Drafting Context
6. Publication Context
7. Moderation Context
8. Notification Context
9. Audit Context
10. Administration Context

These are conceptual service boundaries even before physical extraction.

---

# 6. Access Context Boundary

## Owns
- local user record
- access status
- role assignments
- mapping external identity to local user
- request authorization context

## Depends on
- Keycloak adapter
- audit
- admin for role assignment commands

## Should not own
- membership application workflow
- proposal rules
- voting rules

---

# 7. Membership Context Boundary

## Owns
- membership applications
- membership decisions
- membership records
- membership standing history
- reviewer workflows

## Depends on
- access context for user identity
- audit context
- notification context

## Publishes events such as
- application submitted
- more info requested
- application approved
- application rejected
- membership status changed

## Should not own
- proposal lifecycle
- voting lifecycle

---

# 8. Governance Context Boundary

## Owns
- proposals
- proposal revisions
- proposal state transitions
- discussions
- proposal relationships
- governance queues
- proposal history

## Depends on
- membership/access for participation eligibility
- moderation for discussion restrictions
- audit
- notification
- voting context downstream

## Publishes events such as
- proposal submitted
- proposal opened for discussion
- proposal returned for revision
- proposal marked ready for vote
- proposal superseded

## Should not own
- ballot capture
- tally logic
- authoritative draft publication

---

# 9. Voting Context Boundary

## Owns
- vote windows
- eligibility snapshots
- ballots
- tally computation
- proposal outcomes
- certifications/voiding

## Depends on
- governance context for proposal state
- membership/access for voter eligibility
- audit
- notification
- drafting context downstream

## Publishes events such as
- vote window opened
- ballot cast
- vote window closed
- tally computed
- outcome adopted/rejected/voided

## Should not own
- proposal draft text editing
- current authoritative draft storage itself

---

# 10. Drafting Context Boundary

## Owns
- authoritative draft states
- current authoritative pointer
- supersession of prior authoritative draft states
- links between adopted outcomes and new authoritative states

## Depends on
- voting/outcome context
- publication context optionally for public surfacing
- audit
- notification

## Publishes events such as
- authoritative draft state created
- authoritative draft published as current
- prior authoritative state superseded

## Should not own
- voting decisions
- proposal discussion
- editorial public pages

---

# 11. Publication Context Boundary

## Owns
- publication items
- publication revisions
- public official content publication states
- public explanatory pages if kept in Governance API rather than exclusively in Payload

## Depends on
- drafting context for current authoritative content references
- Payload adapter if hybridized
- audit
- notification

## Should not own
- canonical governance workflow truth
- membership standing
- ballot validity

---

# 12. Moderation Context Boundary

## Owns
- moderation reports
- moderation actions
- content visibility changes
- discussion lock states
- participation restriction records where applicable

## Depends on
- governance context for target discussion objects
- access/admin for user restriction enforcement
- audit
- notification where policy allows

## Should not own
- proposal lifecycle
- membership approval
- publication workflow

---

# 13. Notification Context Boundary

## Owns
- notification creation rules
- notification persistence
- preference-aware fanout
- delivery orchestration requests to worker/providers

## Depends on
- business events from all other contexts
- user preferences
- external delivery adapters

## Should not own
- business-state transitions that merely cause notifications

---

# 14. Audit Context Boundary

## Owns
- durable audit event storage
- audit query surfaces
- recording significant actor/object/state changes
- correlation/cause metadata

## Depends on
- all action-producing contexts

## Should not own
- business workflow decisions themselves

Audit records the truth of actions; it does not decide the actions.

---

# 15. Administration Context Boundary

## Owns
- admin overrides
- role assignment commands
- sensitive object intervention
- system-level settings where applicable
- cross-context operator tools

## Depends on
- every major context because it operates across them
- audit very heavily

## Important warning
This context should be explicit and tightly controlled, not a hidden bypass around the rest of the system.

---

# 16. Boundary Between Governance API and Keycloak

This is one of the most important boundaries in the entire system.

## Keycloak owns
- authentication
- login flows
- credential management
- identity assertions

## Governance API owns
- local user record
- membership standing
- access status
- reviewer/moderator/editor/admin roles
- governance permissions
- business authorization

## Boundary rule
The Governance API should consume identity assertions from Keycloak and resolve them into a local authorization/membership context.

It should not outsource civic participation rules to Keycloak.

---

# 17. Boundary Between Governance API and Payload CMS

This is the second most important external boundary.

## Payload owns
- editorial content authoring
- public content structures
- some publication workflows if chosen

## Governance API owns
- governance workflow truth
- proposal/outcome/draft truth
- institutional workflow state
- member/operator actions

## Boundary rule
Payload may present or manage editorial/public content, but it should not become the source of truth for proposal workflow, voting, or membership.

## Recommended integration patterns
- Governance API provides structured data or sync feeds for authoritative/public governance content
- Payload may render or editorially compose around those records
- adapters keep the integration explicit

---

# 18. Boundary Between API and Worker

## Governance API owns
- business command execution
- transactional updates
- outbox writes

## Worker owns
- asynchronous follow-up work
- scheduled and deferred execution
- event fanout
- reminder/delivery jobs

## Boundary rule
No worker should invent canonical business truth independently of the core transactional state.

Workers act on durable recorded facts.

---

# 19. Recommended Extraction Seams for Later

If later extraction becomes necessary, the safest likely candidates are:

## 19.1 Notifications service
Because it is event-driven and transport-oriented.

## 19.2 Search/indexing service
Because it is read-oriented and derivative.

## 19.3 Publication service
If editorial/publication complexity grows enough.

## 19.4 Audit/activity projection service
If audit and activity views become very heavy or cross-system.

## 19.5 Identity/account integration service
Only if identity complexity grows beyond what is comfortable inside the core API.

---

# 20. Boundaries That Should Probably Stay Centralized Longer

The following should generally remain inside the core Governance API for quite a while:

- membership lifecycle
- proposal lifecycle
- voting and outcomes
- authoritative draft state
- core authorization context
- operator/admin workflow coordination

These are too institutionally intertwined to split casually.

---

# 21. Cross-Boundary Communication Model

Recommended patterns:

## Synchronous communication
Use for:
- frontend to Governance API
- Governance API to local database
- request-time authorization and workflow operations

## Adapter-based external calls
Use for:
- Keycloak interactions
- Payload interactions
- notification-provider delivery

## Event-driven/asynchronous communication
Use for:
- notifications
- activity feed updates
- search indexing
- archive projection
- scheduled vote operations
- heavy derived processing

---

# 22. Ownership Matrix Summary

## Governance API owns
- civic truth
- workflow truth
- permissions truth
- institutional record truth

## Keycloak owns
- authentication truth

## Payload owns
- editorial/public content authoring truth

## Worker owns
- asynchronous execution

## PostgreSQL owns
- durable state storage for governance platform domains

This ownership matrix should remain stable.

---

# 23. Integration Anti-Corruption Layer Recommendation

For each external dependency, create an explicit adapter/interface layer.

Examples:
- `IdentityProviderAdapter`
- `CmsPublicationAdapter`
- `NotificationDeliveryAdapter`

Reasons:
- avoid vendor lock in code structure
- keep domain language clean
- support testing
- support later provider changes

---

# 24. Boundary Risks to Avoid

## 24.1 Letting Keycloak roles become civic roles
This would blur auth with institutional authority.

## 24.2 Letting Payload hold proposal workflow truth
This would turn the core civic process into a CMS concern.

## 24.3 Extracting voting or membership too early
This would make cross-domain workflow coordination much harder.

## 24.4 Building a worker that bypasses application rules
All stateful actions must remain rule-governed.

## 24.5 Creating a fake modular monolith
Internal module boundaries must be real, not just folder names.

---

# 25. Boundary Tests

A good service boundary for this platform should pass the following tests:

## Ownership test
Is it obvious which boundary owns the concept?

## Integrity test
Can the boundary preserve workflow truth without depending on fragile coordination?

## Permission test
Can authority be enforced coherently?

## Audit test
Can meaningful actions be reconstructed?

## Evolution test
Can this boundary later be extracted without rewriting the domain model?

---

# 26. MVP Boundary Recommendation

For the first serious release, the runtime boundary recommendation is:

- one frontend app
- one core Governance API
- one worker
- one PostgreSQL database
- Keycloak as external IdP
- Payload as external editorial/CMS platform

Within the Governance API, maintain the internal bounded contexts defined above.

That is the right balance between seriousness and practicality.

---

# 27. Summary

The recommended service-boundary model is a centralized civic core with clear internal bounded contexts and carefully isolated external integrations.

The most important boundary rules are:

- Keycloak authenticates, but does not define civic authority.
- Payload publishes/editorializes, but does not define governance truth.
- The Governance API owns institutional workflow truth.
- The worker performs deferred work, but does not invent truth.
- Internal contexts should be strict now so future extraction remains possible later.
