## `EVENT_MODEL_V1.MD`

# event_model_v1.md

# Ardtire Society Civic Digital Governance Platform
## Event Model v1

## Document Status

- Version: v1
- Purpose: define the recommended event model for the platform
- Scope: domain events, event categories, producers, consumers, payload conventions, and event-driven implications
- Audience: backend engineers, architects, QA, product planners, and operators

---

# 1. Purpose of This Document

This document defines the recommended event model for the Ardtire Society Civic Digital Governance Platform.

Its purpose is to specify how important business events should be represented and used across the platform.

The platform is highly workflow-driven. That means meaningful state changes should not exist only as silent database mutations. They should also emit domain events that can drive:

- notifications,
- audit logging,
- dashboards,
- activity feeds,
- search indexing,
- publication updates,
- archive/timeline generation,
- and downstream workflow automation.

This document is not a broker-specific implementation plan. It is the conceptual event architecture.

---

# 2. Why an Event Model Matters Here

This platform has many actions whose significance goes beyond a single table update.

Examples:

- a membership application is approved;
- a proposal enters discussion;
- a vote window opens;
- a vote closes and an outcome is computed;
- a new authoritative draft state becomes current;
- a moderation action restricts participation.

Each of those should be treated as a meaningful business event because multiple parts of the system may need to react.

Without an event model, the platform risks becoming:
- tightly coupled,
- harder to audit,
- harder to notify from,
- harder to build feeds around,
- and harder to evolve.

---

# 3. Event Model Principles

## 3.1 Events should reflect business meaning

Emit:
- `membership.application.approved`
not:
- `membership.status_field_changed`

## 3.2 Events should be facts, not commands

An event records something that happened.
It does not instruct another service what to do.

## 3.3 Events should be emitted for meaningful transitions

Not every field update requires an event.
Institutionally meaningful state changes usually do.

## 3.4 Events should be immutable once emitted

Corrections should happen via subsequent events, not silent mutation of prior event meaning.

## 3.5 Events should be idempotently consumable

Consumers should tolerate retries or duplicate delivery safely.

## 3.6 Events and audit records are related but not identical

Events describe business facts.
Audit records preserve traceability and operator accountability.

Many important events should also create audit records, but they are not the same object.

---

# 4. Event Categories

The platform should treat events in the following broad categories.

1. Identity and access events
2. Membership events
3. Governance proposal events
4. Discussion events
5. Voting events
6. Outcome events
7. Authoritative draft events
8. Publication events
9. Moderation events
10. Administration events
11. Notification and activity events
12. System/integration events

---

# 5. Recommended Naming Convention

Recommended format:

`domain.entity.event-name`

Examples:
- `auth.user.registered`
- `membership.application.submitted`
- `governance.proposal.opened-for-discussion`
- `voting.window.opened`
- `draft.authoritative-state.published-current`

Recommended style:
- lowercase
- dot-separated
- past-tense event semantics

---

# 6. Event Envelope Recommendation

Every event should carry a consistent envelope.

## Recommended envelope fields

- event_id
- event_type
- occurred_at
- producer
- actor_user_id_optional
- target_object_type
- target_object_id
- correlation_id_optional
- causation_id_optional
- payload
- version

## Example

