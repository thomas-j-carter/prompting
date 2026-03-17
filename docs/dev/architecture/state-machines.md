## FILE: `docs/architecture/state-machines.md`

# State Machines

This document defines the intended lifecycle and state-machine model for the Ardtire Society Civic Governance Platform.

Its purpose is to make the platform’s procedural behavior explicit enough that:

- lifecycle rules are not hidden in scattered business logic
- invalid transitions are identifiable
- API design can align with real domain operations
- permissions can be evaluated in context
- test cases can be written systematically
- audit and rule-version behavior can be anchored to actual transitions

Unless explicitly verified in the implementation, this document should be treated as the intended lifecycle contract rather than proof that every transition is already enforced in code.

---

## 1. Why State Machines Matter Here

This platform is governance-heavy, rule-bound, and institutionally sensitive.

That means many important entities should not behave like freeform editable records.

Instead, they should move through explicit states with:

- allowed transitions
- guards
- side effects
- actor requirements
- terminal states
- audit implications
- rule-version references where applicable

This is especially important for:

- membership applications
- membership standing
- proposals
- voting
- certification
- ratification
- publication
- archival

---

## 2. State Machine Modeling Rules

### 2.1 Every Important Lifecycle Must Have Named States

Avoid vague or inconsistent status labels.

### 2.2 Transitions Must Be Intentional

A transition should occur through a named operation, not by arbitrary status mutation.

### 2.3 Guards Must Be Explicit

A transition may depend on:

- current state
- actor authority
- standing
- office held
- date/window timing
- prerequisite completion
- visibility or publication readiness
- rule-version logic

### 2.4 Side Effects Must Be Defined

Transitions often have consequences such as:

- writing audit events
- generating notices
- updating derived status
- creating downstream records
- triggering notifications

### 2.5 Terminal States Must Be Treated Seriously

Some states are terminal, meaning ordinary forward motion ends there.

### 2.6 Historical Trace Must Survive

The platform should preserve enough information to reconstruct who moved an entity, when, and under what rule context.

---

## 3. Shared Vocabulary

### State
The current lifecycle position of an entity.

### Transition
An allowed movement from one state to another.

### Guard
A required condition that must be satisfied before a transition can occur.

### Side Effect
An additional action caused by a successful transition.

### Terminal State
A state from which normal forward lifecycle transitions do not continue.

### Rule Version Reference
A pointer to the procedural rule set or version relevant to the transition or outcome.

---

## 4. Membership Application State Machine

### Purpose

Control the intake and review lifecycle for applicants.

### States

- `draft`
- `submitted`
- `under_review`
- `needs_more_information`
- `approved`
- `rejected`
- `withdrawn`
- `expired`

### Conceptual Flow

```text
draft
  -> submitted
submitted
  -> under_review
  -> withdrawn
under_review
  -> needs_more_information
  -> approved
  -> rejected
  -> withdrawn
needs_more_information
  -> under_review
  -> withdrawn
approved
  -> terminal
rejected
  -> terminal
withdrawn
  -> terminal
expired
  -> terminal
````

### State Definitions

#### `draft`

Application exists but has not been formally submitted.

#### `submitted`

Application has been formally entered into review intake.

#### `under_review`

Authorized reviewers are actively evaluating the application.

#### `needs_more_information`

The applicant must respond before review can continue meaningfully.

#### `approved`

Application has been accepted and is ready for downstream membership creation or standing establishment.

#### `rejected`

Application has been denied.

#### `withdrawn`

Application has been withdrawn by the applicant or formally terminated according to process.

#### `expired`

Application became stale or missed required deadlines under defined rules.

### Allowed Transitions and Guards

#### `draft -> submitted`

Guards:

* required fields complete
* applicant identity exists
* submission requirements satisfied

Side effects:

* record submission timestamp
* create audit event
* notify reviewers if applicable

#### `submitted -> under_review`

Guards:

* authorized reviewer or workflow automation
* submission is valid and not already terminal

Side effects:

* assign reviewer or queue
* create audit event

#### `under_review -> needs_more_information`

Guards:

* authorized reviewer
* application still active

Side effects:

* notify applicant
* create review note
* audit transition

#### `needs_more_information -> under_review`

Guards:

* requested information provided
* re-entry allowed by rule

Side effects:

* clear pending-info requirement
* audit transition

#### `under_review -> approved`

Guards:

* reviewer/authority permitted
* all required review conditions satisfied

Side effects:

* decision timestamp
* audit event
* trigger downstream membership/standing creation workflow

#### `under_review -> rejected`

Guards:

* authorized reviewer/authority
* decision rationale recorded where required

Side effects:

* decision timestamp
* audit event
* notify applicant if applicable

#### `submitted|under_review|needs_more_information -> withdrawn`

Guards:

* applicant or authority allowed to withdraw at this stage

Side effects:

* audit event
* mark closure reason

### Terminal States

* `approved`
* `rejected`
* `withdrawn`
* `expired`

---

## 5. Membership Standing State Machine

### Purpose

Represent a member’s institutional standing lifecycle.

### States

* `applicant`
* `provisional`
* `active`
* `suspended`
* `resigned`
* `revoked`
* `archived`

Depending on final policy, `rejected` may remain an application outcome rather than a standing state.

### Conceptual Flow

```text
applicant
  -> provisional
  -> archived
