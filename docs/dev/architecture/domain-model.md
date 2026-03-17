## FILE: `docs/architecture/domain-model.md`

# Domain Model

This document defines the intended domain model for the Ardtire Society Civic Governance Platform.

Its purpose is to make the platform’s institutional logic explicit enough that:

- the API can be built against real domain concepts
- the database schema can follow domain meaning instead of generic CRUD habits
- the web application can present governance workflows coherently
- another engineer can understand what the important entities are and how they relate

Unless explicitly verified in the implementation, this document should be treated as the intended domain source of truth rather than proof that every domain type, schema, service, or state machine already exists in code.

---

## 1. Domain Modeling Goals

The platform is not a generic community application. It is a governance platform for a membership-based civic institution.

That means the domain model must prioritize:

- institutional standing
- formal governance structures
- explicit authority
- lifecycle-driven processes
- rule-sensitive outcomes
- publication distinctions
- durable records
- auditability

The platform should not model core institutional behavior as anonymous content items or flat CRUD objects when governance semantics are materially different.

---

## 2. Domain Modeling Principles

### 2.1 Governance Is Process, Not Just Data

Many entities in this system are meaningful because of the workflows they move through.

Examples:

- an application is meaningful because it moves through intake and review states
- a proposal is meaningful because it moves through a formal governance lifecycle
- a vote is meaningful because it applies eligibility, timing, quorum, and threshold rules
- a record is meaningful because it may exist internally before publication

### 2.2 Identity, Standing, Role, and Office Must Be Distinct

The platform must not collapse all authority or legitimacy questions into one flat user-role field.

At minimum, the model must distinguish between:

- platform identity
- membership standing
- platform role
- office-held authority
- workflow-local permissions
- visibility/publication state

### 2.3 Canonical Governance State Must Be Explicit

The system must make it clear which state transitions are canonical governance events and which are only editorial or participatory behaviors.

### 2.4 Publication Is Not Equivalent to Existence

A record, notice, or outcome may exist internally long before it is public.

### 2.5 Outcomes Must Preserve Rule Context

A governance outcome should preserve enough rule context to answer:

- who acted
- what happened
- when it happened
- under what authority
- under which procedural rule version it happened

---

## 3. Bounded Contexts

The system should be modeled as a set of related but distinct bounded contexts.

---

## 3.1 Identity and Authentication

### Purpose

Represent who a person is in the platform from an authentication and account perspective.

### Core Concerns

- user identity
- authentication subject linkage
- identity provider linkage
- account activation state
- profile basics

### Important Boundary

This context does **not** by itself determine:

- membership standing
- governance eligibility
- office-held authority
- institutional legitimacy

Those are modeled elsewhere.

### Core Entities

- `User`
- `AuthIdentity`
- `UserProfile`

### Likely Core Fields

#### User
- `id`
- `email`
- `displayName`
- `status`
- `createdAt`
- `updatedAt`

#### AuthIdentity
- `id`
- `userId`
- `provider`
- `providerSubject`
- `issuer`
- `lastAuthenticatedAt`

#### UserProfile
- `userId`
- `preferredName`
- `bio`
- `locale`
- `timezone`

---

## 3.2 Authorization and Policy Context

### Purpose

Represent how the system determines whether an actor may perform or see something.

### Core Concerns

- platform role assignments
- standing-aware permissions
- office-aware permissions
- workflow-stage-aware permissions
- visibility enforcement

### Important Boundary

This context should evaluate policy. It should not erase domain distinctions by pretending every permission reduces to one global role enum.

### Core Entities / Structures

- `RoleAssignment`
- `PolicyDecision`
- `PermissionScope`
- `VisibilityScope`

### Core Ideas

A policy decision may depend on:

- identity
- standing
- office held
- governance body relationship
- proposal state
- publication state
- object visibility
- actor-specific ownership or responsibility

---

## 3.3 Membership and Standing Context

### Purpose

Represent how people enter, remain within, pause, or exit formal membership standing in the Society.

### Core Concerns

