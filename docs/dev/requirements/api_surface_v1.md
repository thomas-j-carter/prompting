## `API_SURFACE_V1.MD`

# api_surface_v1.md

# Ardtire Society Civic Digital Governance Platform
## API Surface v1

## Document Status

- Version: v1
- Purpose: define the recommended API surface for the platform
- Scope: resource groups, endpoint families, request/response conventions, authorization expectations, and API design rules
- Audience: backend engineers, frontend engineers, API designers, QA, architects, and product planners

---

# 1. Purpose of This Document

This document defines the recommended API surface for the Ardtire Society Civic Digital Governance Platform.

Its purpose is to translate the domain model, entity inventory, permissions model, and workflow sequences into a practical API blueprint.

This is not a final OpenAPI contract. It is the conceptual API plan that should guide later endpoint design and formal specification.

It should answer:

- what major API areas exist;
- what resources and actions should be exposed;
- how workflow-driven actions should be represented;
- what conventions should be used for filtering, pagination, errors, and authorization;
- and where the platform should prefer command-style actions over generic CRUD.

---

# 2. API Design Goals

The API should:

1. reflect real domain meaning rather than exposing only database tables;
2. support explicit civic workflows, not just generic object mutation;
3. make state transitions deliberate and auditable;
4. separate public, authenticated, member, operator, and admin capabilities cleanly;
5. support strong frontend ergonomics for dashboards, lists, detail views, and action flows;
6. be evolvable into a formal OpenAPI contract without conceptual rewrite.

---

# 3. API Design Principles

## 3.1 Resources should reflect business language

Prefer:
- `/membership/applications`
- `/governance/proposals`
- `/voting/windows`

over vague or overly generic structures.

## 3.2 Commands should be explicit where workflow matters

When an action changes institutional state, a command-style endpoint is often better than generic PATCH.

Examples:
- approve membership application
- request more information
- open voting window
- certify outcome
- publish authoritative draft

## 3.3 Read and write concerns should be separated where useful

The API should distinguish:
- query endpoints optimized for UI views,
- command endpoints optimized for controlled state transitions.

## 3.4 State transitions should not be hidden inside arbitrary updates

Do not rely only on:
- `PATCH /proposal/:id { state: "ReadyForVote" }`

Prefer explicit workflow actions where legitimacy matters.

## 3.5 Authorization should be enforced server-side even if hidden in UI

The UI may hide unavailable actions, but the API is the actual enforcement boundary.

## 3.6 Response shapes should favor stable, typed, frontend-friendly structures

Each endpoint should return enough context for:
- status awareness,
- next-action rendering,
- and relationship navigation.

---

# 4. API Style Recommendations

## 4.1 Protocol style

Recommended default:
- JSON over HTTPS
- resource-oriented REST with explicit workflow action endpoints

## 4.2 Versioning

Recommended:
- `/api/v1/...`

This enables non-breaking expansion and later major-version evolution.

## 4.3 Recommended root namespace layout

