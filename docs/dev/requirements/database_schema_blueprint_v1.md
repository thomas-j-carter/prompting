## `DATABASE_SCHEMA_BLUEPRINT_V1.MD`

# database_schema_blueprint_v1.md

# Ardtire Society Civic Digital Governance Platform
## Database Schema Blueprint v1

## Document Status

- Version: v1
- Purpose: define the recommended relational schema blueprint for the platform
- Scope: PostgreSQL-oriented table groups, core columns, relationships, constraints, indexing strategy, and storage conventions
- Audience: database designers, backend engineers, architects, and QA

---

# 1. Purpose of This Document

This document defines the recommended database schema blueprint for the Ardtire Society Civic Digital Governance Platform.

Its purpose is to translate the domain model and entity inventory into a practical relational design direction suitable for PostgreSQL.

This is not yet a final migration file or ORM schema. It is the structural blueprint that should guide:

- relational modeling,
- schema organization,
- key constraints,
- foreign key design,
- indexing,
- auditability,
- and future migration planning.

---

# 2. Database Design Goals

The database should:

1. preserve institutional history rather than overwrite it destructively;
2. model workflow state explicitly;
3. support clear foreign-key relationships among major civic objects;
4. separate current-state tables from historical/event tables where useful;
5. remain readable and maintainable for a serious monorepo backend;
6. support strong query performance for dashboards, list views, detail views, and operator queues.

---

# 3. Storage Technology Assumption

Recommended primary database:
- PostgreSQL

Recommended design approach:
- relational schema for core institutional data
- selective JSONB for flexible snapshots, payloads, or less-structured extensions
- explicit foreign keys for major relationships
- append-style history tables for state transitions and audit events

---

# 4. Schema Organization Recommendation

A good organizational model is to use logical PostgreSQL schemas to separate bounded contexts.

Recommended schemas:

- `identity`
- `membership`
- `governance`
- `voting`
- `drafting`
- `publication`
- `moderation`
- `audit`
- `notifications`
- `reference`
- `admin` 
- `readmodel`

This is recommended for clarity at scale.

If the team prefers a single application schema for simplicity, table prefixes should still preserve conceptual grouping.

---

# 5. Common Table Conventions

# 5.1 Primary keys

Recommended:
- UUIDs or equivalent opaque IDs

## Reasons
- globally unique
- safe for distributed/event-driven expansion
- easier object references across domains

# 5.2 Common lifecycle columns

Most major tables should include:
- `id`
- `created_at`
- `updated_at`

Where relevant:
- `archived_at`
- `deleted_at` only if soft-delete is needed

# 5.3 Actor/ownership columns

Where meaningful:
- `created_by_user_id`
- `updated_by_user_id`
- `actor_user_id`
- `author_user_id`

# 5.4 State columns

State-bearing objects should use explicit state columns such as:
- `application_state`
- `proposal_state`
- `vote_window_state`
- `outcome_type`
- `publication_state`

Prefer controlled string enums or lookup-backed values over ambiguous booleans.

---

# 6. Data-Type Recommendations

## Recommended defaults

- `uuid` for primary keys
- `text` or constrained varchar for human strings
- `timestamptz` for timestamps
- `jsonb` for snapshots / flexible payloads
- `boolean` for simple yes/no flags only
- `integer` for ordering, sequence numbers, revision numbers
- `citext` optionally for case-insensitive emails/usernames if desired

## Avoid overusing

- free-form JSONB in place of core relational structure
- nullable columns that actually encode business state ambiguity
- booleans where a state machine exists

---

# 7. Reference / Lookup Strategy

## 7.1 Recommendation

For many state-like values, two viable approaches exist:

### Approach A: application enums / constrained strings
Good for simpler monoliths.

### Approach B: reference tables
Useful when values need:
- descriptions
- admin visibility
- future versioning

Recommended compromise:
- use constrained strings for core states in early versions
- use reference tables for categories, classifications, visibility scopes, and rule references where flexibility matters more

---

# 8. Identity Schema Blueprint

# 8.1 `identity.users`

## Purpose
Core user identity table.

## Suggested columns