- application intake
- review
- approval or rejection
- standing changes
- suspension and restoration
- resignation
- lifecycle auditability

### Core Entities

- `MembershipApplication`
- `Membership`
- `StandingRecord`
- `StandingTransition`
- `MembershipReviewNote`

### Important Distinction

A user may exist without being a member.
A member may exist with a specific standing.
A standing change is not just profile editing; it is an institutional event.

### Likely Status Concepts

#### MembershipApplicationStatus
- `draft`
- `submitted`
- `under_review`
- `needs_more_information`
- `approved`
- `rejected`
- `withdrawn`
- `expired`

#### MembershipStanding
- `applicant`
- `provisional`
- `active`
- `suspended`
- `resigned`
- `rejected`
- `revoked`
- `archived`

### Example Entity Responsibilities

#### MembershipApplication
Represents an intake case for becoming a member or entering the formal governance ecosystem.

Likely fields:
- `id`
- `applicantUserId`
- `status`
- `submittedAt`
- `reviewedAt`
- `decisionAt`
- `currentStep`
- `notes`
- `createdAt`
- `updatedAt`

#### Membership
Represents the formal institutional relationship once standing exists.

Likely fields:
- `id`
- `userId`
- `standing`
- `effectiveFrom`
- `effectiveTo`
- `membershipClass`
- `createdAt`
- `updatedAt`

#### StandingTransition
Represents an auditable movement from one standing state to another.

Likely fields:
- `id`
- `membershipId`
- `fromStanding`
- `toStanding`
- `reason`
- `actorUserId`
- `occurredAt`
- `ruleVersionId`

---

## 3.4 Governance Structures Context

### Purpose

Represent the Society’s formal bodies and institutional structures.

### Core Concerns

- assemblies
- councils
- committees
- boards
- formal governance units
- scope of authority

### Core Entities

- `GovernanceBody`
- `BodyMembership`
- `BodyTerm`
- `BodyRuleReference`

### Likely Fields

#### GovernanceBody
- `id`
- `slug`
- `name`
- `kind`
- `description`
- `status`
- `visibility`
- `createdAt`
- `updatedAt`

#### BodyMembership
- `id`
- `bodyId`
- `userId`
- `membershipType`
- `termStart`
- `termEnd`
- `status`

---

## 3.5 Offices and Office Holders Context

### Purpose

Represent offices, appointments, holders, tenure, and office-based authority.

### Core Concerns

- institutional offices
- office appointments
- office holders
- term periods
- authority tied to office

### Core Entities

- `Office`
- `OfficeHolderAppointment`
- `OfficeAuthorityProfile`

### Important Distinction

A user can have:

- no office
- one office
- multiple offices over time
- temporary appointment authority

Office-held authority should not be conflated with broad admin roles.

### Likely Fields

#### Office
- `id`
- `slug`
- `name`
- `bodyId`
- `description`
- `status`

#### OfficeHolderAppointment
- `id`
- `officeId`
- `userId`
- `appointedAt`
- `effectiveFrom`
- `effectiveTo`
- `status`
- `appointingAuthority`
- `endedReason`

---

## 3.6 Proposal and Measure Context

### Purpose

Represent formal governance instruments that move through institutional workflows.

### Core Concerns

- proposal authoring
- proposal type
- sponsorship
- review
- scheduling
- readiness
- disposition

### Core Entities

- `Proposal`
- `ProposalRevision`
- `ProposalSponsor`
- `ProposalReview`
- `ProposalDisposition`
- `ProposalRuleContext`

### Important Modeling Rule

A proposal is not just a text document. It is a governance instrument with type, lifecycle, visibility, and procedural consequences.

### Likely Status Concepts

#### ProposalStatus
- `draft`
- `submitted`
- `under_review`
- `returned_for_revision`
- `scheduled`
- `open_for_vote`
- `certified`
- `ratified`
- `published`
- `rejected`
- `withdrawn`
- `expired`
- `superseded`
- `archived`

### Likely Fields

