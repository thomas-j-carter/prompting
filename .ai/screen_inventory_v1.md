## `screen_inventory_v1.md`

# screen_inventory_v1.md

# Ardtire Society Civic Digital Governance Platform
## Screen Inventory v1

## Document Status

- Version: v1
- Purpose: define the recommended screen inventory for the platform
- Scope: named screens/views by route and user role, including primary purpose and major UI content blocks
- Audience: product planners, designers, frontend engineers, QA, and architects

---

# 1. Purpose of This Document

This document defines the recommended screen inventory for the Ardtire Society Civic Digital Governance Platform.

Its purpose is to enumerate the major frontend screens required to support the platform’s public, authenticated, member, operator, and institutional memory workflows.

A “screen” here means a meaningful route-level or major view-level experience, not every tiny modal or subcomponent.

This document should help answer:

- what major screens are required;
- what each screen is for;
- who uses it;
- what content blocks it needs;
- and which screens are MVP-critical versus later-expansion candidates.

---

# 2. Screen Inventory Design Principles

## 2.1 Screens should reflect real workflows

A screen should exist because users need a meaningful place to perform or understand something.

## 2.2 Major domain objects deserve dedicated screens

Especially:
- membership applications
- proposals
- votes
- current draft
- reports
- audit views

## 2.3 Role-aware experience should be screen-visible

It should be obvious from the screen inventory that the platform serves:
- public visitors,
- users,
- applicants,
- members,
- operators.

## 2.4 Current, official, and historical content need separate screens

Do not collapse:
- proposal detail,
- current draft,
- publication detail,
- archive detail

into one conceptual surface.

---

# 3. Screen Categories

The screen inventory is grouped into:

1. Public screens
2. Authentication screens
3. Account and dashboard screens
4. Membership screens
5. Governance screens
6. Voting screens
7. Current draft and publication screens
8. Archive screens
9. Notification screens
10. Operator screens
11. Administrative screens
12. Utility and system screens

---

# 4. Public Screens

# 4.1 Home Screen

## Route
`/`

## Primary users
- public visitors

## Purpose
Introduce the Society and the platform.

## Major content blocks
- hero / mission statement
- platform purpose summary
- participation pathway summary
- credibility / seriousness section
- CTA to register
- CTA to read governance/publications

## MVP critical
Yes

---

# 4.2 About Screen

## Route
`/about`

## Purpose
Explain the Society’s identity, mission, and institutional purpose.

## Major content blocks
- mission
- institutional framing
- public explanation of seriousness and intent
- links to participation and governance

## MVP critical
Yes

---

# 4.3 Participation Screen

## Route
`/participation`

## Purpose
Explain how a visitor becomes a registered user, applicant, and member.

## Major content blocks
- participation pathway
- account vs membership distinction
- membership expectations
- CTA to register / sign in

## MVP critical
Yes

---

# 4.4 Governance Overview Screen

## Route
`/governance`

## Purpose
Explain the constitutional/governance process publicly.

## Major content blocks
- governance process overview
- proposal lifecycle summary
- voting overview
- legitimacy/process explanation
- links to public records and current draft as permitted

## MVP critical
Yes

---

# 4.5 Public Publications Index Screen

## Route
`/publications`

## Purpose
List public official publications.

## Major content blocks
- publication list
- filters/search
- featured items
- latest updates

## MVP critical
Yes

---

# 4.6 Public Publication Detail Screen

## Route
`/publications/[slug]`

## Purpose
Display one official/public publication item.

## Major content blocks
- title
- publication metadata
- body content
- related publications
- official labeling

## MVP critical
Yes

---

# 4.7 Public Archive Index Screen

## Route
`/archive`

## Purpose
Provide public entry into historical records where visible.

## Major content blocks
- archive categories
- featured historic records
- search/filter entry

## MVP critical
Recommended

---

# 4.8 Public Archive Record Screen

## Route
`/archive/[recordId]`

## Purpose
Display one public historic record.

## Major content blocks
- record summary
- historic status/context
- related records
- timeline info

## MVP critical
Recommended

---

# 5. Authentication Screens

# 5.1 Register Screen

## Route
`/register`

## Purpose
Create account.

## Major content blocks
- registration form
- validation messages
- platform participation note
- sign-in alternate link