- `id`
- `username`
- `email`
- `display_name`
- `formal_name_optional`
- `bio_optional`
- `access_status`
- `is_email_verified`
- `is_active`
- `created_at`
- `updated_at`
- `last_login_at_optional`

## Constraints
- unique on `username`
- unique on `email`

## Indexes
- unique index on username
- unique index on email
- index on access_status
- index on created_at

---

# 8.2 `identity.user_role_assignments`

## Purpose
Stores elevated role assignments.

## Suggested columns

- `id`
- `user_id`
- `role_type`
- `is_active`
- `assigned_by_user_id`
- `assigned_reason_optional`
- `assigned_at`
- `revoked_at_optional`

## Constraints
- FK `user_id -> identity.users.id`
- FK `assigned_by_user_id -> identity.users.id`
- unique partial constraint recommended for one active assignment of same role per user

## Indexes
- index on `user_id`
- index on `role_type`
- index on `(user_id, is_active)`

---

# 8.3 `identity.user_sessions` optional / depending auth system

## Purpose
Stores session records if handled application-side.

## Suggested columns

- `id`
- `user_id`
- `session_token_hash_or_reference`
- `expires_at`
- `revoked_at_optional`
- `created_at`
- `last_seen_at_optional`

## Indexes
- index on `user_id`
- unique on session token reference if stored
- index on `expires_at`

---

# 8.4 `identity.user_preferences`

## Purpose
Stores user-specific preferences.

## Suggested columns

- `id`
- `user_id`
- `timezone_optional`
- `preferences_jsonb`
- `created_at`
- `updated_at`

---

# 9. Membership Schema Blueprint

# 9.1 `membership.applications`

## Purpose
Stores membership application workflow objects.

## Suggested columns

- `id`
- `applicant_user_id`
- `application_state`
- `current_reviewer_user_id_optional`
- `current_payload_jsonb`
- `started_at`
- `submitted_at_optional`
- `decision_at_optional`
- `withdrawn_at_optional`
- `created_at`
- `updated_at`

## Constraints
- FK `applicant_user_id -> identity.users.id`
- FK `current_reviewer_user_id -> identity.users.id`

## Recommended unique constraint
At minimum consider restricting multiple simultaneous active applications per applicant, such as:
- one non-terminal application per user

## Indexes
- index on `applicant_user_id`
- index on `application_state`
- index on `current_reviewer_user_id`
- index on `submitted_at`

---

# 9.2 `membership.application_revisions` optional but recommended

## Purpose
Stores version history of application content.

## Suggested columns

- `id`
- `application_id`
- `revision_number`
- `payload_snapshot_jsonb`
- `created_by_user_id`
- `created_at`
- `is_current`

## Constraints
- FK `application_id -> membership.applications.id`

## Indexes
- unique on `(application_id, revision_number)`
- index on `(application_id, is_current)`

---

# 9.3 `membership.decisions`

## Purpose
Stores explicit decision events.

## Suggested columns

- `id`
- `application_id`
- `decision_type`
- `decided_by_user_id`
- `decision_reason_optional`
- `decision_note_optional`
- `rule_reference_id_optional`
- `decided_at`

## Constraints
- FK `application_id -> membership.applications.id`
- FK `decided_by_user_id -> identity.users.id`

## Indexes
- index on `application_id`
- index on `decision_type`
- index on `decided_at`

---

# 9.4 `membership.records`

## Purpose
Stores durable membership standing.

## Suggested columns

- `id`
- `user_id`
- `membership_status`
- `admitted_at_optional`
- `suspended_at_optional`
- `restricted_at_optional`
- `terminated_at_optional`
- `status_reason_optional`
- `created_at`
- `updated_at`

## Constraints
- FK `user_id -> identity.users.id`
- unique on `user_id` if exactly one current record per user is desired

## Indexes
- index on `membership_status`
- index on `admitted_at`

---

# 9.5 `membership.status_history`

## Purpose
Append-only membership standing history.

## Suggested columns

- `id`
- `membership_record_id`
- `previous_status`
- `new_status`
- `changed_by_user_id`
- `change_reason_optional`
- `changed_at`

## Constraints
- FK `membership_record_id -> membership.records.id`
- FK `changed_by_user_id -> identity.users.id`

## Indexes
- index on `membership_record_id`
- index on `changed_at`