#### Proposal
- `id`
- `slug`
- `title`
- `summary`
- `proposalType`
- `status`
- `visibility`
- `authorUserId`
- `bodyId`
- `currentRevisionId`
- `submittedAt`
- `scheduledAt`
- `publishedAt`
- `createdAt`
- `updatedAt`

#### ProposalRevision
- `id`
- `proposalId`
- `versionNumber`
- `content`
- `changeSummary`
- `createdByUserId`
- `createdAt`

#### ProposalSponsor
- `id`
- `proposalId`
- `userId`
- `sponsorshipKind`
- `sponsoredAt`

---

## 3.7 Deliberation and Participation Context

### Purpose

Represent discussion, commentary, consultation, or participation layers connected to governance matters without making them the source of canonical governance state changes.

### Core Concerns

- structured discussion
- comments
- moderation
- consultation boundaries
- participation visibility

### Core Entities

- `DiscussionThread`
- `DiscussionComment`
- `ModerationAction`
- `ParticipationWindow`

### Important Boundary

Discussion does not itself mutate canonical governance state.

It may inform governance processes, but it should not replace formal domain operations.

---

## 3.8 Voting Context

### Purpose

Represent formal vote events, eligibility, timing, and result determination.

### Core Concerns

- vote creation
- voting windows
- voter eligibility
- ballot capture
- tallying
- quorum evaluation
- threshold evaluation
- outcome determination

### Core Entities

- `Vote`
- `VoteEligibilityRule`
- `Ballot`
- `VoteTally`
- `VoteOutcome`

### Important Modeling Rule

Voting must be modeled as a first-class governance event, not a generic polling widget.

### Likely Status Concepts

#### VoteStatus
- `draft`
- `scheduled`
- `open`
- `closed`
- `tallied`
- `certified`
- `voided`
- `archived`

### Likely Fields

#### Vote
- `id`
- `proposalId`
- `status`
- `opensAt`
- `closesAt`
- `eligibilityRuleId`
- `quorumRuleId`
- `thresholdRuleId`
- `createdAt`
- `updatedAt`

#### Ballot
- `id`
- `voteId`
- `voterUserId`
- `selection`
- `submittedAt`
- `status`

#### VoteOutcome
- `id`
- `voteId`
- `result`
- `eligibleCount`
- `castCount`
- `quorumMet`
- `thresholdMet`
- `computedAt`
- `ruleVersionId`

---

## 3.9 Certification and Ratification Context

### Purpose

Represent the formal post-vote or post-decision steps that finalize governance outcomes where required.

### Core Concerns

- certification
- ratification
- final authority confirmation
- legal/procedural effect

### Core Entities

- `CertificationRecord`
- `RatificationRecord`
- `OutcomeFinalization`

### Important Distinction

A vote result may exist before it is certified.
A certified result may still require ratification.
A ratified outcome may later be published.

These are related but distinct concepts.

### Likely Fields

#### CertificationRecord
- `id`
- `targetType`
- `targetId`
- `certifiedByUserId`
- `certifiedAt`
- `status`
- `notes`
- `ruleVersionId`

#### RatificationRecord
- `id`
- `targetType`
- `targetId`
- `ratifiedByBodyId`
- `ratifiedByUserId`
- `ratifiedAt`
- `status`
- `notes`
- `ruleVersionId`

---

## 3.10 Records, Notices, and Publication Context

### Purpose

Represent the institutional record layer and publication lifecycle.

### Core Concerns

- official records
- notices
- outcomes
- publication readiness
- public visibility
- archival behavior

### Core Entities

- `Record`
- `RecordVersion`
- `Notice`
- `Publication`
- `ArchiveEntry`

### Important Distinctions

The system must distinguish between:

- internal drafts
- internal authoritative records
- pending publication
- published official records
- archived records

### Likely Status Concepts

#### PublicationStatus
- `draft`
- `in_review`
- `approved_for_publication`
- `published`
- `unpublished`
- `archived`

### Likely Fields

#### Record
- `id`
- `recordType`
- `title`
- `status`
- `visibility`
- `sourceEntityType`
- `sourceEntityId`
- `currentVersionId`
- `createdAt`
- `updatedAt`