provisional
  -> active
  -> suspended
  -> resigned
  -> revoked
active
  -> suspended
  -> resigned
  -> revoked
suspended
  -> active
  -> resigned
  -> revoked
resigned
  -> archived
revoked
  -> archived
archived
  -> terminal
```

### State Definitions

#### `applicant`

Identity exists in the membership pipeline but not in formal active standing.

#### `provisional`

Entry standing exists but full active standing is not yet complete.

#### `active`

Member is in good standing and may participate according to rules.

#### `suspended`

Member remains in the system but standing is restricted.

#### `resigned`

Member voluntarily exited standing.

#### `revoked`

Membership standing was formally removed.

#### `archived`

Historical record retained, no active standing lifecycle continues.

### Important Guards

Transitions should consider:

* authorized actor
* rationale requirement
* effective date
* whether pending obligations block restoration or resignation handling
* rule-version context

### Key Transitions

#### `applicant -> provisional`

Likely triggered by approved membership application.

#### `provisional -> active`

Guards:

* onboarding or institutional prerequisites complete

#### `active -> suspended`

Guards:

* authorized authority
* reason recorded
* effective date defined

#### `suspended -> active`

Guards:

* restoration authority present
* restoration conditions satisfied

#### `active|suspended|provisional -> resigned`

Guards:

* member or authority allowed
* applicable exit handling performed

#### `active|suspended|provisional -> revoked`

Guards:

* formal authority
* rule-based grounds satisfied
* reason recorded

### Side Effects

Many standing transitions should:

* generate audit events
* update eligibility consequences
* affect permissions
* affect active body memberships or voting eligibility
* possibly generate notices

### Terminal or Near-Terminal States

* `archived`
* in many implementations, `resigned` and `revoked` may effectively become terminal except for archival movement

---

## 6. Proposal Lifecycle State Machine

### Purpose

Represent the formal lifecycle of a governance proposal or measure.

### States

* `draft`
* `submitted`
* `under_review`
* `returned_for_revision`
* `scheduled`
* `open_for_vote`
* `certified`
* `ratified`
* `published`
* `rejected`
* `withdrawn`
* `expired`
* `superseded`
* `archived`

Not every proposal type must use every state, but the model should support the full serious lifecycle.

### Conceptual Flow

```text
draft
  -> submitted
  -> withdrawn
submitted
  -> under_review
  -> withdrawn
under_review
  -> returned_for_revision
  -> scheduled
  -> rejected
  -> withdrawn
returned_for_revision
  -> submitted
  -> withdrawn
scheduled
  -> open_for_vote
  -> withdrawn
  -> expired
open_for_vote
  -> certified
  -> rejected
  -> expired
certified
  -> ratified
  -> published
  -> rejected
ratified
  -> published
published
  -> archived
published
  -> superseded
rejected
  -> archived
withdrawn
  -> archived
expired
  -> archived
superseded
  -> archived
archived
  -> terminal
