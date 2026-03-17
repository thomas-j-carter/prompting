## FILE: `docs/dev/architecture/module_responsibilities_v1.md`

# module_responsibilities_v1.md

# Ardtire Society Civic Digital Governance Platform
## Module Responsibilities v1

## Document Status

- Version: v1
- Purpose: define the responsibility ownership of each major backend module
- Scope: module-by-module ownership, allowed responsibilities, disallowed responsibilities, inputs, outputs, and collaboration rules
- Audience: backend engineers, architects, codebase maintainers, QA, and technical planners

---

# 1. Purpose of This Document

This document defines the responsibilities of the major backend modules in the Ardtire Society Civic Digital Governance Platform.

Its purpose is to prevent architecture drift by answering, for each major module:

- what it owns;
- what it is allowed to do;
- what it must not do;
- what data it is authoritative over;
- what events it emits;
- and how it collaborates with other modules.

This document should be treated as a code-organization and architecture-governance guide.

---

# 2. Why Module Responsibility Discipline Matters

This platform is unusually vulnerable to responsibility drift because it combines:

- identity,
- membership,
- governance workflows,
- voting,
- drafting,
- publication,
- moderation,
- notifications,
- and audit.

Without clear module ownership, common failure modes will emerge:

- permission logic duplicated everywhere,
- workflow logic leaking into controllers,
- CMS concerns polluting civic logic,
- voting logic embedded in proposal handlers,
- audit becoming inconsistent,
- and admin “special cases” bypassing the institutional model.

This document exists to prevent that.

---

# 3. Responsibility Rules for All Modules

Every module should follow these rules.

## 3.1 Own a real domain concern

A module should exist because it has a meaningful responsibility, not just to hold random files.

## 3.2 Provide explicit use cases

A module should expose business actions as clearly named operations.

## 3.3 Own its data truth

Where possible, a module should be the sole owner of its authoritative state and invariants.

## 3.4 Emit meaningful events

When module-owned state changes significantly, it should emit meaningful events.

## 3.5 Avoid reaching into other modules’ internals

Cross-module collaboration should happen through explicit interfaces/use cases/events, not arbitrary internal imports everywhere.

## 3.6 Preserve institutional language

Module code should speak in the language of the platform, not generic technical abstractions only.

---

# 4. Recommended Module Inventory

The recommended backend module inventory is:

1. access
2. membership
3. governance
4. voting
5. drafting
6. publication
7. moderation
8. notifications
9. audit
10. admin
11. shared-platform
12. integration

Each is described below.

---

# 5. Access Module

# 5.1 Purpose

Own the platform’s local identity, access-status, and role-resolution context.

# 5.2 Owns

- local user record
- access status
- role assignments
- mapping authenticated identity into local application context
- permission context assembly

# 5.3 Primary responsibilities

- create or reconcile local user record after auth
- expose current user/account summary
- manage local access-status changes
- assign/revoke elevated platform roles through authorized flows
- resolve request-scoped actor context for authorization decisions

# 5.4 Allowed operations

- create local user profile
- mark email verified locally if needed
- change access status
- assign or revoke role
- resolve current actor context

# 5.5 Must not own

- membership application lifecycle
- proposal workflow
- voting rules
- publication workflow
- moderation decisions
- audit storage itself

# 5.6 Inputs

- Keycloak identity assertions
- admin role-assignment commands
- membership approval outcomes

# 5.7 Outputs

- local authorization context
- role-change events
- access-status-changed events

# 5.8 Key invariants

- authentication is not membership
- role assignment is distinct from membership standing
- access status changes are recorded and auditable

---

# 6. Membership Module

# 6.1 Purpose

Own the entire lifecycle of membership application and standing.

# 6.2 Owns

- membership applications
- application states
- membership decisions
- membership records
- membership standing history

# 6.3 Primary responsibilities

- start membership application
- save/update application
- submit application
- request more information
- approve/reject application
- create or update membership record
- maintain standing history
- provide reviewer queue data

# 6.4 Allowed operations