#### Publication
- `id`
- `targetType`
- `targetId`
- `status`
- `publishedAt`
- `publishedByUserId`
- `visibility`
- `channel`

---

## 3.11 Audit and Rule Context

### Purpose

Preserve traceability for governance-critical actions and the procedural regime under which they happened.

### Core Concerns

- actor
- action
- prior state
- next state
- reason
- rule version
- affected entity
- timestamp
- authority context

### Core Entities

- `AuditEvent`
- `RuleVersion`
- `RuleReference`
- `DecisionNote`

### Important Modeling Rule

Audit is not a bonus feature. It is a domain requirement.

### Likely Fields

#### AuditEvent
- `id`
- `actorUserId`
- `actionType`
- `entityType`
- `entityId`
- `priorState`
- `nextState`
- `reason`
- `authorityContext`
- `ruleVersionId`
- `occurredAt`

#### RuleVersion
- `id`
- `ruleFamily`
- `version`
- `description`
- `effectiveFrom`
- `effectiveTo`
- `status`

---

## 3.12 Content Management Context

### Purpose

Represent editorial and informational content for public communication and institutional reference.

### Core Concerns

- public pages
- news
- notices where editorially managed
- governance information
- institutional materials
- editorial workflow

### Core Entities

- `Page`
- `Article`
- `ContentCollection`
- `EditorialWorkflowState`

### Important Boundary

This context supports presentation and publication operations, but it is not the canonical owner of governance state transitions.

---

## 4. Core Cross-Cutting Concepts

These concepts appear across multiple contexts.

---

## 4.1 Visibility

Visibility must be explicit and enforceable.

### Suggested Visibility Values

- `public`
- `authenticated`
- `member`
- `role_restricted`
- `officer_only`
- `admin_only`
- `internal`
- `archived`

Visibility applies to more than pages. It should also apply where appropriate to:

- proposals
- votes
- records
- notices
- attachments
- actions
- review queues

---

## 4.2 Lifecycle State

Many entities in this platform are lifecycle-driven. Their states must not be treated as arbitrary labels.

Lifecycle state should be:

- explicit
- validated
- auditable
- transition-guarded

---

## 4.3 Rule Version Reference

Important decisions should preserve the rule-version reference used at the time of action.

This matters especially for:

- eligibility
- quorum
- threshold
- certification
- ratification
- effect dates

---

## 4.4 Effective Dates and Temporal Validity

Certain domain objects are only valid during defined periods.

Examples:

- membership standing periods
- office-holder terms
- voting windows
- rule-version effective periods
- publication windows

Time is a real domain concern in governance systems and must not be treated as incidental metadata.

---

## 5. Key Relationships

This section describes major domain relationships at a conceptual level.

### Identity to Membership

- one `User` may have zero or more membership-related records over time
- one active `Membership` usually belongs to one `User`

### User to Applications

- one `User` may submit one or more `MembershipApplication` records over time, depending on institutional rules

### Governance Bodies to Offices

- one `GovernanceBody` may have many `Office` records

### Offices to Office Holder Appointments

- one `Office` may have many `OfficeHolderAppointment` records over time
- one `User` may hold multiple offices over time

### Proposal to Revisions

- one `Proposal` has many `ProposalRevision` records

### Proposal to Vote

- one `Proposal` may have zero or more associated `Vote` records depending on rules

### Vote to Ballots

- one `Vote` has many `Ballot` records

### Proposal/Vote to Outcome Records

- a proposal or vote may produce certification, ratification, record, publication, and archival artifacts

### Any Governance Entity to Audit Events

- any major governance entity may have many associated `AuditEvent` records

---

## 6. Aggregate Suggestions

The system should likely treat the following as important aggregates or near-aggregate boundaries:

### Membership Aggregate
May include:
- membership application
- review notes
- standing transitions
- standing record

### Proposal Aggregate
May include:
- proposal
- revisions
- sponsors
- reviews
- lifecycle transitions

### Vote Aggregate
May include:
- vote
- ballots
- tally
- outcome