```

### State Definitions

#### `draft`

Proposal is being authored and is not yet formally submitted.

#### `submitted`

Proposal is formally entered into the institutional process.

#### `under_review`

Proposal is under governance/committee/reviewer scrutiny.

#### `returned_for_revision`

Proposal requires revision before forward progress.

#### `scheduled`

Proposal has passed review and is scheduled for the next process step, often a vote.

#### `open_for_vote`

Voting window is active.

#### `certified`

Result or readiness has been formally certified.

#### `ratified`

Outcome has received required secondary approval where applicable.

#### `published`

Proposal outcome or measure has become an official published record.

#### `rejected`

Proposal failed review or failed procedurally/substantively before effect.

#### `withdrawn`

Proposal was withdrawn by the author or authority according to rule.

#### `expired`

Proposal missed required timing windows or became procedurally stale.

#### `superseded`

Proposal was replaced by a later proposal or enactment.

#### `archived`

Proposal remains preserved as historical institutional memory.

### Key Transition Guards

#### `draft -> submitted`

Guards:

* required authoring fields complete
* proposer is authorized to submit this proposal type
* sponsorship requirements satisfied if applicable

#### `submitted -> under_review`

Guards:

* proposal accepted into formal queue
* correct body or reviewer exists

#### `under_review -> returned_for_revision`

Guards:

* reviewer/body authority exists
* revision rationale recorded

#### `under_review -> scheduled`

Guards:

* review complete
* scheduling prerequisites satisfied
* proposal deemed ready for next procedural step

#### `scheduled -> open_for_vote`

Guards:

* scheduled timing reached
* vote context created
* eligibility and rules resolved

#### `open_for_vote -> certified`

Guards:

* vote closed
* tally complete
* certification actor or automation authorized
* applicable rule checks performed

#### `certified -> ratified`

Guards:

* ratification required
* ratifying authority/body exists
* ratification rules satisfied

#### `certified|ratified -> published`

Guards:

* all required upstream steps complete
* publication authority present
* publication package or record ready

### Side Effects

Proposal transitions often produce:

* audit events
* review notes
* vote creation
* notifications
* record generation
* publication artifacts
* body scheduling entries

### Terminal or Near-Terminal States

* `archived`
* `rejected`, `withdrawn`, `expired`, `superseded` usually flow only toward archival

---

## 7. Voting Lifecycle State Machine

### Purpose

Represent the lifecycle of a formal vote event.

### States

* `draft`
* `scheduled`
* `open`
* `closed`
* `tallied`
* `certified`
* `voided`
* `archived`

### Conceptual Flow

```text
draft
  -> scheduled
  -> voided
scheduled
  -> open
  -> voided
open
  -> closed
  -> voided
closed
  -> tallied
  -> voided
tallied
  -> certified
  -> voided
certified
  -> archived
voided
  -> archived
archived
  -> terminal
```

### State Definitions

#### `draft`

Vote exists conceptually but is not yet scheduled for execution.

#### `scheduled`

Vote is formally set up with timing and rules but not yet open.

#### `open`

Eligible participants may cast ballots.

#### `closed`

Voting window has ended.

#### `tallied`

Ballots have been counted and rule checks have been applied.

#### `certified`

Vote outcome has been formally accepted as valid.

#### `voided`

Vote is invalidated or cancelled.

#### `archived`

Vote remains as a historical record.

### Important Guards

#### `scheduled -> open`

Guards:

* current time within opening conditions
* eligibility rule resolved
* quorum/threshold references present if needed
* proposal/measure is in the correct upstream state

#### `open -> closed`

Guards:

* closing time reached or authorized early closure rule satisfied

#### `closed -> tallied`

Guards:

* ballots finalized
* no further ballot mutation allowed
* tally logic available

#### `tallied -> certified`

Guards:

* tally complete
* rule checks complete
* certification authority/automation present

### Side Effects

Voting transitions may produce:

* ballot lock behavior
* tally generation
* outcome generation
* audit events
* downstream certification handling
* notifications

### Terminal or Near-Terminal States

* `archived`
* `voided` usually only transitions to archival

---

## 8. Certification Lifecycle State Machine

### Purpose

Represent formal confirmation that a result or action is procedurally valid.

### States

* `pending`
* `certified`
* `declined`
* `voided`
* `archived`

### Conceptual Flow

```text
pending
  -> certified
  -> declined
  -> voided
certified
  -> archived
declined
  -> archived