```json
{
  "event_id": "evt_123",
  "event_type": "membership.application.approved",
  "occurred_at": "2026-03-17T20:15:00Z",
  "producer": "membership-service",
  "actor_user_id": "usr_reviewer_1",
  "target_object_type": "MembershipApplication",
  "target_object_id": "ma_123",
  "correlation_id": "req_abc",
  "causation_id": "cmd_approve_1",
  "version": 1,
  "payload": {
    "applicationId": "ma_123",
    "applicantUserId": "usr_45",
    "decisionType": "Approved",
    "memberRecordId": "mem_90"
  }
}
````

---

# 7. Identity and Access Events

# 7.1 Core events

* `auth.user.registered`
* `auth.user.email-verified`
* `auth.user.logged-in`
* `auth.user.logged-out`
* `auth.user.password-reset-requested`
* `auth.user.password-reset-completed`
* `access.user-status.changed`
* `access.user-role.assigned`
* `access.user-role.revoked`
* `access.user.deactivated`
* `access.user.reactivated`

# 7.2 Typical producers

* auth module
* access/administration module

# 7.3 Typical consumers

* audit subsystem
* notification subsystem
* admin activity feed
* session/security monitoring
* analytics/reporting later

# 7.4 Notes

Not all auth events need broad fanout, but registration, access-status change, role assignment, and deactivation are important domain-level signals.

---

# 8. Membership Events

# 8.1 Core events

* `membership.application.started`
* `membership.application.updated`
* `membership.application.submitted`
* `membership.application.review-taken`
* `membership.application.more-info-requested`
* `membership.application.resubmitted`
* `membership.application.approved`
* `membership.application.rejected`
* `membership.application.withdrawn`
* `membership.record.created`
* `membership.status.changed`

# 8.2 Typical producers

* membership module

# 8.3 Typical consumers

* notification subsystem
* audit subsystem
* dashboard aggregator
* access/permissions recalculation
* activity feed
* member directory / roster view updates
* archive/timeline subsystem

# 8.4 Important implications

## When `membership.application.approved` fires

Likely downstream effects include:

* create or activate MembershipRecord
* change access status to Member
* notify applicant
* refresh dashboard
* add activity event
* audit record

---

# 9. Governance Proposal Events

# 9.1 Core events

* `governance.proposal.draft-created`
* `governance.proposal.updated`
* `governance.proposal.submitted`
* `governance.proposal.review-taken`
* `governance.proposal.returned-for-revision`
* `governance.proposal.opened-for-discussion`
* `governance.proposal.marked-ready-for-vote`
* `governance.proposal.withdrawn`
* `governance.proposal.superseded`
* `governance.proposal.state-changed`

# 9.2 Revision events

* `governance.revision.created`
* `governance.revision.submitted`
* `governance.revision.accepted-as-current`
* `governance.revision.archived`

# 9.3 Typical producers

* governance module

# 9.4 Typical consumers

* notifications
* audit
* dashboard aggregators
* activity feed
* search indexing
* archive/timeline
* voting module readiness logic

# 9.5 Notes

The specific event `governance.proposal.state-changed` can exist as a generic event, but the platform should still emit stronger semantic events like `opened-for-discussion` or `marked-ready-for-vote` for important milestones.

---

# 10. Discussion Events

# 10.1 Core events

* `discussion.thread.opened`
* `discussion.thread.locked`
* `discussion.thread.unlocked`
* `discussion.thread.archived`
* `discussion.comment.created`
* `discussion.comment.edited`
* `discussion.comment.replied`
* `discussion.comment.reported`
* `discussion.comment.hidden`
* `discussion.comment.removed`

# 10.2 Typical producers

* discussion module
* moderation module

# 10.3 Typical consumers

* notifications
* activity feed
* moderation queue
* audit
* dashboard “recent activity” surfaces

# 10.4 Notes

Comment-created/replied events may be extremely frequent. The system may later choose to treat them differently from rarer state-transition events.

---

# 11. Voting Events

# 11.1 Core events

* `voting.window.created`
* `voting.window.scheduled`
* `voting.window.opened`
* `voting.window.closed`
* `voting.window.certified`
* `voting.window.voided`
* `voting.eligibility.snapshot-created`
* `voting.ballot.cast`
* `voting.ballot.updated`
* `voting.ballot.invalidated`
* `voting.tally.computed`

# 11.2 Typical producers

* voting module

# 11.3 Typical consumers

* notifications
* audit
* proposal status sync logic
* dashboards
* activity feed
* archive/timeline
* result publication logic

# 11.4 Notes

Vote-window events are especially important because they often trigger member-facing alerts and proposal state changes.

---

# 12. Outcome Events

# 12.1 Core events

* `outcome.proposal.adopted`
* `outcome.proposal.rejected`
* `outcome.proposal.returned`
* `outcome.proposal.withdrawn`
* `outcome.proposal.superseded`
* `outcome.proposal.voided`
* `outcome.proposal.certified`

# 12.2 Typical producers

* voting/outcomes module

# 12.3 Typical consumers

* draft/authoritative-state module
* publications
* notifications
* audit
* activity feed
* archive/timeline
* search indexing

# 12.4 Notes

These are major institutional events and should be treated as first-class signals.

---

# 13. Authoritative Draft Events

# 13.1 Core events

* `draft.authoritative-state.created`
* `draft.authoritative-state.published-current`
* `draft.authoritative-state.superseded`
* `draft.authoritative-state.archived`

# 13.2 Typical producers

* authoritative draft module
* editorial/publication module where integrated

# 13.3 Typical consumers

* public/member current-draft views
* notifications
* publications
* archive/timeline
* audit
* search indexing

# 13.4 Notes

Only one state should normally be current, so publish-current and superseded events should be tightly coordinated.

---

# 14. Publication Events

# 14.1 Core events

* `publication.item.created`
* `publication.item.updated`
* `publication.item.submitted-for-review`
* `publication.item.published`
* `publication.item.unpublished`
* `publication.item.archived`

# 14.2 Typical producers

* publication/editorial module

# 14.3 Typical consumers

* public site rendering/cache invalidation
* notifications if applicable
* audit
* activity feed
* search indexing
* archive/timeline

---

# 15. Moderation Events

# 15.1 Core events

* `moderation.report.created`
* `moderation.report.review-taken`
* `moderation.report.dismissed`
* `moderation.report.resolved`
* `moderation.action.content-hidden`
* `moderation.action.content-removed`
* `moderation.action.thread-locked`
* `moderation.action.user-restricted`
* `moderation.action.user-restriction-lifted`

# 15.2 Typical producers

* moderation module

# 15.3 Typical consumers

* audit
* moderation dashboard
* user notification where policy permits
* admin dashboard
* activity/timeline where appropriate

---

# 16. Administration Events

# 16.1 Core events

* `admin.user-role.assigned`
* `admin.user-role.revoked`
* `admin.user.deactivated`
* `admin.user.reactivated`
* `admin.workflow.override-applied`
* `admin.settings.updated`

# 16.2 Typical producers

* administration module

# 16.3 Typical consumers

* audit
* admin activity feed
* security review
* operator notifications where appropriate

---

# 17. Notification and Activity Derivation

# 17.1 Principle

Notifications and activity feed entries should usually be derived from business events, not emitted as primary source-of-truth events unless there is a strong reason.

## Example

Business event:

* `membership.application.approved`

Derived effects:

* create notification for applicant
* create activity feed event
* create audit record
* recalculate dashboard state

# 17.2 Useful derived notification triggers

* application more-info-requested
* application approved
* application rejected
* proposal opened-for-discussion
* proposal returned-for-revision
* proposal marked-ready-for-vote
* voting window opened
* voting window closed / outcome published
* authoritative draft published-current
* moderation action affecting user participation

---

# 18. Event Producers and Consumers Overview

# 18.1 Main producers

* auth/access
* membership
* governance
* discussion
* voting
* outcomes
* draft
* publication
* moderation
* administration

# 18.2 Main consumers

* audit logger
* notification service
* activity feed projector
* dashboard/projected read models
* search indexing
* archive/timeline projector
* analytics/reporting later
* cache invalidation / UI refresh triggers later

---

# 19. Read-Model / Projection Candidates

The event model can support projected read models for frontend efficiency.

## Strong projection candidates

* user dashboard summary
* membership review queue summary
* proposal activity feed
* open-vote list
* proposal timeline/history view
* current authoritative draft summary
* admin dashboard snapshot
* moderation queue snapshot

These may be implemented initially through query aggregation against normalized tables, but the event model makes later projection systems cleaner.

---

# 20. Delivery and Reliability Recommendations

# 20.1 Transactional consistency recommendation

Events should ideally be persisted alongside the business transaction that caused them, such as via:

* outbox pattern
* transactional event table
* durable event log write in same commit boundary

# 20.2 Delivery recommendation

Consumers should assume:

* at least once delivery
* possible retries
* possible duplicate messages

Therefore consumers must be idempotent.

# 20.3 Ordering recommendation

Ordering matters strongly within a single aggregate/object timeline.
Global total ordering is usually unnecessary.

---

# 21. Event Payload Design Guidance

Each event payload should include enough business context to be useful, but should not be bloated.

## Recommended payload contents

* key IDs
* resulting state/status
* relevant prior state where useful
* principal actor
* important timestamp
* reason/note where applicable
* related object references where helpful

## Avoid

* embedding entire huge documents everywhere
* including secrets
* coupling payload to specific frontend components
* relying on consumer DB lookups for absolutely everything

---

# 22. Correlation and Causation

# 22.1 Correlation ID

Used to connect all events arising from a single user request or workflow transaction.

Example:

* approve application request
* resulting membership record creation
* resulting access-status change
* resulting notification creation

# 22.2 Causation ID

Used to connect an event to the specific prior command or event that caused it.

This becomes valuable for:

* debugging
* audit reconstruction
* complex workflow analysis

---

# 23. Event Versioning

Event payloads should include version metadata.

Recommended:

* stable `event_type`
* integer `version`

When event shape changes incompatibly, version it rather than silently changing semantics.

---

# 24. Event-to-Audit Relationship

Important domain events should usually produce audit entries, especially for:

* approvals/rejections
* status changes
* proposal transitions
* vote open/close/certify/void
* outcome creation
* authoritative draft publication
* moderation actions
* admin overrides

However:

* not every noisy event must necessarily produce a first-class visible audit record
* some event streams may be higher-volume than audit views need

---

# 25. MVP-Critical Events

For the first credible release, the most important events to emit are:

* `auth.user.registered`
* `membership.application.submitted`
* `membership.application.more-info-requested`
* `membership.application.approved`
* `membership.application.rejected`
* `membership.status.changed`
* `governance.proposal.submitted`
* `governance.proposal.returned-for-revision`
* `governance.proposal.opened-for-discussion`
* `governance.proposal.marked-ready-for-vote`
* `voting.window.opened`
* `voting.ballot.cast`
* `voting.window.closed`
* `voting.tally.computed`
* `outcome.proposal.adopted`
* `outcome.proposal.rejected`
* `draft.authoritative-state.published-current`
* `moderation.report.created`
* `moderation.action.user-restricted`
* `admin.workflow.override-applied`

These events define the platform’s institutional heartbeat.

---

# 26. Risks to Avoid

## 26.1 Emitting only low-level technical events

That would make the event model hard to reason about product-wise.

## 26.2 Hiding important business meaning inside database updates only

This would weaken traceability and integration.

## 26.3 Making events too chatty too early

Not every keystroke or trivial field edit needs a first-class business event.

## 26.4 Using events as permission source-of-truth

Permissions should still be derived from current authoritative state, not inferred solely from past events.

## 26.5 Letting event naming drift

Inconsistent event naming quickly becomes hard to maintain.

---

# 27. Summary

The Ardtire Society Civic Digital Governance Platform should use a domain-event model in which meaningful institutional changes emit explicit, immutable business events.

These events should power:

* notifications,
* audit and activity logging,
* dashboard projections,
* archive/timeline generation,
* search indexing,
* and future workflow integrations.

The central rule is:

**if a change matters to legitimacy, participation, or institutional memory, it should probably emit a meaningful event.**