---

# 10. Governance Schema Blueprint

# 10.1 `governance.proposals`

## Purpose
Core proposal table.

## Suggested columns

- `id`
- `proposal_slug_or_number_optional`
- `title`
- `summary`
- `rationale_optional`
- `proposal_state`
- `category_key_optional`
- `author_user_id`
- `submitting_user_id_optional`
- `current_revision_id_optional`
- `discussion_thread_id_optional`
- `current_vote_window_id_optional`
- `current_outcome_id_optional`
- `parent_proposal_id_optional`
- `superseded_by_proposal_id_optional`
- `submitted_at_optional`
- `resolved_at_optional`
- `withdrawn_at_optional`
- `created_at`
- `updated_at`

## Constraints
- FK `author_user_id -> identity.users.id`
- self-referencing FK for parent/superseded links

## Indexes
- index on `proposal_state`
- index on `author_user_id`
- index on `submitted_at`
- index on `updated_at`
- optional unique on proposal slug/number if used

---

# 10.2 `governance.proposal_revisions`

## Purpose
Stores proposal text versions.

## Suggested columns

- `id`
- `proposal_id`
- `revision_number`
- `revision_state`
- `title_snapshot`
- `summary_snapshot`
- `rationale_snapshot_optional`
- `body_text_or_document_jsonb`
- `revision_note_optional`
- `created_by_user_id`
- `accepted_as_current_at_optional`
- `archived_at_optional`
- `is_current`
- `created_at`

## Constraints
- FK `proposal_id -> governance.proposals.id`
- FK `created_by_user_id -> identity.users.id`

## Indexes
- unique on `(proposal_id, revision_number)`
- unique partial index on one current revision per proposal
- index on `(proposal_id, is_current)`

---

# 10.3 `governance.proposal_state_transitions`

## Purpose
Append-only lifecycle history.

## Suggested columns

- `id`
- `proposal_id`
- `previous_state`
- `new_state`
- `transitioned_by_user_id`
- `transition_reason_optional`
- `rule_reference_id_optional`
- `transitioned_at`

## Constraints
- FK `proposal_id -> governance.proposals.id`
- FK `transitioned_by_user_id -> identity.users.id`

## Indexes
- index on `proposal_id`
- index on `new_state`
- index on `transitioned_at`

---

# 10.4 `governance.proposal_relationships`

## Purpose
Stores cross-proposal links.

## Suggested columns

- `id`
- `from_proposal_id`
- `to_proposal_id`
- `relationship_type`
- `note_optional`
- `created_by_user_id_optional`
- `created_at`

## Constraints
- FK to `governance.proposals` on both proposal columns

## Indexes
- index on `from_proposal_id`
- index on `to_proposal_id`
- index on `relationship_type`

---

# 10.5 `governance.discussion_threads`

## Purpose
Discussion container for proposal discourse.

## Suggested columns

- `id`
- `related_object_type`
- `related_object_id`
- `discussion_state`
- `opened_at_optional`
- `locked_at_optional`
- `archived_at_optional`
- `created_at`
- `updated_at`

## Indexes
- index on `(related_object_type, related_object_id)`
- index on `discussion_state`

---

# 10.6 `governance.comments`

## Purpose
Comment records.

## Suggested columns

- `id`
- `thread_id`
- `author_user_id`
- `parent_comment_id_optional`
- `body`
- `comment_state`
- `is_edited`
- `created_at`
- `updated_at`
- `hidden_at_optional`
- `removed_at_optional`

## Constraints
- FK `thread_id -> governance.discussion_threads.id`
- FK `author_user_id -> identity.users.id`
- self FK `parent_comment_id -> governance.comments.id`

## Indexes
- index on `thread_id`
- index on `author_user_id`
- index on `parent_comment_id`
- index on `created_at`

---

# 10.7 `governance.comment_edit_history` optional

## Purpose
Preserves edited text versions.

## Suggested columns

- `id`
- `comment_id`
- `prior_body`
- `edited_by_user_id`
- `edited_at`

---

# 10.8 `governance.proposal_watchers`

## Purpose
Tracks proposal follows/subscriptions.

## Suggested columns

- `id`
- `proposal_id`
- `user_id`
- `created_at`