voided
  -> archived
archived
  -> terminal
```

### State Definitions

#### `pending`

Certification is required or expected but not yet completed.

#### `certified`

Certification completed successfully.

#### `declined`

Certification was refused due to failed prerequisites or invalidity.

#### `voided`

Certification process invalidated or cancelled.

#### `archived`

Historical record retained.

### Important Guards

#### `pending -> certified`

Guards:

* target entity is in certifiable condition
* certification authority exists
* rule checks complete
* required evidence or context present

#### `pending -> declined`

Guards:

* authority exists
* failure rationale recorded

### Side Effects

* audit event
* record generation
* downstream ratification unlock
* notice generation where appropriate

---

## 9. Ratification Lifecycle State Machine

### Purpose

Represent formal secondary approval by a required body or authority.

### States

* `not_required`
* `pending`
* `ratified`
* `declined`
* `voided`
* `archived`

### Conceptual Flow

```text
not_required
  -> archived
pending
  -> ratified
  -> declined
  -> voided
ratified
  -> archived
declined
  -> archived
voided
  -> archived
archived
  -> terminal
```

### State Definitions

#### `not_required`

The target does not require ratification under current rules.

#### `pending`

Ratification is required and awaiting action.

#### `ratified`

Ratification completed successfully.

#### `declined`

Ratification was not granted.

#### `voided`

Ratification process was invalidated or cancelled.

#### `archived`

Historical record retained.

### Important Guards

#### `pending -> ratified`

Guards:

* ratifying body/authority exists
* upstream prerequisites complete
* ratification procedure satisfied

#### `pending -> declined`

Guards:

* ratifying authority acted
* rationale or result recorded as required

### Side Effects

* audit event
* publication readiness changes
* downstream outcome finalization

---

## 10. Publication Lifecycle State Machine

### Purpose

Represent the transition from internal institutional existence to public or scoped publication.

### States

* `draft`
* `in_review`
* `approved_for_publication`
* `published`
* `unpublished`
* `archived`

### Conceptual Flow

```text
draft
  -> in_review
  -> archived
in_review
  -> approved_for_publication
  -> draft
  -> archived
approved_for_publication
  -> published
  -> in_review
published
  -> unpublished
  -> archived
unpublished
  -> published
  -> archived
archived
  -> terminal
```

### State Definitions

#### `draft`

Publication object or publication-ready record exists internally but is not yet being formally reviewed.

#### `in_review`

Publication package is under editorial or procedural review.

#### `approved_for_publication`

Internal checks are complete and the record is ready to be made visible.

#### `published`

Record/notice/outcome is publicly or otherwise officially visible.

#### `unpublished`

Record was previously published but has been removed from active publication under a defined rule.

#### `archived`

Publication remains in the historical archive.

### Important Guards

#### `draft -> in_review`

Guards:

* content/record completeness threshold reached
* required upstream source exists

#### `in_review -> approved_for_publication`

Guards:

* editorial/procedural checks complete
* required certifications/ratifications complete where applicable

#### `approved_for_publication -> published`

Guards:

* authorized publisher or workflow automation
* publication metadata complete
* visibility scope resolved

### Side Effects

* public visibility changes
* search indexing or discoverability updates
* notifications
* audit event
* archive linkage preparation

---

## 11. Archival Lifecycle State Machine

### Purpose

Represent the final historical preservation stage for records and governance artifacts.

### States

* `active`
* `archived`

In some implementations, archival may be a final state overlay rather than a full separate machine. Even then, the archival transition should be explicit.

### Conceptual Flow

```text
active
  -> archived
archived
  -> terminal