### Publication/Record Aggregate
May include:
- record
- versions
- publication state
- archive entry

Exact implementation may vary, but the key point is to keep transactional and lifecycle consistency inside meaningful institutional boundaries.

---

## 7. Domain Events

Whether or not the implementation formalizes events internally, the model should think in terms of important domain events.

Examples:

- `MembershipApplicationSubmitted`
- `MembershipApplicationApproved`
- `MembershipStandingChanged`
- `ProposalSubmitted`
- `ProposalScheduled`
- `VoteOpened`
- `VoteClosed`
- `VoteTallied`
- `OutcomeCertified`
- `OutcomeRatified`
- `RecordPublished`
- `RecordArchived`

These events matter because they help define:

- audit behavior
- notifications
- async work
- reporting
- observability

---

## 8. Suggested Shared Enums and Value Objects

### Shared Enums
Useful likely shared enums include:

- membership standing
- application status
- proposal status
- vote status
- publication status
- visibility scope
- body kind
- office status
- action type

### Value Objects
Useful likely value objects include:

- `DateRange`
- `VisibilityScope`
- `AuthorityContext`
- `RuleReference`
- `PublicationChannel`
- `VoteThreshold`
- `QuorumDefinition`

Value objects should be used where they help make rules explicit and prevent loose primitive misuse.

---

## 9. Domain Invariants

The platform should preserve invariants such as:

- an invalid lifecycle transition is not permitted
- a member cannot vote if not eligible under the applicable rule set
- publication cannot occur before required prerequisites are satisfied
- a standing transition must record who performed it and when
- certification cannot happen for an ineligible target state
- ratification cannot happen where the required prior step is absent
- records must retain enough context to explain their source and publication state

These invariants should be encoded in domain logic and reinforced by tests.

---

## 10. Anti-Patterns to Avoid

The following are especially dangerous for this platform:

### Generic CRUD Flattening
Modeling proposals, votes, outcomes, and records as generic objects with arbitrary status strings and no real lifecycle rules.

### Role-Only Authorization
Pretending every permission question can be answered by a single user role.

### CMS-as-Canonical-State
Allowing editorial tooling to become the mutation owner for governance state.

### Hidden Rule Context
Producing outcomes without storing the rules or rule-version context used.

### Publication Collapse
Treating internal creation and public publication as the same act.

---

## 11. What the Database Should Reflect

The database schema should reflect real domain meaning.

That means it should preserve:

- explicit foreign-key relationships where appropriate
- lifecycle states
- timestamps for major actions
- actor references for institutional events
- rule-version references where required
- source-entity relationships for records/publications
- history tables or audit-event structures where needed

It should not be a flat content-store with governance semantics implied only in UI code.

---

## 12. What the API Should Reflect

The API should expose domain operations rather than thin generic CRUD when stronger semantics exist.

Examples of better domain operations:

- approve membership application
- request more application information
- suspend member
- restore member
- submit proposal
- schedule proposal for vote
- open vote
- certify outcome
- ratify outcome
- publish record
- archive record

These operations are more meaningful than generic update endpoints with arbitrary field changes.

---

## 13. What the UI Should Reflect

The UI should reflect domain truth, not hide it.

That means users should be able to understand:

- their standing
- their available actions
- the current state of proposals
- whether a vote is open
- whether a result is certified or ratified
- whether a record is internal, pending publication, published, or archived

A governance platform must make institutional state legible.

---

## 14. Current Modeling Assumptions

This document currently assumes:

- modular-monolith-first implementation
- explicit state-machine-driven governance workflows
- rule-version tracking for important outcomes
- separation between governance, content, and participation layers
- formal distinction between user identity and institutional legitimacy

If these assumptions change, they should be changed explicitly and propagated coherently.

---

## 15. What This Document Does Not Claim

This document does not itself prove that:

- all entities already exist in code
- all schemas already exist in Prisma
- all state machines are implemented
- all invariants are tested
- all relationships are final

It defines the intended domain model and the conceptual backbone the implementation should follow.