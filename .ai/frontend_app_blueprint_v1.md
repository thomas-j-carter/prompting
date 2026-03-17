## `frontend_app_blueprint_v1.md`

# frontend_app_blueprint_v1.md

# Ardtire Society Civic Digital Governance Platform
## Frontend App Blueprint v1

## Document Status

- Version: v1
- Purpose: define the recommended frontend application blueprint for the platform
- Scope: app structure, route groups, layout model, state strategy, frontend responsibilities, and UI architecture
- Audience: frontend engineers, product designers, full-stack engineers, architects, and QA

---

# 1. Purpose of This Document

This document defines the recommended frontend application blueprint for the Ardtire Society Civic Digital Governance Platform.

Its purpose is to translate the product, information architecture, permissions model, workflows, and API surface into a coherent frontend application plan.

This document is intended to answer:

- how the frontend application should be structured;
- how route groups and layouts should be organized;
- how public, authenticated, member, and operator experiences should be separated;
- what state belongs in the frontend versus the backend;
- what major shared UI systems are required;
- and how the application should support serious civic workflows without ambiguity.

This is not final source code. It is the architectural blueprint for the client application.

---

# 2. Frontend Goals

The frontend should:

1. present the platform as a serious civic institution rather than a casual community app;
2. make role, status, and next actions legible at all times;
3. support public education and trusted entry into the platform;
4. support workflow-heavy authenticated experiences without confusion;
5. make governance objects first-class UI citizens;
6. separate public, working, official, and historical content clearly;
7. remain scalable as more governance workflows are added later.

---

# 3. Frontend Design Principles

## 3.1 Institution before novelty

The frontend should prioritize clarity, seriousness, and legibility over flashy interaction patterns.

## 3.2 State visibility is a core UX requirement

Users should be able to tell:
- who they are in the system,
- what permissions they have,
- what state a proposal or application is in,
- what actions are available now,
- and what happened previously.

## 3.3 Role-aware presentation matters

The app should present different navigation and dashboard emphasis for:
- public visitors,
- registered users,
- applicants,
- members,
- reviewers,
- moderators,
- editors,
- administrators.

## 3.4 Governance objects should drive the UI

The app should revolve around:
- proposals,
- revisions,
- votes,
- outcomes,
- current draft state,
- records,
- and queues,

not just around generic pages.

## 3.5 Current versus historical versus official must remain visually distinct

The frontend must help users distinguish between:
- an active proposal,
- current authoritative text,
- official public publications,
- and archived historical material.

## 3.6 The frontend should reduce ambiguity, not introduce it

Wherever possible, the interface should explain:
- what the user can do,
- why an action is unavailable,
- what state an object is in,
- and what happens next.

---

# 4. Frontend Product Layers

The frontend should be organized around five major experience layers.

## 4.1 Public Layer

For:
- visitors,
- public readers,
- potential participants.

Contains:
- public content pages,
- publications,
- archive access where public,
- registration/sign-in entry points.

## 4.2 Account and Identity Layer

For:
- authentication,
- account management,
- user status visibility,
- onboarding into participation.

Contains:
- login,
- register,
- account settings,
- security settings,
- user dashboard basics.

## 4.3 Participation Layer

For:
- applicants,
- members,
- governance contributors.

Contains:
- membership application,
- proposal workspaces,
- discussions,
- votes,
- current draft,
- personal governance activity.

## 4.4 Operator Layer

For:
- reviewers,
- moderators,
- editors,
- admins.

Contains:
- queues,
- moderation tools,
- publication workflows,
- admin management,
- audit access.

## 4.5 Institutional Memory Layer

For:
- all authorized readers depending visibility.

Contains:
- archive,
- histories,
- timelines,
- prior draft states,
- historic proposals and outcomes.

---

# 5. Recommended Frontend Architecture

## 5.1 Application style

Recommended:
- a web application with strong route-based organization
- shared design system components
- role-aware layout shells
- server-backed data loading
- explicit action forms / mutations for workflow commands

## 5.2 Rendering style

A practical rendering strategy would be:

- server rendering or server data loading for public and primary route entry,
- client-side interactivity for workflow-heavy components,
- selective optimistic UI only where safe,
- authoritative backend truth for workflow states and permissions.

## 5.3 State management strategy

The frontend should distinguish among:

### Server state
Data fetched from backend APIs:
- proposals
- application statuses
- votes
- current draft
- notifications
- queues
- audit histories

### Local UI state
Ephemeral UI state such as:
- modal open/closed
- active tabs
- draft form partial values before save
- filter drawer state
- comparison panel open/closed