```

### Important Guards

#### `active -> archived`

Guards:

* entity is eligible for archival
* active workflow no longer continues
* archival authority or retention rule satisfied

### Side Effects

* discoverability changes
* mutability restrictions
* archival metadata capture
* audit event

---

## 12. Cross-Machine Dependencies

These state machines are not isolated. Important dependencies include:

### Membership Application -> Membership Standing

An approved application may trigger applicant-to-member or applicant-to-provisional standing logic.

### Proposal -> Vote

A proposal usually cannot move to `open_for_vote` unless a valid vote lifecycle is prepared.

### Vote -> Certification

A vote usually cannot reach certified outcome status before tally and rule checks complete.

### Certification -> Ratification

Ratification may depend on successful certification.

### Certification/Ratification -> Publication

Publication may depend on successful upstream governance completion.

### Any Active Entity -> Archive

Archival generally happens only after the meaningful active lifecycle has ended.

These dependencies should be represented in domain rules and tests, not only in UI logic.

---

## 13. Authority Considerations for Transitions

Transitions may depend on different authority sources.

Examples:

* applicant self-action
* member self-action
* reviewer authority
* officer authority
* office-held authority
* body-level authority
* admin authority
* workflow automation

The system should not assume “admin” is the correct answer to all state transitions. Some transitions are more properly tied to office or body authority.

---

## 14. Rule Version References

Some transitions or outcomes should preserve rule-version references, especially where outcomes depend on:

* eligibility rules
* quorum rules
* threshold rules
* certification rules
* ratification rules
* publication prerequisites

Examples:

* `VoteOutcome.ruleVersionId`
* `StandingTransition.ruleVersionId`
* `CertificationRecord.ruleVersionId`
* `RatificationRecord.ruleVersionId`

This helps explain not only what happened, but under which governance rule set it happened.

---

## 15. Audit Expectations

Every important transition should produce an audit event or equivalent trace with at least:

* actor
* action type
* entity type
* entity id
* prior state
* next state
* occurred at
* reason or note where required
* authority context where useful
* rule-version reference where applicable

State machines without audit are incomplete for this platform.

---

## 16. Testing Expectations by State Machine

Each important machine should have tests for:

* valid transitions
* invalid transitions
* unauthorized transitions
* missing prerequisite transitions
* timing/window-sensitive transitions
* terminal-state behavior
* side effects where domain-critical
* rule-version persistence where relevant

Examples:

### Proposal Tests

* cannot move from `draft` directly to `published`
* cannot open for vote without required scheduling/preconditions
* cannot ratify before certification if ratification depends on it

### Voting Tests

* cannot tally before closure
* cannot certify before tally
* cannot cast ballot when vote is not open

### Publication Tests

* cannot publish before approval-for-publication
* cannot expose internal-only records publicly without correct transition

---

## 17. Recommended API Operation Alignment

API endpoints should align to transition operations, not just raw status editing.

Examples of good domain-aligned operations:

* submit membership application
* request additional application information
* approve membership application
* suspend member
* restore member
* submit proposal
* return proposal for revision
* schedule proposal
* open vote
* close vote
* tally vote
* certify outcome
* ratify outcome
* approve for publication
* publish record
* archive record

These operations make lifecycle meaning explicit.

---

## 18. Anti-Patterns to Avoid

### Freeform Status Mutation

Allowing arbitrary status changes through generic update endpoints.

### Hidden Workflow Rules

Encoding transition guards in scattered UI conditionals only.

### Missing Terminal-State Discipline

Allowing archived/rejected/withdrawn entities to behave as if still active without explicit reactivation rules.

### Missing Side-Effect Clarity

Letting notifications, audits, or downstream records happen implicitly without documented transition ownership.

### Lifecycle Conflation

Treating certification, ratification, and publication as one step when they are distinct institutional concepts.

---

## 19. Current Assumptions

This document currently assumes:

* explicit state-machine-driven governance design
* modular-monolith-first implementation
* API operations aligned to transitions
* auditability as a core requirement
* rule-version tracking for important governance outcomes

If these assumptions change, the changes should be made explicitly and propagated to:

* domain model docs
* API contracts
* tests
* UI workflow behavior
* seed data and fixtures

---

## 20. What This Document Does Not Claim

This document does not itself prove that:

* all state machines already exist in code
* all transitions are enforced
* all guards are implemented
* all audit events are wired
* all rule-version references are stored
* all lifecycle tests exist

It defines the intended procedural backbone for the platform’s lifecycle-driven behavior.

```

Progress update:
- Completed `docs/architecture/domain-model.md`
- Completed `docs/architecture/state-machines.md`

Countdown to completion: **0 docs remaining in this batch**

Next exact step: generate the matching implementation-facing companions:
- `packages/types` domain enums/types
- `packages/validation` schemas
- `packages/domain` state transition logic
- initial Prisma schema aligned to these docs
```