```text
/api/v1
├── public
├── auth
├── account
├── membership
├── governance
├── voting
├── draft
├── publications
├── archive
├── moderation
├── admin
├── audit
└── notifications
````

## 4.4 Serialization format

Recommended:

* JSON request/response bodies
* ISO 8601 timestamps
* stable string enums for states
* opaque IDs or UUID-style IDs

---

# 5. Common Request / Response Conventions

# 5.1 Common response envelope recommendation

Two acceptable patterns exist:

## Option A: direct resource response

Useful for simpler REST ergonomics.

```json
{
  "id": "prop_123",
  "title": "Proposal Title",
  "state": "OpenForDiscussion"
}
```

## Option B: wrapped response

Useful for consistency and metadata.

```json
{
  "data": {
    "id": "prop_123",
    "title": "Proposal Title",
    "state": "OpenForDiscussion"
  },
  "meta": {
    "requestId": "req_abc"
  }
}
```

Recommended default:

* wrapped responses for list/query endpoints
* direct-or-lightly-wrapped responses for command endpoints

## 5.2 List endpoint structure

Recommended:

```json
{
  "data": [
    { "...": "..." }
  ],
  "meta": {
    "page": 1,
    "pageSize": 20,
    "total": 143,
    "hasNextPage": true
  }
}
```

## 5.3 Error response structure

Recommended:

```json
{
  "error": {
    "code": "FORBIDDEN",
    "message": "You do not have permission to perform this action.",
    "details": {
      "requiredRole": "Reviewer"
    }
  }
}
```

---

# 6. Cross-Cutting Query Conventions

# 6.1 Pagination

Recommended query params:

* `page`
* `pageSize`

Alternative cursor pagination may be used later for heavier feeds, but page-based pagination is fine for early admin/member views.

## 6.2 Filtering

Recommended query params:

* `status`
* `state`
* `category`
* `authorId`
* `reviewerId`
* `visibility`
* `from`
* `to`
* `q`

## 6.3 Sorting

Recommended query param:

* `sort`

Examples:

* `sort=createdAt:desc`
* `sort=updatedAt:asc`

## 6.4 Include / expand conventions

Recommended optional param:

* `include`

Examples:

* `include=revisions,discussion,outcome`
* `include=memberRecord`

Use carefully to avoid overly heavy endpoints.

---

# 7. Authentication and Authorization Model

## 7.1 Authentication expectation

Authenticated endpoints require session or token context.

Examples:

* session cookie for web app
* bearer token for internal service/API use if needed

## 7.2 Authorization expectation

Authorization should evaluate:

* user identity,
* access status,
* role assignments,
* object-level state,
* workflow guards.

## 7.3 Visibility scopes

API access should broadly align to:

* public
* authenticated
* member-only
* operator-only
* admin-only

---

# 8. Public API Surface

# 8.1 Purpose

Support public site content, public records, and participation entry.

## 8.2 Public endpoints

### Public site and pages

* `GET /api/v1/public/site/home`
* `GET /api/v1/public/site/about`
* `GET /api/v1/public/site/participation`
* `GET /api/v1/public/site/governance`

### Public publications

* `GET /api/v1/public/publications`
* `GET /api/v1/public/publications/{publicationId}`
* `GET /api/v1/public/publications/by-slug/{slug}`

### Public archive

* `GET /api/v1/public/archive`
* `GET /api/v1/public/archive/proposals`
* `GET /api/v1/public/archive/draft-states`
* `GET /api/v1/public/archive/{recordId}`

### Public participation metadata

* `GET /api/v1/public/participation-path`
* `GET /api/v1/public/membership-info`

## 8.3 Notes

These endpoints should never leak member-only workflow data unless policy explicitly says so.

---

# 9. Auth API Surface

# 9.1 Purpose

Support registration, login, logout, verification, and password recovery.

## 9.2 Auth endpoints

* `POST /api/v1/auth/register`
* `POST /api/v1/auth/login`
* `POST /api/v1/auth/logout`
* `POST /api/v1/auth/request-password-reset`
* `POST /api/v1/auth/reset-password`
* `POST /api/v1/auth/verify-email`
* `GET /api/v1/auth/session`

## 9.3 Example command intent

### Register

Creates a User in Registered state.

### Login

Creates an authenticated session.

### Session

Returns current auth context, such as:

* user ID
* access status
* roles
* membership summary
* permissions summary

---

# 10. Account API Surface

# 10.1 Purpose

Support self-service account viewing and editing.

## 10.2 Account endpoints

* `GET /api/v1/account/me`
* `PATCH /api/v1/account/me`
* `GET /api/v1/account/me/security`
* `POST /api/v1/account/me/change-password`
* `GET /api/v1/account/me/status`
* `GET /api/v1/account/me/dashboard`
* `GET /api/v1/account/me/activity`

## 10.3 Recommended response data

The account dashboard endpoint should likely return:

* current status
* role badges
* application summary
* member summary
* active proposals
* open votes
* notifications summary
* next recommended actions

---

# 11. Membership API Surface

# 11.1 Purpose

Support membership application lifecycle and review workflows.

## 11.2 Self-service membership endpoints

* `GET /api/v1/membership/overview`
* `GET /api/v1/membership/my-application`
* `POST /api/v1/membership/applications`
* `GET /api/v1/membership/applications/{applicationId}`
* `PATCH /api/v1/membership/applications/{applicationId}`
* `POST /api/v1/membership/applications/{applicationId}/submit`
* `POST /api/v1/membership/applications/{applicationId}/withdraw`

## 11.3 Reviewer endpoints

* `GET /api/v1/membership/review/queue`
* `GET /api/v1/membership/review/applications/{applicationId}`
* `POST /api/v1/membership/review/applications/{applicationId}/take-review`
* `POST /api/v1/membership/review/applications/{applicationId}/request-more-info`
* `POST /api/v1/membership/review/applications/{applicationId}/approve`
* `POST /api/v1/membership/review/applications/{applicationId}/reject`

## 11.4 Member management endpoints

* `GET /api/v1/membership/members`
* `GET /api/v1/membership/members/{memberId}`
* `POST /api/v1/membership/members/{memberId}/restrict`
* `POST /api/v1/membership/members/{memberId}/suspend`
* `POST /api/v1/membership/members/{memberId}/reinstate`

## 11.5 Notes

Approval/rejection/request-more-info should be command endpoints, not raw field updates.

---

# 12. Governance API Surface

# 12.1 Purpose

Support proposal drafting, detail reading, revision management, discussion, and stateful governance operations.

## 12.2 Proposal query endpoints

* `GET /api/v1/governance/proposals`
* `GET /api/v1/governance/proposals/{proposalId}`
* `GET /api/v1/governance/proposals/{proposalId}/history`
* `GET /api/v1/governance/proposals/{proposalId}/revisions`
* `GET /api/v1/governance/proposals/{proposalId}/discussion`
* `GET /api/v1/governance/proposals/{proposalId}/transitions`
* `GET /api/v1/governance/my-proposals`

## 12.3 Proposal creation and editing endpoints

* `POST /api/v1/governance/proposals`
* `PATCH /api/v1/governance/proposals/{proposalId}`
* `POST /api/v1/governance/proposals/{proposalId}/submit`
* `POST /api/v1/governance/proposals/{proposalId}/withdraw`

## 12.4 Proposal revision endpoints

* `POST /api/v1/governance/proposals/{proposalId}/revisions`
* `GET /api/v1/governance/proposals/{proposalId}/revisions/{revisionId}`
* `POST /api/v1/governance/proposals/{proposalId}/revisions/{revisionId}/submit`
* `POST /api/v1/governance/proposals/{proposalId}/revisions/{revisionId}/accept-as-current`

## 12.5 Governance workflow action endpoints

* `POST /api/v1/governance/proposals/{proposalId}/take-review`
* `POST /api/v1/governance/proposals/{proposalId}/return-for-revision`
* `POST /api/v1/governance/proposals/{proposalId}/open-discussion`
* `POST /api/v1/governance/proposals/{proposalId}/mark-ready-for-vote`
* `POST /api/v1/governance/proposals/{proposalId}/supersede`

## 12.6 Discussion endpoints

* `GET /api/v1/governance/threads/{threadId}`
* `POST /api/v1/governance/threads/{threadId}/comments`
* `PATCH /api/v1/governance/comments/{commentId}`
* `POST /api/v1/governance/comments/{commentId}/reply`
* `POST /api/v1/governance/comments/{commentId}/report`

## 12.7 Discussion moderation-related governance endpoints

* `POST /api/v1/governance/threads/{threadId}/lock`
* `POST /api/v1/governance/threads/{threadId}/unlock`

---

# 13. Voting API Surface

# 13.1 Purpose

Support vote window management, eligibility context, ballot casting, result handling, and certification.

## 13.2 Vote query endpoints

* `GET /api/v1/voting/windows`
* `GET /api/v1/voting/windows/{voteWindowId}`
* `GET /api/v1/voting/windows/{voteWindowId}/ballots/me`
* `GET /api/v1/voting/windows/{voteWindowId}/results`
* `GET /api/v1/voting/my-active-votes`

## 13.3 Vote management endpoints

* `POST /api/v1/voting/windows`
* `POST /api/v1/voting/windows/{voteWindowId}/open`
* `POST /api/v1/voting/windows/{voteWindowId}/close`
* `POST /api/v1/voting/windows/{voteWindowId}/certify`
* `POST /api/v1/voting/windows/{voteWindowId}/void`

## 13.4 Ballot endpoints

* `POST /api/v1/voting/windows/{voteWindowId}/ballots`
* `PATCH /api/v1/voting/windows/{voteWindowId}/ballots/me`
* `GET /api/v1/voting/windows/{voteWindowId}/eligibility/me`

## 13.5 Outcome endpoints

* `GET /api/v1/voting/outcomes/{outcomeId}`
* `GET /api/v1/voting/proposals/{proposalId}/outcome`

## 13.6 Notes

Ballot updates should enforce vote-window and eligibility guards strictly.

---

# 14. Authoritative Draft API Surface

# 14.1 Purpose

Support reading the current authoritative draft state and managing controlled updates.

## 14.2 Read endpoints

* `GET /api/v1/draft/current`
* `GET /api/v1/draft/states`
* `GET /api/v1/draft/states/{draftStateId}`
* `GET /api/v1/draft/states/{draftStateId}/sections`

## 14.3 Write / publication endpoints

* `POST /api/v1/draft/states`
* `POST /api/v1/draft/states/{draftStateId}/publish-current`
* `POST /api/v1/draft/states/{draftStateId}/archive`
* `POST /api/v1/draft/from-outcome/{outcomeId}`

## 14.4 Notes

This resource family should remain conceptually distinct from publications and proposals.

---

# 15. Publications API Surface

# 15.1 Purpose

Support official/public publication workflows and public content maintenance.

## 15.2 Publication query endpoints

* `GET /api/v1/publications`
* `GET /api/v1/publications/{publicationId}`
* `GET /api/v1/publications/by-slug/{slug}`

## 15.3 Publication write endpoints

* `POST /api/v1/publications`
* `PATCH /api/v1/publications/{publicationId}`
* `POST /api/v1/publications/{publicationId}/submit-for-review`
* `POST /api/v1/publications/{publicationId}/publish`
* `POST /api/v1/publications/{publicationId}/unpublish`
* `POST /api/v1/publications/{publicationId}/archive`

## 15.4 Public page endpoints optional

* `GET /api/v1/publications/pages/{pageKey}`
* `PATCH /api/v1/publications/pages/{pageKey}`

---

# 16. Archive API Surface

# 16.1 Purpose

Support browsing historical institutional records.

## 16.2 Archive endpoints

* `GET /api/v1/archive`
* `GET /api/v1/archive/proposals`
* `GET /api/v1/archive/proposals/{proposalId}`
* `GET /api/v1/archive/draft-states`
* `GET /api/v1/archive/draft-states/{draftStateId}`
* `GET /api/v1/archive/timeline`
* `GET /api/v1/archive/search`

## 16.3 Notes

Archive endpoints should expose historical relationships clearly:

* outcome
* revisions
* supersession
* authoritative impact

---

# 17. Moderation API Surface

# 17.1 Purpose

Support report review and moderation action workflows.

## 17.2 Report endpoints

* `GET /api/v1/moderation/reports`
* `GET /api/v1/moderation/reports/{reportId}`
* `POST /api/v1/moderation/reports/{reportId}/take-review`
* `POST /api/v1/moderation/reports/{reportId}/dismiss`
* `POST /api/v1/moderation/reports/{reportId}/resolve`

## 17.3 Moderation action endpoints

* `POST /api/v1/moderation/comments/{commentId}/hide`
* `POST /api/v1/moderation/comments/{commentId}/remove`
* `POST /api/v1/moderation/threads/{threadId}/lock`
* `POST /api/v1/moderation/users/{userId}/restrict`
* `POST /api/v1/moderation/users/{userId}/lift-restriction`

## 17.4 Notes

Moderation APIs should always record reason-bearing actions.

---

# 18. Admin API Surface

# 18.1 Purpose

Support operational dashboards, user/role management, exceptional-case handling, and system-level actions.

## 18.2 Admin query endpoints

* `GET /api/v1/admin/dashboard`
* `GET /api/v1/admin/users`
* `GET /api/v1/admin/users/{userId}`
* `GET /api/v1/admin/roles`
* `GET /api/v1/admin/activity`
* `GET /api/v1/admin/settings`

## 18.3 Admin write/action endpoints

* `POST /api/v1/admin/users/{userId}/deactivate`
* `POST /api/v1/admin/users/{userId}/reactivate`
* `POST /api/v1/admin/users/{userId}/assign-role`
* `POST /api/v1/admin/users/{userId}/revoke-role`
* `POST /api/v1/admin/proposals/{proposalId}/override-state`
* `POST /api/v1/admin/voting/windows/{voteWindowId}/override`
* `PATCH /api/v1/admin/settings`

## 18.4 Notes

Admin overrides should be exceptional and always auditable.

---

# 19. Audit API Surface

# 19.1 Purpose

Expose institutional traceability for authorized users.

## 19.2 Endpoints

* `GET /api/v1/audit/events`
* `GET /api/v1/audit/events/{eventId}`
* `GET /api/v1/audit/objects/{objectType}/{objectId}`
* `GET /api/v1/audit/users/{userId}`

## 19.3 Notes

Full audit visibility may be admin-only or role-limited depending on object sensitivity.

---

# 20. Notifications API Surface

# 20.1 Purpose

Support user notification reading and preference management.

## 20.2 Endpoints

* `GET /api/v1/notifications`
* `GET /api/v1/notifications/unread-count`
* `POST /api/v1/notifications/{notificationId}/mark-read`
* `POST /api/v1/notifications/mark-all-read`
* `GET /api/v1/notifications/preferences`
* `PATCH /api/v1/notifications/preferences`

---

# 21. Dashboard / Aggregation Endpoints

# 21.1 Purpose

Support frontend pages that need aggregated, role-aware data.

## Recommended endpoints

* `GET /api/v1/account/me/dashboard`
* `GET /api/v1/membership/review/dashboard`
* `GET /api/v1/governance/dashboard`
* `GET /api/v1/admin/dashboard`

## Notes

These should be query endpoints optimized for frontend UX, not canonical write surfaces.

---

# 22. Search API Surface

# 22.1 Purpose

Support multi-domain object discovery.

## Recommended endpoints

* `GET /api/v1/search/public?q=...`
* `GET /api/v1/search/member?q=...`
* `GET /api/v1/search/operator?q=...`

## Recommended result object shape

Each result should include:

* objectType
* id
* title or label
* summary/snippet
* state/status
* visibility
* URL or route target

---

# 23. Command vs CRUD Guidance

The following actions should generally be command endpoints:

* submit membership application
* withdraw membership application
* approve / reject / request-more-info on application
* submit proposal
* return proposal for revision
* open discussion
* mark ready for vote
* open vote
* close vote
* certify result
* void vote
* publish current draft
* publish official item
* moderate content
* assign/revoke role
* admin override

The following can more safely use CRUD-style updates:

* edit own profile
* edit proposal draft content
* edit publication draft content
* notification preferences
* draft application content

---

# 24. Error Model Recommendations

## Common error codes

* `UNAUTHENTICATED`
* `FORBIDDEN`
* `NOT_FOUND`
* `VALIDATION_ERROR`
* `CONFLICT`
* `INVALID_STATE_TRANSITION`
* `ELIGIBILITY_FAILED`
* `VOTE_WINDOW_CLOSED`
* `ALREADY_SUBMITTED`
* `ALREADY_RESOLVED`
* `RATE_LIMITED`
* `INTERNAL_ERROR`

## Example invalid-state case

A member attempts to vote when the proposal is not in `VotingOpen`.

Response:

```json
{
  "error": {
    "code": "INVALID_STATE_TRANSITION",
    "message": "Voting is not currently open for this proposal.",
    "details": {
      "proposalState": "OpenForDiscussion",
      "requiredState": "VotingOpen"
    }
  }
}
```

---

# 25. Idempotency Recommendations

For sensitive command endpoints, consider idempotency support, especially for:

* vote casting
* application approval
* vote certification
* publication actions
* admin overrides

This may be implemented via:

* idempotency keys
* server-side command deduplication
* unique operation constraints

---

# 26. API Security Recommendations

The API should enforce at minimum:

* authenticated session validation
* CSRF/session protections where applicable
* server-side role and status checks
* object-level authorization
* input validation
* audit logging for sensitive actions
* rate limiting for auth and public endpoints

---

# 27. MVP-Critical Endpoint Families

For the earliest credible release, the highest-priority API families are:

1. auth
2. account
3. membership
4. governance proposals
5. governance discussion
6. voting
7. draft current state
8. notifications
9. admin dashboard and operator queues
10. audit object history

---

# 28. Summary

The API surface for the Ardtire Society Civic Digital Governance Platform should be a workflow-aware, domain-driven API organized around:

* public understanding,
* identity and account progression,
* membership lifecycle,
* proposal lifecycle,
* discussion,
* voting,
* outcomes,
* authoritative draft state,
* publication,
* moderation,
* administration,
* audit,
* and notifications.

The central API design rule is simple:

**when an action changes institutional state, the API should expose that action explicitly and audibly rather than hiding it inside vague generic mutation.**