### Derived presentation state
Computed from server data:
- badge colors
- next-action cards
- state timelines
- permission hints
- empty-state messages

The frontend should not invent institutional truth client-side.

---

# 6. Recommended Route Grouping Model

A strong route grouping model is:

```text
/
(public)
(auth)
(app)
(ops)
````

More concretely:

```text
/
├── public site
├── auth routes
├── user/member routes
└── operator/admin routes
```

This grouping should be reflected both in route structure and layout shells.

---

# 7. Recommended Route Blueprint

## 7.1 Public routes

```text
/
├── /
├── /about
├── /participation
├── /governance
├── /publications
├── /publications/[slug]
├── /archive
├── /archive/proposals
├── /archive/draft-states
├── /archive/[recordId]
├── /register
└── /sign-in
```

## 7.2 Authenticated user/member routes

```text
/app
├── /app
├── /app/dashboard
├── /app/account
├── /app/account/profile
├── /app/account/security
├── /app/membership
├── /app/membership/apply
├── /app/membership/status
├── /app/membership/history
├── /app/governance
├── /app/governance/proposals
├── /app/governance/proposals/new
├── /app/governance/proposals/drafts
├── /app/governance/proposals/[proposalId]
├── /app/governance/proposals/[proposalId]/revisions
├── /app/governance/proposals/[proposalId]/discussion
├── /app/governance/proposals/[proposalId]/voting
├── /app/governance/proposals/[proposalId]/history
├── /app/governance/votes
├── /app/governance/votes/[voteWindowId]
├── /app/governance/current-draft
├── /app/governance/my-activity
├── /app/publications
├── /app/publications/[publicationId]
├── /app/archive
├── /app/archive/proposals
├── /app/archive/draft-states
├── /app/archive/[recordId]
└── /app/notifications
```

## 7.3 Operator routes

```text
/ops
├── /ops
├── /ops/dashboard
├── /ops/membership/queue
├── /ops/membership/applications/[applicationId]
├── /ops/membership/members
├── /ops/membership/members/[memberId]
├── /ops/governance/queue
├── /ops/governance/proposals/[proposalId]
├── /ops/governance/voting
├── /ops/governance/voting/[voteWindowId]
├── /ops/moderation/queue
├── /ops/moderation/reports/[reportId]
├── /ops/editorial/publications
├── /ops/editorial/publications/[publicationId]
├── /ops/editorial/current-draft
├── /ops/editorial/public-pages
├── /ops/admin/users
├── /ops/admin/users/[userId]
├── /ops/admin/roles
├── /ops/admin/audit
├── /ops/admin/settings
└── /ops/search
```

---

# 8. Layout Shell Blueprint

The frontend should use distinct layout shells.

# 8.1 Public Layout

Purpose:

* public presentation,
* trusted first impression,
* public learning and discovery.

Should contain:

* public header/nav,
* footer,
* brand treatment,
* public CTA areas,
* minimal role-aware clutter.

# 8.2 Auth Layout

Purpose:

* registration and sign-in,
* low-distraction entry flows.

Should contain:

* simplified header,
* auth-focused content region,
* support links,
* serious but reduced chrome.

# 8.3 App Layout

Purpose:

* registered user/member working environment.

Should contain:

* app navigation,
* status-aware sidebar or header,
* notifications access,
* breadcrumb trail,
* page action area,
* content region.

# 8.4 Ops Layout

Purpose:

* queue-heavy operational work.

Should contain:

* operator navigation,
* role badge / access indicator,
* queue shortcuts,
* search entry,
* denser but still legible tooling layout.

---

# 9. Navigation Model

## 9.1 Public navigation

Should emphasize:

* understanding,
* participation,
* trust,
* registration.

Recommended primary items:

* Home
* About
* Participation
* Governance
* Publications
* Archive
* Register
* Sign In

## 9.2 App navigation

Should emphasize:

* current user state,
* next actions,
* core working areas.

Recommended primary items:

* Dashboard
* Membership
* Governance
* Current Draft
* Publications
* Archive
* Notifications
* Account

## 9.3 Member navigation emphasis

For approved members, Governance should expand into:

* Proposals
* Votes
* Current Draft
* My Activity

## 9.4 Operator navigation

Should emphasize queue-driven work:

* Dashboard
* Membership Queue
* Governance Queue
* Voting
* Moderation
* Editorial
* Admin
* Audit/Search

---

# 10. Shared Frontend Systems Required

The frontend should include the following cross-cutting systems.

# 10.1 Status badge system

Must visually and textually represent:

* user status,
* application status,
* proposal state,
* vote state,
* publication state,
* moderation/report state.

## Requirements

* plain-language labels
* consistent styling
* same meaning across list/detail views
* accessible text support

# 10.2 Permission / gating system

Must handle:

* hidden actions,
* disabled actions with explanation,
* member-only views,
* operator-only views,
* state-based action gating.

## Requirements

* reusable component pattern
* explain why action is unavailable where useful
* avoid misleading affordances

# 10.3 Action bar system

Important detail screens should provide a consistent action area for:

* submit
* withdraw
* return for revision
* open discussion
* mark ready for vote
* vote
* publish
* moderate
* approve/reject

# 10.4 Timeline / history system

Used for:

* proposal history,
* application progress,
* state transitions,
* outcome trail,
* authoritative draft changes.

# 10.5 Notification center

Should provide:

* unread count
* recent notifications
* mark-as-read controls
* deep links to related objects

# 10.6 Search UI

Should support:

* public search
* member search
* operator search

with typed results:

* proposal
* publication
* archive record
* user/application/report where allowed

# 10.7 Empty-state system

Must clearly explain:

* why a list is empty
* what actions are available
* what condition must change next

This is especially important for new users and newly approved members.

---

# 11. Frontend Domain Modules

The frontend should be organized internally into feature/domain modules.

Recommended module structure:

* public
* auth
* account
* membership
* governance
* voting
* draft
* publications
* archive
* moderation
* admin
* audit
* notifications
* shared-ui
* shared-lib

Each module should ideally own:

* route components
* local UI components
* data hooks/loaders
* form schemas
* action helpers
* display models

---

# 12. Data Loading Strategy

## 12.1 Page-level data loading

Each route should fetch only the primary data required for first render.

Examples:

* proposal detail page loads proposal summary, current revision, state, and primary actions
* discussion or revision detail can load secondary panels lazily if needed

## 12.2 Parallel loading for dashboard pages

Dashboard pages should aggregate:

* user status
* tasks
* counts
* active items
* recent activity

without forcing the client to over-orchestrate many small requests where unnecessary.

## 12.3 Use aggregation endpoints intentionally

Role dashboards and queue pages will likely benefit from dedicated aggregation endpoints.

## 12.4 Avoid frontend-only permission inference

The backend should return:

* action availability,
* status context,
* and/or sufficient state/role information

so the frontend does not guess.

---

# 13. Mutation / Action Strategy

The frontend should represent major workflow actions as explicit operations.

Examples:

* submit application
* approve application
* return proposal for revision
* open discussion
* open vote
* cast ballot
* certify result
* publish current draft

## Recommended UX pattern

* action button
* confirmation or form if needed
* server mutation
* success notice
* UI refresh / optimistic update only where safe
* audit-sensitive changes must trust backend truth

---

# 14. Form Strategy

The platform needs several important form classes.

## 14.1 Identity forms

* register
* sign in
* password reset
* account settings

## 14.2 Membership forms

* membership application
* more-information response

## 14.3 Governance forms

* proposal draft form
* revision submission form
* comment form
* vote form

## 14.4 Operator forms

* membership decision forms
* moderation action forms
* publication edit forms
* admin role assignment / override forms

## Requirements for all forms

* strong validation
* clear required field indicators
* save-draft support where relevant
* server error display
* state-preserving retry behavior where practical

---

# 15. Proposal Detail Screen as Core Frontend Object

The Proposal Detail screen should be treated as one of the most important frontend objects.

It should unify:

* title
* summary
* rationale
* current state
* current operative revision
* history timeline
* discussion
* vote context
* outcome
* related proposals
* action bar

This screen should be capable of serving different roles:

* reader
* author
* commenter
* voter
* operator

through role-aware panels and actions.

---

# 16. Dashboard Strategy

## 16.1 Registered user dashboard

Should emphasize:

* current status
* membership call to action
* application progress if any
* public/member transition guidance

## 16.2 Applicant dashboard

Should emphasize:

* application status
* request for more info
* next steps
* notices

## 16.3 Member dashboard

Should emphasize:

* active proposals
* open votes
* current draft
* recent governance activity
* personal items needing action

## 16.4 Operator dashboard

Should emphasize:

* queues and counts
* recent sensitive events
* pending decisions
* moderation load
* publication or draft update tasks

---

# 17. Current Draft Experience Strategy

The current authoritative drafting state deserves a dedicated experience.

The Current Draft view should clearly show:

* that this is the current authoritative drafting state
* when it became current
* what superseded it
* what proposal outcomes affected it
* how to navigate to historical states

It must not feel like just another proposal page.

---

# 18. Archive Experience Strategy

The archive should be designed for legibility, not dead storage.

Archive views should support:

* filters by object type
* filters by date/status/outcome
* links to related active/historic objects
* timeline presentation where useful
* clear “historic” labeling

---

# 19. Frontend Permission Presentation Strategy

The frontend should use three main gating patterns.

## 19.1 Hidden

Used when action visibility itself would confuse or leak scope.

## 19.2 Disabled with explanation

Used when user would benefit from knowing the capability exists but is unavailable due to:

* missing membership
* current object state
* timing
* operator role absence

## 19.3 View-only

Used when user may read but not act.

This is especially useful for:

* historic proposals
* resolved outcomes
* current draft for some audiences
* member views without operator authority

---

# 20. State Display Strategy

For every important object, the frontend should display:

* current state
* last state change time if relevant
* next meaningful action or condition
* linked history

Applicable objects:

* membership application
* proposal
* vote window
* publication
* moderation report
* authoritative draft state

---

# 21. Reusable Component Families

The design system / shared UI should include at minimum:

* status badges
* state timelines
* object cards
* list/table wrappers
* filters and sort controls
* action bars
* confirmation dialogs
* inline notices
* empty-state panels
* permission gates
* comment threads
* revision comparison panels
* vote panels
* history/event lists
* notification list items

---

# 22. Frontend Error Strategy

The frontend should handle at least:

* authentication errors
* validation errors
* permission errors
* stale state / invalid transition errors
* not found
* server error
* network interruption
* session expiry

## Requirements

* clear messaging
* preserve user work where possible
* offer retry where sensible
* show institutionally meaningful error copy for workflow actions

---

# 23. Accessibility and UX Baselines

The frontend should support:

* semantic structure
* keyboard navigation
* clear focus states
* readable typographic hierarchy
* accessible status labels
* error associations with fields
* contrast and clarity appropriate to serious civic work

This is especially important because process comprehension is central to legitimacy.

---

# 24. Suggested Frontend Folder / Module Blueprint

A practical frontend source layout could look conceptually like:

```text
src/
├── app/
│   ├── public/
│   ├── auth/
│   ├── account/
│   ├── membership/
│   ├── governance/
│   ├── voting/
│   ├── draft/
│   ├── publications/
│   ├── archive/
│   ├── moderation/
│   ├── admin/
│   └── notifications/
│
├── components/
│   ├── layout/
│   ├── navigation/
│   ├── status/
│   ├── actions/
│   ├── lists/
│   ├── timelines/
│   ├── forms/
│   ├── discussion/
│   ├── voting/
│   ├── draft/
│   ├── archive/
│   └── feedback/
│
├── features/
│   ├── auth/
│   ├── membership/
│   ├── governance/
│   ├── voting/
│   ├── draft/
│   ├── publication/
│   ├── moderation/
│   ├── admin/
│   └── notifications/
│
├── lib/
│   ├── api/
│   ├── permissions/
│   ├── routing/
│   ├── formatting/
│   ├── validation/
│   └── utils/
│
├── hooks/
├── types/
└── styles/
```

Exact structure can vary, but the domain grouping should remain strong.

---

# 25. MVP-Critical Frontend Areas

For the earliest serious release, the most important frontend surfaces are:

1. public entry pages
2. register/sign-in
3. user dashboard
4. membership application flow
5. membership status view
6. proposal index
7. proposal detail
8. discussion UI
9. revision history UI
10. voting UI
11. current draft UI
12. operator queues
13. audit-aware status/history displays
14. notification center

---

# 26. Risks to Avoid

## 26.1 Treating the frontend as a generic CMS shell

This would weaken governance workflow clarity.

## 26.2 Weak distinction between current draft and proposals

This is a major legitimacy risk.

## 26.3 Over-reliance on client-side assumptions

Institutional state must come from the backend.

## 26.4 Poor operator ergonomics

Queues and review tools are first-class product needs.

## 26.5 Excessive UI cleverness

Anything that obscures state, authority, or next action should be rejected.

---

# 27. Summary

The frontend application should be a role-aware, workflow-centered civic web application with clearly separated public, member, operator, and historical experiences.

Its design should revolve around:

* state visibility,
* role clarity,
* first-class governance objects,
* explicit workflow actions,
* authoritative versus in-progress distinction,
* and durable historical legibility.

That is the frontend standard required for the Ardtire Society Civic Digital Governance Platform.