## Constraints
- unique on `(proposal_id, user_id)`

---

# 11. Voting Schema Blueprint

# 11.1 `voting.vote_windows`

## Purpose
Represents a formal vote instance.

## Suggested columns

- `id`
- `proposal_id`
- `vote_window_state`
- `opens_at`
- `closes_at`
- `opened_by_user_id_optional`
- `closed_by_user_id_optional`
- `certified_by_user_id_optional`
- `voided_by_user_id_optional`
- `void_reason_optional`
- `rule_reference_id_optional`
- `created_at`
- `updated_at`

## Constraints
- FK `proposal_id -> governance.proposals.id`

## Indexes
- index on `proposal_id`
- index on `vote_window_state`
- index on `opens_at`
- index on `closes_at`

---

# 11.2 `voting.eligibility_snapshots`

## Purpose
Preserves who/what defined the eligible electorate.

## Suggested columns

- `id`
- `vote_window_id`
- `eligibility_basis_type`
- `snapshot_payload_jsonb`
- `created_at`

## Constraints
- FK `vote_window_id -> voting.vote_windows.id`

---

# 11.3 `voting.ballots`

## Purpose
Stores effective ballot records.

## Suggested columns

- `id`
- `vote_window_id`
- `voter_user_id`
- `ballot_state`
- `choice_value`
- `choice_payload_optional_jsonb`
- `cast_at_optional`
- `updated_at_optional`
- `locked_at_optional`
- `invalidated_at_optional`
- `invalidation_reason_optional`
- `version_number_optional`
- `created_at`

## Constraints
- FK `vote_window_id -> voting.vote_windows.id`
- FK `voter_user_id -> identity.users.id`

## Recommended uniqueness
- unique on `(vote_window_id, voter_user_id)` if ballot update mutates same row
or
- unique partial on effective active ballot depending design

## Indexes
- index on `vote_window_id`
- index on `voter_user_id`
- index on `ballot_state`

---

# 11.4 `voting.ballot_history` recommended if ballot changes allowed

## Purpose
Append-only record of ballot edits.

## Suggested columns

- `id`
- `ballot_id`
- `prior_choice_value_optional`
- `new_choice_value`
- `changed_at`
- `changed_by_user_id_optional`

---

# 11.5 `voting.tallies`

## Purpose
Stores computed tally results.

## Suggested columns

- `id`
- `vote_window_id`
- `total_eligible_count_optional`
- `total_cast_count`
- `total_valid_count`
- `total_invalid_count`
- `result_breakdown_jsonb`
- `computed_at`
- `computed_by_version_optional`

## Constraints
- FK `vote_window_id -> voting.vote_windows.id`
- unique on `vote_window_id` if only one current tally row is desired

---

# 11.6 `voting.proposal_outcomes`

## Purpose
Stores formal result of a proposal.

## Suggested columns

- `id`
- `proposal_id`
- `vote_window_id_optional`
- `outcome_type`
- `outcome_summary_optional`
- `outcome_reason_optional`
- `rule_reference_id_optional`
- `decided_or_certified_by_user_id_optional`
- `outcome_at`
- `created_at`

## Constraints
- FK `proposal_id -> governance.proposals.id`
- FK `vote_window_id -> voting.vote_windows.id`

## Indexes
- index on `proposal_id`
- index on `outcome_type`
- index on `outcome_at`

---

# 11.7 `voting.outcome_certifications` optional but recommended

## Purpose
Explicit certification record.

## Suggested columns

- `id`
- `proposal_outcome_id`
- `certified_by_user_id`
- `certification_note_optional`
- `certified_at`

---

# 12. Drafting Schema Blueprint

# 12.1 `drafting.authoritative_draft_states`

## Purpose
Stores authoritative draft snapshots.

## Suggested columns

- `id`
- `version_label_or_number`
- `title_optional`
- `body_text_or_document_jsonb`
- `draft_state`
- `based_on_outcome_id_optional`
- `supersedes_draft_state_id_optional`
- `published_as_current_at_optional`
- `superseded_at_optional`
- `created_by_user_id_optional`
- `created_at`
- `updated_at`