## MVP critical
Yes

---

# 5.2 Sign-In Screen

## Route
`/sign-in`

## Purpose
Authenticate existing user.

## Major content blocks
- login form
- forgot-password link
- register alternate link

## MVP critical
Yes

---

# 5.3 Password Reset Request Screen

## Route
`/forgot-password` or equivalent

## Purpose
Start password recovery.

## Major content blocks
- email entry
- reset request confirmation

## MVP critical
Recommended

---

# 5.4 Password Reset Completion Screen

## Route
`/reset-password`

## Purpose
Set new password.

## Major content blocks
- reset token validation state
- new password form
- success/failure messaging

## MVP critical
Recommended

---

# 5.5 Email Verification Screen

## Route
`/verify-email`

## Purpose
Confirm email verification status.

## Major content blocks
- success/failure
- resend option if supported
- next-step guidance

## MVP critical
Recommended

---

# 6. Account and Dashboard Screens

# 6.1 App Dashboard Screen

## Route
`/app/dashboard`

## Primary users
- registered users
- applicants
- members
- operators in their normal app shell if applicable

## Purpose
Provide role-aware home screen after authentication.

## Major content blocks
- current status card
- next actions
- application summary if relevant
- active proposals/votes if relevant
- notification preview
- recent activity

## MVP critical
Yes

---

# 6.2 Account Overview Screen

## Route
`/app/account`

## Purpose
Show current account and participation status.

## Major content blocks
- basic profile info
- current access status
- current roles
- membership summary
- security shortcuts

## MVP critical
Yes

---

# 6.3 Profile Settings Screen

## Route
`/app/account/profile`

## Purpose
Edit own profile basics.

## Major content blocks
- editable profile form
- save state
- validation feedback

## MVP critical
Recommended

---

# 6.4 Security Settings Screen

## Route
`/app/account/security`

## Purpose
Manage password and account security basics.

## Major content blocks
- password change form
- session/device listing if supported
- security notices

## MVP critical
Recommended

---

# 7. Membership Screens

# 7.1 Membership Overview Screen

## Route
`/app/membership`

## Purpose
Explain the user’s current membership standing and available actions.

## Major content blocks
- status badge and explanation
- member vs registered explanation
- application call to action or current record summary

## MVP critical
Yes

---

# 7.2 Membership Application Form Screen

## Route
`/app/membership/apply`

## Purpose
Create and edit membership application.

## Major content blocks
- form fields
- save draft
- submit action
- required-field guidance
- validation state

## MVP critical
Yes

---

# 7.3 Membership Application Status Screen

## Route
`/app/membership/status`

## Purpose
Track membership application workflow.

## Major content blocks
- current application state
- history/timeline
- reviewer request for info if any
- next steps
- withdraw action if allowed

## MVP critical
Yes

---

# 7.4 Membership History / Record Screen

## Route
`/app/membership/history`

## Purpose
Show historical membership progression or current membership record.

## Major content blocks
- member record summary
- status history
- related decisions

## MVP critical
Recommended

---

# 8. Governance Screens

# 8.1 Governance Home Screen

## Route
`/app/governance`

## Purpose
Provide entry point into member governance workspace.

## Major content blocks
- active proposals summary
- open votes
- current draft shortcut
- governance process reminders
- personal activity summary

## MVP critical
Recommended

---

# 8.2 Proposal Index Screen

## Route
`/app/governance/proposals`

## Purpose
List proposals available to the current user.

## Major content blocks
- searchable/filterable list
- status badges
- proposal metadata
- create proposal CTA
- sort controls

## MVP critical
Yes

---

# 8.3 New Proposal Screen

## Route
`/app/governance/proposals/new`

## Purpose
Create a proposal draft.

## Major content blocks
- proposal form
- save draft action
- submit action
- field guidance
- validation state

## MVP critical
Yes

---

# 8.4 Proposal Drafts Screen

## Route
`/app/governance/proposals/drafts`

## Purpose
List the current user’s draft proposals.

## Major content blocks
- draft cards/list
- last updated
- continue editing action
- submit readiness cues

## MVP critical
Recommended

---

# 8.5 Proposal Detail Screen

## Route
`/app/governance/proposals/[proposalId]`