- `StartMembershipApplication`
- `SubmitMembershipApplication`
- `WithdrawMembershipApplication`
- `RequestMoreInfo`
- `ApproveMembershipApplication`
- `RejectMembershipApplication`
- `ChangeMembershipStanding`

# 6.5 Must not own

- proposal creation
- voting eligibility rules beyond exposing standing
- current draft management
- content publication

# 6.6 Inputs

- actor context from access module
- reviewer/admin commands
- applicant form input

# 6.7 Outputs

- application state events
- membership approved/rejected events
- membership standing changed events
- queue/read models for reviewer views

# 6.8 Key invariants

- approval path must be explicit
- standing changes must be preserved historically
- application terminal states are durable
- one user should not have ambiguous active membership status

---

# 7. Governance Module

# 7.1 Purpose

Own the proposal lifecycle before and around the deliberative process.

# 7.2 Owns

- proposals
- proposal revisions
- proposal state transitions
- proposal relationships
- discussion threads
- comments
- governance queues
- proposal history

# 7.3 Primary responsibilities

- create proposal drafts
- submit proposals
- manage revisions
- manage discussion availability
- track lifecycle transitions
- expose proposal list/detail/history views
- manage proposal-related comments and thread state at governance level

# 7.4 Allowed operations

- `CreateProposalDraft`
- `UpdateProposalDraft`
- `SubmitProposal`
- `CreateProposalRevision`
- `AcceptCurrentRevision`
- `ReturnProposalForRevision`
- `OpenProposalDiscussion`
- `LockDiscussion`
- `MarkProposalReadyForVote`
- `WithdrawProposal`
- `SupersedeProposal`

# 7.5 Must not own

- ballot capture
- vote tallying
- proposal outcome certification
- authoritative draft publication
- reviewer/admin access-role changes

# 7.6 Inputs

- actor context from access/membership
- moderation constraints for content/threads
- voting/outcome references downstream

# 7.7 Outputs

- proposal state-change events
- revision events
- discussion events
- queue projections
- proposal detail/read models

# 7.8 Key invariants

- one current operative revision per proposal
- proposal state must always be explicit
- revision history must not be lost
- discussion state must be coherent with proposal lifecycle

---

# 8. Voting Module

# 8.1 Purpose

Own the formal decision phase of proposals.

# 8.2 Owns

- vote windows
- eligibility snapshots
- ballots
- tallies
- proposal outcomes
- certifications/voids

# 8.3 Primary responsibilities

- create/open/close vote windows
- evaluate whether a vote window may open
- capture ballots
- prevent invalid voting
- compute tallies
- create proposal outcomes
- certify or void outcomes
- provide vote detail and voting-admin views

# 8.4 Allowed operations

- `ScheduleVoteWindow`
- `OpenVoteWindow`
- `CloseVoteWindow`
- `CastBallot`
- `UpdateBallot`
- `ComputeTally`
- `CreateProposalOutcome`
- `CertifyOutcome`
- `VoidVoteWindow`

# 8.5 Must not own

- proposal drafting
- proposal text revision
- membership approval
- authoritative draft storage
- editorial publication

# 8.6 Inputs

- proposal readiness from governance module
- membership/access standing for eligibility
- operator actions
- time-based scheduler events

# 8.7 Outputs

- vote-window events
- ballot events
- tally events
- adopted/rejected/voided outcome events

# 8.8 Key invariants

- only eligible actors may vote
- voting only occurs during open vote windows
- effective ballot uniqueness must hold
- outcome must be traceable to rule basis

---

# 9. Drafting Module

# 9.1 Purpose

Own the current authoritative drafting state and its historic succession.

# 9.2 Owns

- authoritative draft states
- current authoritative pointer
- prior authoritative draft history
- links from outcomes to authoritative changes

# 9.3 Primary responsibilities

- create next draft snapshot
- publish a draft state as current
- supersede prior current state
- expose current and historic authoritative draft views
- preserve canonical drafting continuity

# 9.4 Allowed operations

- `CreateDraftStateFromOutcome`
- `PrepareDraftState`
- `PublishCurrentDraftState`
- `ArchiveDraftState`
- `ListHistoricalDraftStates`