## Constraints
- FK `based_on_outcome_id -> voting.proposal_outcomes.id`
- self FK `supersedes_draft_state_id -> drafting.authoritative_draft_states.id`

## Recommended uniqueness
- one current published authoritative state at a time, enforceable via partial unique index depending state model

## Indexes
- index on `draft_state`
- index on `published_as_current_at_optional`

---

# 12.2 `drafting.authoritative_draft_sections` optional

## Purpose
Section-level representation.

## Suggested columns

- `id`
- `authoritative_draft_state_id`
- `section_key`
- `section_title`
- `section_body`
- `ordering_index`
- `created_at`
- `updated_at`

## Constraints
- FK `authoritative_draft_state_id -> drafting.authoritative_draft_states.id`

## Indexes
- index on `authoritative_draft_state_id`
- unique on `(authoritative_draft_state_id, section_key)`

---

# 13. Publication Schema Blueprint

# 13.1 `publication.items`

## Purpose
Stores official/publication objects.

## Suggested columns

- `id`
- `publication_type`
- `title`
- `slug`
- `summary_optional`
- `body`
- `publication_state`
- `visibility_scope`
- `author_or_editor_user_id_optional`
- `published_at_optional`
- `archived_at_optional`
- `created_at`
- `updated_at`

## Constraints
- unique on `slug`

## Indexes
- unique index on slug
- index on `publication_state`
- index on `publication_type`
- index on `published_at`

---

# 13.2 `publication.revisions`

## Purpose
Stores publication edit history.

## Suggested columns

- `id`
- `publication_item_id`
- `revision_number`
- `title_snapshot`
- `body_snapshot`
- `changed_by_user_id`
- `created_at`
- `is_current`

## Constraints
- FK `publication_item_id -> publication.items.id`

## Indexes
- unique on `(publication_item_id, revision_number)`
- index on `(publication_item_id, is_current)`

---

# 13.3 `publication.pages` optional

## Purpose
Public site structured pages.

## Suggested columns

- `id`
- `page_key`
- `title`
- `slug`
- `body`
- `page_state`
- `visibility_scope`
- `created_at`
- `updated_at`

## Constraints
- unique on `page_key`
- unique on `slug`

---

# 14. Moderation Schema Blueprint

# 14.1 `moderation.reports`

## Purpose
Report intake.

## Suggested columns

- `id`
- `report_state`
- `reported_by_user_id_optional`
- `target_object_type`
- `target_object_id`
- `report_reason_type`
- `report_note_optional`
- `assigned_moderator_user_id_optional`
- `created_at`
- `updated_at`
- `resolved_at_optional`

## Constraints
- FK reporter/assignee to `identity.users.id`

## Indexes
- index on `report_state`
- index on `assigned_moderator_user_id_optional`
- index on `(target_object_type, target_object_id)`

---

# 14.2 `moderation.actions`

## Purpose
Concrete moderation action log.

## Suggested columns

- `id`
- `moderation_report_id_optional`
- `target_object_type`
- `target_object_id`
- `action_type`
- `reason_note_optional`
- `taken_by_user_id`
- `taken_at`

## Constraints
- FK `moderation_report_id_optional -> moderation.reports.id`
- FK `taken_by_user_id -> identity.users.id`

## Indexes
- index on `moderation_report_id_optional`
- index on `(target_object_type, target_object_id)`
- index on `action_type`

---

# 14.3 `moderation.participation_restrictions`

## Purpose
Stores user restrictions.

## Suggested columns

- `id`
- `user_id`
- `restriction_type`
- `scope`
- `reason_optional`
- `starts_at`
- `ends_at_optional`
- `imposed_by_user_id`
- `created_at`

## Constraints
- FK `user_id -> identity.users.id`
- FK `imposed_by_user_id -> identity.users.id`

## Indexes
- index on `user_id`
- index on `starts_at`
- index on `ends_at_optional`

---

# 15. Audit Schema Blueprint

# 15.1 `audit.events`

## Purpose
Durable audit record storage.

## Suggested columns

- `id`
- `event_type`
- `actor_user_id_optional`
- `target_object_type`
- `target_object_id`
- `previous_state_optional`
- `new_state_optional`
- `reason_optional`
- `metadata_jsonb_optional`
- `occurred_at`