## Purpose
Primary working screen for a proposal.

## Major content blocks
- proposal header
- state badge
- summary and rationale
- current operative revision
- action bar
- discussion summary
- voting summary
- outcome summary
- related proposals
- timeline/history preview

## MVP critical
Yes

---

# 8.6 Proposal Revisions Screen

## Route
`/app/governance/proposals/[proposalId]/revisions`

## Purpose
Display revision history and comparisons.

## Major content blocks
- revision list
- current revision marker
- compare controls
- revision notes
- create revision action if allowed

## MVP critical
Yes

---

# 8.7 Proposal Discussion Screen

## Route
`/app/governance/proposals/[proposalId]/discussion`

## Purpose
Display full threaded discussion for proposal.

## Major content blocks
- discussion state
- comment thread
- reply controls
- report controls
- moderation messaging if locked

## MVP critical
Yes

---

# 8.8 Proposal Voting Screen

## Route
`/app/governance/proposals/[proposalId]/voting`

## Purpose
Display vote context for a proposal.

## Major content blocks
- vote window status
- eligibility status
- ballot form or result summary
- vote timings
- vote confirmation or closed-state outcome

## MVP critical
Yes

---

# 8.9 Proposal History Screen

## Route
`/app/governance/proposals/[proposalId]/history`

## Purpose
Display formal proposal timeline and state transitions.

## Major content blocks
- state transition timeline
- revision milestones
- vote milestones
- outcome milestones
- related audit-visible history as allowed

## MVP critical
Recommended

---

# 8.10 My Governance Activity Screen

## Route
`/app/governance/my-activity`

## Purpose
Show user’s authored, commented, watched, or voted-on governance items.

## Major content blocks
- authored proposals
- participated discussions
- voted items
- watchlist items

## MVP critical
Recommended

---

# 9. Voting Screens

# 9.1 Active Votes Index Screen

## Route
`/app/governance/votes`

## Purpose
List current and recent vote windows relevant to member.

## Major content blocks
- open vote list
- upcoming vote windows
- recently closed votes
- eligibility indicators

## MVP critical
Yes

---

# 9.2 Vote Window Detail Screen

## Route
`/app/governance/votes/[voteWindowId]`

## Purpose
Display dedicated vote window detail.

## Major content blocks
- associated proposal summary
- vote status
- ballot interface or results
- timing information
- certification/result state

## MVP critical
Recommended

---

# 10. Current Draft and Publication Screens

# 10.1 Current Draft Screen

## Route
`/app/governance/current-draft`

## Purpose
Display current authoritative drafting state.

## Major content blocks
- authoritative label
- current draft text
- version metadata
- source/outcome references
- history links
- related adopted proposals

## MVP critical
Yes

---

# 10.2 App Publications Index Screen

## Route
`/app/publications`

## Purpose
List publications for authenticated/member contexts.

## Major content blocks
- publication list
- filters
- visibility-aware content
- links to details

## MVP critical
Recommended

---

# 10.3 Publication Detail Screen

## Route
`/app/publications/[publicationId]`

## Purpose
Display publication within app shell.

## Major content blocks
- title
- body
- visibility label
- publication metadata
- history if appropriate

## MVP critical
Recommended

---

# 11. Archive Screens

# 11.1 Archive Index Screen

## Route
`/app/archive`

## Purpose
Authenticated/member archive entry.

## Major content blocks
- archive categories
- search
- featured recent historic items
- quick links

## MVP critical
Recommended

---

# 11.2 Historic Proposals Screen

## Route
`/app/archive/proposals`

## Purpose
Browse historic/resolved proposals.

## Major content blocks
- proposal archive list
- status/outcome filters
- dates
- related current draft links where applicable

## MVP critical
Recommended

---

# 11.3 Historic Draft States Screen

## Route
`/app/archive/draft-states`

## Purpose
Browse prior authoritative draft states.

## Major content blocks
- version list
- supersession trail
- publication dates
- compare/view actions

## MVP critical
Recommended

---

# 11.4 Archive Record Detail Screen

## Route
`/app/archive/[recordId]`

## Purpose
View a specific archived object in detail.

## Major content blocks
- record metadata
- status/history context
- linked related objects
- archive notice

## MVP critical
Recommended