# 9.5 Must not own

- proposal voting
- proposal discussion
- membership or moderation logic
- general CMS page authoring

# 9.6 Inputs

- adopted outcomes from voting module
- editor/admin commands
- publication requests for surfaced content

# 9.7 Outputs

- authoritative draft published events
- superseded draft events
- current draft read models

# 9.8 Key invariants

- only one authoritative draft state is current at a time
- authoritative updates must have a traceable basis
- historic authoritative states must be preserved

---

# 10. Publication Module

# 10.1 Purpose

Own official/public content publication workflows inside the civic platform backend.

# 10.2 Owns

- publication items
- publication revisions
- publication states
- possibly public page records if not delegated entirely to Payload

# 10.3 Primary responsibilities

- create/edit publication items
- store publication revision history
- publish/unpublish/archive official items
- expose official publication lists/details
- maintain distinction between draft/publication states

# 10.4 Allowed operations

- `CreatePublicationDraft`
- `UpdatePublicationDraft`
- `SubmitPublicationForReview`
- `PublishPublication`
- `UnpublishPublication`
- `ArchivePublication`

# 10.5 Must not own

- proposal workflow truth
- membership truth
- vote validity
- authoritative draft truth itself

# 10.6 Inputs

- editor/admin actor context
- references to authoritative draft states where relevant
- CMS adapter interactions if hybridized

# 10.7 Outputs

- publication events
- public list/detail read models
- CMS synchronization material if needed

# 10.8 Key invariants

- publication state must be explicit
- public official content must be distinguishable from draft editorial content
- publication does not redefine governance truth

---

# 11. Moderation Module

# 11.1 Purpose

Own moderation reports and moderation actions affecting discussion spaces and participation quality.

# 11.2 Owns

- moderation reports
- moderation actions
- user participation restrictions where moderation-scoped
- thread lock/hide/remove state transitions

# 11.3 Primary responsibilities

- accept reports
- review reports
- take moderation actions
- record reasons and affected objects
- expose moderation queues and histories
- enforce moderation-specific restrictions in collaboration with governance/access layers

# 11.4 Allowed operations

- `CreateModerationReport`
- `TakeModerationReview`
- `DismissModerationReport`
- `HideComment`
- `RemoveComment`
- `LockDiscussionThread`
- `RestrictUserParticipation`
- `LiftParticipationRestriction`

# 11.5 Must not own

- proposal lifecycle generally
- membership approval
- role assignment
- authoritative publication
- audit storage itself

# 11.6 Inputs

- reports from members
- moderator actions
- target object references from governance module
- actor context from access module

# 11.7 Outputs

- moderation events
- moderation queue data
- participation restriction state for authorization checks

# 11.8 Key invariants

- moderation actions must be explicit
- moderation reasons should be recorded
- content/discussion changes should remain historically understandable

---

# 12. Notifications Module

# 12.1 Purpose

Own in-platform notification creation and preference-aware notification routing.

# 12.2 Owns

- notification records
- notification read/unread state
- notification preferences
- mapping business events into notification intents

# 12.3 Primary responsibilities

- create notifications from business events
- manage notification preferences
- expose notification list and unread count
- mark notifications read
- hand off delivery requests to workers/providers

# 12.4 Allowed operations

- `CreateNotificationFromEvent`
- `MarkNotificationRead`
- `MarkAllNotificationsRead`
- `UpdateNotificationPreferences`

# 12.5 Must not own

- the business actions that triggered the notifications
- proposal or membership state changes directly
- external provider details deeply embedded into business modules

# 12.6 Inputs

- events from membership/governance/voting/drafting/moderation/admin
- user preferences
- worker callbacks/delivery state updates if tracked

# 12.7 Outputs

- notification items
- unread counts
- delivery jobs
- notification-related activity events as needed

# 12.8 Key invariants

- notifications derive from domain truth
- notification state must not be confused with workflow state
- user preferences must be respected where appropriate

---

# 13. Audit Module

# 13.1 Purpose