## Constraints
- FK `actor_user_id_optional -> identity.users.id`

## Indexes
- index on `event_type`
- index on `(target_object_type, target_object_id)`
- index on `actor_user_id_optional`
- index on `occurred_at`

---

# 15.2 `audit.outbox_events` recommended

## Purpose
Transactional outbox for domain events.

## Suggested columns

- `id`
- `event_type`
- `aggregate_type`
- `aggregate_id`
- `payload_jsonb`
- `occurred_at`
- `published_at_optional`
- `delivery_attempts`
- `last_error_optional`

## Indexes
- index on `published_at_optional`
- index on `aggregate_type, aggregate_id`
- index on `occurred_at`

---

# 16. Notifications Schema Blueprint

# 16.1 `notifications.items`

## Purpose
User-facing notifications.

## Suggested columns

- `id`
- `recipient_user_id`
- `notification_type`
- `title`
- `body_or_summary`
- `related_object_type_optional`
- `related_object_id_optional`
- `delivery_state`
- `read_at_optional`
- `created_at`

## Constraints
- FK `recipient_user_id -> identity.users.id`

## Indexes
- index on `recipient_user_id`
- index on `read_at_optional`
- index on `created_at`
- index on `delivery_state`

---

# 16.2 `notifications.preferences`

## Purpose
User notification preferences.

## Suggested columns

- `id`
- `user_id`
- `preference_key`
- `enabled`
- `channel_type_optional`
- `created_at`
- `updated_at`

## Constraints
- FK `user_id -> identity.users.id`
- unique on `(user_id, preference_key, channel_type_optional)` as appropriate

---

# 17. Reference Schema Blueprint

# 17.1 `reference.rule_references`

## Purpose
Stores versioned rule references.

## Suggested columns

- `id`
- `rule_type`
- `rule_key`
- `version_label`
- `summary_optional`
- `definition_jsonb_or_text`
- `effective_from_optional`
- `effective_to_optional`
- `created_at`

## Indexes
- index on `rule_type`
- index on `rule_key`
- index on `effective_from_optional`

---

# 17.2 `reference.categories`

## Purpose
Shared classification store.

## Suggested columns

- `id`
- `domain_type`
- `key`
- `label`
- `description_optional`
- `created_at`

## Constraints
- unique on `(domain_type, key)`

---

# 17.3 `reference.visibility_scopes` optional

## Purpose
Canonical visibility scope values.

## Suggested columns

- `id`
- `key`
- `label`
- `description_optional`

---

# 18. Relationship Summary

The most important foreign-key relationships are:

- `membership.applications.applicant_user_id -> identity.users.id`
- `membership.records.user_id -> identity.users.id`
- `governance.proposals.author_user_id -> identity.users.id`
- `governance.proposal_revisions.proposal_id -> governance.proposals.id`
- `governance.proposal_state_transitions.proposal_id -> governance.proposals.id`
- `governance.comments.thread_id -> governance.discussion_threads.id`
- `voting.vote_windows.proposal_id -> governance.proposals.id`
- `voting.ballots.vote_window_id -> voting.vote_windows.id`
- `voting.ballots.voter_user_id -> identity.users.id`
- `voting.proposal_outcomes.proposal_id -> governance.proposals.id`
- `drafting.authoritative_draft_states.based_on_outcome_id -> voting.proposal_outcomes.id`
- `publication.revisions.publication_item_id -> publication.items.id`
- `moderation.actions.moderation_report_id -> moderation.reports.id`
- `notifications.items.recipient_user_id -> identity.users.id`

---

# 19. Indexing Strategy

# 19.1 List-view indexes

Prioritize indexes supporting:
- queue views
- dashboard views
- active lists
- status filters
- created/updated recency

Examples:
- applications by state and submitted date
- proposals by state and updated date
- vote windows by state and open/close date
- notifications by recipient and unread state
- moderation reports by state and assigned moderator

# 19.2 Detail-view indexes

Ensure efficient lookup by:
- primary key
- slug where used
- stable object relationships

# 19.3 Search support

For richer search later, consider:
- PostgreSQL full-text indexes on proposal title/summary/body
- publication content search indexes
- archive record search indexes

This can begin later if not day-one critical.

---