---

# 12. Notification Screens

# 12.1 Notification Center Screen

## Route
`/app/notifications`

## Purpose
View and manage notifications.

## Major content blocks
- notification list
- unread indicator
- mark-read controls
- deep links
- filter controls

## MVP critical
Recommended

---

# 13. Operator Screens: Membership

# 13.1 Operator Dashboard Screen

## Route
`/ops/dashboard`

## Purpose
Provide operator home screen with queues and priorities.

## Major content blocks
- queue counts
- urgent items
- recent sensitive events
- shortcuts

## MVP critical
Recommended

---

# 13.2 Membership Review Queue Screen

## Route
`/ops/membership/queue`

## Purpose
List applications awaiting reviewer action.

## Major content blocks
- queue table/list
- filters
- status badges
- applicant info summary
- direct entry to application detail

## MVP critical
Yes

---

# 13.3 Membership Application Review Detail Screen

## Route
`/ops/membership/applications/[applicationId]`

## Purpose
Review a submitted application.

## Major content blocks
- applicant summary
- application content
- application timeline
- action panel:
  - take review
  - request more info
  - approve
  - reject

## MVP critical
Yes

---

# 13.4 Member Management Index Screen

## Route
`/ops/membership/members`

## Purpose
View/manage members.

## Major content blocks
- member list
- status filters
- current standing
- search

## MVP critical
Recommended

---

# 13.5 Member Detail Screen

## Route
`/ops/membership/members/[memberId]`

## Purpose
Inspect one member’s standing and related records.

## Major content blocks
- member summary
- status history
- restrictions/suspensions if any
- management actions

## MVP critical
Recommended

---

# 14. Operator Screens: Governance

# 14.1 Governance Queue Screen

## Route
`/ops/governance/queue`

## Purpose
List proposals requiring operator action.

## Major content blocks
- queue table/list
- proposal state filters
- author info
- readiness signals
- direct detail entry

## MVP critical
Yes

---

# 14.2 Operator Proposal Detail Screen

## Route
`/ops/governance/proposals/[proposalId]`

## Purpose
Work proposal through operator-controlled lifecycle transitions.

## Major content blocks
- proposal summary
- current state
- current revision
- discussion summary
- transition history
- operator action panel:
  - take review
  - return for revision
  - open discussion
  - mark ready for vote
  - supersede

## MVP critical
Yes

---

# 14.3 Voting Administration Index Screen

## Route
`/ops/governance/voting`

## Purpose
Manage scheduled/open/closed votes.

## Major content blocks
- vote window list
- status filters
- proposal links
- open/close/certify indicators

## MVP critical
Yes

---

# 14.4 Voting Administration Detail Screen

## Route
`/ops/governance/voting/[voteWindowId]`

## Purpose
Operate a specific vote window.

## Major content blocks
- proposal context
- vote metadata
- eligibility summary
- ballot/tally summary
- actions:
  - open
  - close
  - certify
  - void

## MVP critical
Yes

---

# 15. Operator Screens: Moderation

# 15.1 Moderation Queue Screen

## Route
`/ops/moderation/queue`

## Purpose
List moderation reports.

## Major content blocks
- report list
- filters by state/reason
- target summary
- assignee summary

## MVP critical
Recommended

---

# 15.2 Moderation Report Detail Screen

## Route
`/ops/moderation/reports/[reportId]`

## Purpose
Review and act on one moderation report.

## Major content blocks
- report details
- target content preview
- report history
- action panel:
  - dismiss
  - hide/remove content
  - lock thread
  - restrict user

## MVP critical
Recommended

---

# 16. Operator Screens: Editorial

# 16.1 Editorial Publications Index Screen

## Route
`/ops/editorial/publications`

## Purpose
Manage publication items.

## Major content blocks
- publication list
- states
- create/edit entry
- publication actions

## MVP critical
Recommended

---

# 16.2 Editorial Publication Detail Screen

## Route
`/ops/editorial/publications/[publicationId]`

## Purpose
Edit and publish one publication item.

## Major content blocks
- publication form
- revision/history panel
- publish/unpublish/archive actions

## MVP critical
Recommended

---

# 16.3 Editorial Current Draft Management Screen

## Route
`/ops/editorial/current-draft`