Own durable audit recording and audit query surfaces.

# 13.2 Owns

- audit events
- audit event queries
- correlation/causation metadata preservation
- transactionally aligned audit writes

# 13.3 Primary responsibilities

- persist audit entries for significant actions
- expose audit retrieval to authorized operators/admins
- support object-centered and actor-centered audit history

# 13.4 Allowed operations

- `RecordAuditEvent`
- `ListAuditEvents`
- `GetAuditHistoryForObject`
- `GetAuditHistoryForActor`

# 13.5 Must not own

- decision-making about whether a membership is approved
- proposal transitions themselves
- notification policy
- moderation policy

It records institutional actions; it does not decide them.

# 13.6 Inputs

- actions and events from all major modules
- request correlation metadata
- actor/object references

# 13.7 Outputs

- durable audit records
- operator/admin audit views
- support for incident and workflow reconstruction

# 13.8 Key invariants

- significant actions must be auditable
- audit events should not be casually mutable
- enough context must be preserved to reconstruct what happened

---

# 14. Admin Module

# 14.1 Purpose

Own explicit administrative actions that operate across modules.

# 14.2 Owns

- admin workflows
- role assignment commands
- exceptional-case intervention commands
- system-level sensitive settings where applicable
- admin-oriented query surfaces

# 14.3 Primary responsibilities

- perform controlled overrides
- assign/revoke roles
- deactivate/reactivate users
- expose admin dashboards and intervention surfaces
- coordinate cross-module corrective actions safely

# 14.4 Allowed operations

- `AssignRole`
- `RevokeRole`
- `DeactivateUser`
- `ReactivateUser`
- `OverrideProposalState`
- `OverrideVoteWindowState`
- `UpdateSensitiveSettings`

# 14.5 Must not own

- normal business workflows that belong in other modules
- casual bypasses around audit
- hidden or silent corrections

# 14.6 Inputs

- admin actor context
- references to target objects in other modules
- audit integration
- configuration infrastructure

# 14.7 Outputs

- admin action events
- role-change effects
- override outcomes
- admin dashboard/read models

# 14.8 Key invariants

- admin actions must be explicit and auditable
- admin authority must not erase module ownership
- overrides should be exceptional, not routine substitutes for missing workflow design

---

# 15. Shared-Platform Module

# 15.1 Purpose

Provide cross-cutting technical infrastructure that is not itself a business domain.

# 15.2 Owns

- database transaction utilities
- request context plumbing
- common result/error abstractions
- validation plumbing
- date/time helpers
- ID generation strategy
- pagination helpers
- common serialization tools

# 15.3 Must not own

- business workflow rules
- permissions logic beyond general framework support
- domain-specific state transitions

# 15.4 Important note

This module exists to reduce infrastructure duplication, not to become a dumping ground.

---

# 16. Integration Module

# 16.1 Purpose

Own adapters to external systems.

# 16.2 Owns

- Keycloak adapter
- Payload adapter
- email provider adapter
- queue/broker adapter if applicable
- future search provider adapter

# 16.3 Primary responsibilities

- translate external APIs into internal interfaces
- isolate vendor-specific logic
- support testing/mocking
- prevent vendor leakage into domain modules

# 16.4 Must not own

- core business decisions
- institutional workflow truth
- direct orchestration of membership/proposal/voting rules

---

# 17. Collaboration Rules Between Modules

Modules should collaborate in only a few disciplined ways:

## 17.1 Direct use-case/interface calls
Use when one module needs synchronous, authoritative collaboration.

Examples:
- voting module checks governance proposal readiness
- governance module checks membership standing eligibility
- admin module invokes role assignment in access module

## 17.2 Shared read/query contracts
Use for role-aware frontend views or operator dashboards.

## 17.3 Domain events
Use for derived, asynchronous, or cross-cutting follow-up work.

Examples:
- notification creation
- activity feed generation
- archive timeline projection
- search indexing later

## 17.4 Never through arbitrary repository reach-in
One module should not casually manipulate another module’s tables directly as an architectural norm.

---

# 18. Permission Ownership Guidance