# 20. History Preservation Strategy

The schema should preserve history through append-style tables such as:

- `membership.status_history`
- `governance.proposal_state_transitions`
- `governance.proposal_revisions`
- `voting.ballot_history`
- `audit.events`
- `publication.revisions`

This is preferable to destructive overwrite where legitimacy or institutional memory matters.

---

# 21. Soft Delete vs Archive Guidance

## Recommended default

Do not casually soft-delete important civic objects.
Prefer explicit archive/state transitions.

### Good candidates for archive/state handling
- proposals
- revisions
- draft states
- publications
- discussions

### Good candidates for controlled soft deletion or removal semantics
- comments, if policy allows hidden/removed states instead of hard delete
- user sessions
- ephemeral notifications if retention policy permits

---

# 22. Consistency / Constraint Recommendations

The schema should enforce important invariants where practical.

## Strong recommended invariants

- unique user email
- unique username
- one active role assignment per user/role combination
- one non-terminal active membership application per user if policy requires
- one current proposal revision per proposal
- one effective ballot per vote window per user
- one current authoritative draft state at a time
- unique publication slug
- append-only audit events where policy allows

Some invariants may need partial unique indexes or application-level coordination.

---

# 23. Row-Level Security / Access Control Considerations

If using PostgreSQL row-level security later, good candidate tables include:

- `identity.users` limited self-access plus admin/operator rules
- `membership.applications` self-access for applicant and restricted operator access
- `governance.proposals` member visibility rules
- `governance.comments` member visibility plus moderation constraints
- `voting.ballots` strict per-voter privacy rules where needed
- `notifications.items` recipient-only visibility
- `audit.events` role-limited visibility

Even if RLS is not used immediately, the schema should be compatible with later policy layering.

---

# 24. Read-Model / Projection Tables Later

A later phase may introduce denormalized read-model tables such as:

- `readmodel.user_dashboard_summaries`
- `readmodel.membership_review_queue`
- `readmodel.proposal_activity_summary`
- `readmodel.active_votes_summary`
- `readmodel.archive_timeline_entries`
- `readmodel.admin_dashboard_summary`

These should be considered derivative, not primary source-of-truth tables.

---

# 25. Migration Strategy Recommendations

## Start with normalized source-of-truth tables first

Implement core authoritative tables before derived read models.

## Add history tables early

Do not defer transition/history tables too long, because retrofitting them after live workflow starts is painful.

## Prefer additive migrations

Especially for event payloads, workflow states, and audit structures.

## Keep state names stable

Changing institutional state semantics later is expensive.

---

# 26. MVP-Critical Tables

For the earliest credible release, the highest-priority tables are:

- `identity.users`
- `identity.user_role_assignments`
- `membership.applications`
- `membership.decisions`
- `membership.records`
- `governance.proposals`
- `governance.proposal_revisions`
- `governance.proposal_state_transitions`
- `governance.discussion_threads`
- `governance.comments`
- `voting.vote_windows`
- `voting.ballots`
- `voting.tallies`
- `voting.proposal_outcomes`
- `drafting.authoritative_draft_states`
- `publication.items`
- `moderation.reports`
- `moderation.actions`
- `audit.events`
- `audit.outbox_events`
- `notifications.items`

These tables define the minimum serious institutional core.

---

# 27. Risks to Avoid

## 27.1 Over-normalizing everything too early
This can make the early system hard to move through pragmatically.

## 27.2 Under-modeling history
This is much more dangerous for this product than a little extra structure.

## 27.3 Collapsing workflow state into generic content tables
Governance objects deserve first-class schema support.

## 27.4 Treating authoritative draft as just another publication row
This weakens canonical drafting clarity.

## 27.5 Ignoring index needs for operator queues
Reviewer/admin performance matters.

---

# 28. Summary

The database schema for the Ardtire Society Civic Digital Governance Platform should be a PostgreSQL-centered relational design organized around the platform’s real institutional domains:

- identity,
- membership,
- governance,
- voting,
- authoritative drafting,
- publication,
- moderation,
- audit,
- notifications,
- and reference data.

The key design rule is:

**preserve explicit state, preserve history, preserve relationships, and preserve the distinction between working governance process and official institutional record.**