## Purpose
Manage authoritative draft publication workflow.

## Major content blocks
- current draft summary
- pending next draft state
- source outcomes
- publish-current action
- historical draft states

## MVP critical
Yes for exhaustive version; recommended for MVP if current-draft updates are manual/operator-mediated

---

# 16.4 Public Pages Management Screen

## Route
`/ops/editorial/public-pages`

## Purpose
Maintain public explanatory pages.

## Major content blocks
- page list
- page editor
- publish state
- revision history

## MVP critical
Recommended

---

# 17. Administrative Screens

# 17.1 Users Index Screen

## Route
`/ops/admin/users`

## Purpose
Search and manage users.

## Major content blocks
- user list
- filters
- roles/status
- direct detail links

## MVP critical
Recommended

---

# 17.2 User Detail Screen

## Route
`/ops/admin/users/[userId]`

## Purpose
Inspect one user’s roles, status, and major institutional relationships.

## Major content blocks
- user identity summary
- access status
- roles
- membership summary
- proposal/activity links
- admin actions

## MVP critical
Recommended

---

# 17.3 Roles Management Screen

## Route
`/ops/admin/roles`

## Purpose
Assign and revoke elevated roles.

## Major content blocks
- role assignment list
- assignment form
- current role holders
- revoke actions

## MVP critical
Recommended

---

# 17.4 Audit Screen

## Route
`/ops/admin/audit`

## Purpose
Browse audit events.

## Major content blocks
- filterable event list
- event details
- object/user filter
- date range filter

## MVP critical
Recommended

---

# 17.5 Settings Screen

## Route
`/ops/admin/settings`

## Purpose
Manage system-level settings where allowed.

## Major content blocks
- grouped settings panels
- save actions
- change history cues
- warnings for sensitive changes

## MVP critical
Later than core MVP

---

# 18. Utility and System Screens

# 18.1 Search Results Screen

## Route
`/ops/search` or `/search`

## Purpose
Display multi-domain search results.

## Major content blocks
- query input
- result groups by type
- status/visibility indicators
- quick navigation

## MVP critical
Recommended

---

# 18.2 Access Denied Screen

## Route
system route or state

## Purpose
Explain permission failure.

## Major content blocks
- denied message
- reason/context
- appropriate next step / link

## MVP critical
Recommended

---

# 18.3 Not Found Screen

## Route
system route or state

## Purpose
Handle missing object/page.

## Major content blocks
- not-found message
- navigation recovery links

## MVP critical
Yes

---

# 18.4 System Error Screen / Error Boundary UI

## Route
system state

## Purpose
Handle unexpected application errors gracefully.

## Major content blocks
- error summary
- retry or recovery guidance
- support reference/request ID if available

## MVP critical
Yes

---

# 19. MVP-Critical Screen Set

The minimum serious screen set is:

1. Home
2. Participation
3. Governance Overview
4. Register
5. Sign In
6. App Dashboard
7. Membership Overview
8. Membership Application Form
9. Membership Application Status
10. Proposal Index
11. New Proposal
12. Proposal Detail
13. Proposal Discussion
14. Proposal Revisions
15. Proposal Voting
16. Active Votes Index
17. Current Draft
18. Membership Review Queue
19. Membership Application Review Detail
20. Governance Queue
21. Operator Proposal Detail
22. Voting Administration Index
23. Voting Administration Detail
24. Not Found / Error UI

This is the minimum serious screen corpus for the core civic loop.

---

# 20. Exhaustive-Version Strongly Recommended Additional Screens

For the “nothing left undefined” standard, the following should also be considered part of the serious baseline:

- Public Archive screens
- Archive Detail screens
- My Governance Activity
- Notification Center
- Member Management screens
- Moderation Queue and Report Detail
- Editorial Publication screens
- Editorial Current Draft Management
- Audit screen
- User Detail/Admin management screens
- Search Results screen

---

# 21. Summary

The platform should be understood as a multi-surface civic application with distinct screens for:

- public understanding,
- identity and progression,
- membership,
- proposal lifecycle,
- discussion,
- voting,
- authoritative drafting,
- publication,
- archive,
- moderation,
- administration,
- and audit.

These screens together create the operational and institutional surface of the Civic Digital Governance Platform.