Permission logic should not be spread evenly everywhere.

Recommended ownership split:

## Access module
- role and access-status resolution

## Membership module
- membership-standing truth

## Governance module
- proposal-state-based action availability

## Voting module
- vote-specific eligibility and time-window permissions

## Moderation module
- moderation authority and restrictions

## Admin module
- admin-only sensitive actions

Each module may participate in authorization, but each should do so only within its own legitimate responsibility.

---

# 19. Query Ownership Guidance

Different modules should own their own read surfaces.

Examples:

## Membership module owns
- application detail
- review queue
- member standing history

## Governance module owns
- proposal list/detail
- revision history
- discussion views
- governance queues

## Voting module owns
- vote window detail
- ballot status
- tally/result detail

## Drafting module owns
- current draft
- historic draft states

## Audit module owns
- audit history views

Avoid building one giant “misc query service” with no responsibility boundaries.

---

# 20. Event Ownership Guidance

Each module should emit events only for changes it truly owns.

Examples:

- membership emits application/member events
- governance emits proposal/revision/discussion events
- voting emits vote/tally/outcome events
- drafting emits authoritative-state events
- moderation emits report/action/restriction events
- admin emits override/role/system events

This keeps event semantics trustworthy.

---

# 21. Data Ownership Guidance

A module should generally own writes to its authoritative tables.

Other modules may:
- reference IDs,
- query through approved interfaces,
- react to events,

but should not become alternate writers to another module’s source-of-truth tables without an explicit architectural reason.

This is especially important for:
- membership records
- proposal states
- vote windows
- outcomes
- authoritative draft states
- audit events

---

# 22. Test Ownership Guidance

Each module should own:

- unit tests for domain logic
- integration tests for persistence/use cases
- permission tests for module-owned actions
- event emission tests
- read-model/query tests for module-owned screens

Cross-module workflow tests should also exist, but module-local tests remain essential.

---

# 23. Common Drift Risks

## 23.1 Access module swallowing membership logic
Bad because membership is not just a role flag.

## 23.2 Governance module swallowing voting logic
Bad because voting is a distinct decision subsystem.

## 23.3 Publication module swallowing drafting truth
Bad because official publication and authoritative drafting are related but distinct.

## 23.4 Admin module becoming a universal bypass
Bad because it destroys the discipline of the domain model.

## 23.5 Shared-platform module turning into junk drawer
Bad because business logic ends up nowhere and everywhere.

---

# 24. Code Organization Recommendation

A practical internal module layout could conceptually follow:

```text
src/
├── modules/
│   ├── access/
│   ├── membership/
│   ├── governance/
│   ├── voting/
│   ├── drafting/
│   ├── publication/
│   ├── moderation/
│   ├── notifications/
│   ├── audit/
│   ├── admin/
│   └── integration/
│
├── platform/
│   ├── db/
│   ├── http/
│   ├── auth/
│   ├── jobs/
│   ├── events/
│   ├── validation/
│   └── utils/
````

Within each module, keep a predictable internal structure such as:

* domain
* application
* infra/persistence
* api/query/transport adapters
* tests

---

# 25. MVP-Critical Modules

For the first serious release, the most critical modules are:

1. access
2. membership
3. governance
4. voting
5. drafting
6. audit
7. notifications
8. admin

Publication and moderation are also important, but the core civic loop depends most heavily on the above.

---

# 26. Exhaustive-Version Minimum Standard

For the “nothing left undefined” version of the platform, every module listed in this document should be treated as a first-class module with:

* explicit ownership,
* explicit commands/use cases,
* explicit read surfaces,
* explicit events,
* explicit tests,
* and explicit collaboration rules.

That is the standard required to keep the system coherent as complexity grows.

---

# 27. Summary

The backend should be organized into a set of explicit responsibility-owning modules rather than a loose collection of routes, repositories, and utility files.

The most important rule is:

**each module should own one real institutional concern completely enough that other modules can depend on it without blurring responsibility.**

That is how the Civic Digital Governance Platform remains understandable, auditable, and maintainable as it becomes more serious.