## `user_flows_v1.md`

# user_flows_v1.md

# Ardtire Society Civic Digital Governance Platform
## User Flows v1

## Document Status

- Version: v1
- Purpose: define the major end-user and operator flows through the frontend experience
- Scope: user-facing flow maps across public, authenticated, member, and operator experiences
- Audience: product planners, designers, frontend engineers, QA, and architects

---

# 1. Purpose of This Document

This document defines the major user flows for the Ardtire Society Civic Digital Governance Platform.

Its purpose is to connect:

- user intent,
- route/screen structure,
- workflow logic,
- permissions,
- and expected UI transitions

into coherent experience flows that can guide design, implementation, and QA.

Where `workflow_sequences_v1.md` describes institutional process logic, this document focuses more explicitly on how human users move through the app experience.

---

# 2. Flow Design Principles

## 2.1 A user should always know where they are

Every flow should preserve context:
- current page
- current object
- current status
- current next step

## 2.2 A user should always know what happens next

Flows should not dead-end without explanation.

## 2.3 A user should always understand why an action is or is not available

Permission and state gating should be legible.

## 2.4 Operator flows are first-class flows

Reviewers, moderators, editors, and admins are real users of the system.

## 2.5 Official, active, and historical flows must remain distinct

The user should not accidentally confuse:
- active proposal work
- current authoritative draft
- official publication
- archive/history

---

# 3. Flow Inventory

The major flows are:

1. Visitor discovery flow
2. Registration flow
3. Sign-in flow
4. Registered-user to applicant flow
5. Applicant status tracking flow
6. Reviewer membership-decision flow
7. Newly approved member activation flow
8. Member proposal creation flow
9. Member proposal participation flow
10. Proposal revision flow
11. Ready-for-vote and voting flow
12. Outcome review flow
13. Current draft reading flow
14. Archive/history exploration flow
15. Notification-driven re-entry flow
16. Moderation flow
17. Editorial publication flow
18. Administrative intervention flow

---

# 4. Visitor Discovery Flow

## Actor
Public visitor

## Intent
Understand the Society and decide whether to register.

## Primary route path
`/` -> `/participation` -> `/register`

## Flow

### Step 1
Visitor lands on Home.

### Step 2
Visitor reads high-level explanation of:
- Society purpose
- platform purpose
- participation pathway

### Step 3
Visitor navigates to Participation or Governance Overview.

### Step 4
Visitor understands:
- registration is not membership
- membership enables governance participation
- participation requires progression

### Step 5
Visitor chooses one of:
- register now
- read publications
- explore archive
- leave and return later

## Desired UX outcome
Visitor feels oriented and trusts the platform enough to proceed or continue evaluating it.

---

# 5. Registration Flow

## Actor
Public visitor

## Intent
Create a platform account.

## Primary route path
`/register` -> success -> `/sign-in` or `/app/dashboard`

## Flow

### Step 1
Visitor opens Register screen.

### Step 2
Visitor fills account creation form.

### Step 3
Frontend validates obvious client-side issues.

### Step 4
Form submits to backend.

### Step 5A: Success path
- account created
- success state shown
- verification step prompted if needed
- visitor directed to sign in or directly into authenticated session

### Step 5B: Error path
- duplicate email/username or validation issue displayed
- user remains on form with preserved data as appropriate

## Desired UX outcome
Account is created with minimal confusion and clear next step.

---

# 6. Sign-In Flow

## Actor
Registered user / applicant / member / operator

## Intent
Authenticate and enter the correct working area.

## Primary route path
`/sign-in` -> `/app/dashboard` or relevant destination

## Flow

### Step 1
User opens Sign-In screen.

### Step 2
User enters credentials.

### Step 3
On success, frontend fetches session/user context.

### Step 4
Frontend resolves:
- access status
- role badges
- dashboard content

### Step 5
User lands on Dashboard with role-aware content.

## Desired UX outcome
The first authenticated page immediately explains the user’s state and next actions.

---

# 7. Registered User to Applicant Flow

## Actor
Registered user

## Intent
Move from account-holder to membership applicant.

## Primary route path
`/app/dashboard` -> `/app/membership` -> `/app/membership/apply` -> `/app/membership/status`

## Flow

### Step 1
User signs in and reaches dashboard.

### Step 2
Dashboard shows current status: Registered, not yet member.

### Step 3
User clicks Membership area or application CTA.

### Step 4
Membership Overview explains:
- what membership means
- why it matters
- what application involves

### Step 5
User starts application.

### Step 6
User completes and saves form as needed.

### Step 7
User submits application.

### Step 8
User is redirected to Membership Status view.

### Step 9
Status screen confirms:
- submitted state
- what happens next
- when to expect future interaction

## Desired UX outcome
The user clearly understands they are now an applicant and what the review phase means.

---

# 8. Applicant Status Tracking Flow

## Actor
Applicant

## Intent
Monitor and respond to application state changes.

## Primary route path
`/app/membership/status`

## Flow

### Step 1
Applicant returns to dashboard or Membership Status.

### Step 2
Status screen shows one of:
- submitted
- under review
- more information requested
- approved
- rejected
- withdrawn

### Step 3A: More-information path
- user sees reviewer request
- user returns to application
- user supplies requested details
- user resubmits or confirms update

### Step 3B: Approved path
- member approval message shown
- governance access CTA appears
- dashboard changes on next render/session refresh

### Step 3C: Rejected path
- result explanation shown within allowed policy language
- future options or finality clarified if applicable

## Desired UX outcome
Applicant never feels that the application vanished into silence.

---

# 9. Reviewer Membership-Decision Flow

## Actor
Membership reviewer

## Intent
Process submitted applications.

## Primary route path
`/ops/dashboard` -> `/ops/membership/queue` -> `/ops/membership/applications/[applicationId]`

## Flow

### Step 1
Reviewer enters Ops Dashboard.

### Step 2
Reviewer selects Membership Queue.

### Step 3
Queue shows pending applications with filters and status.

### Step 4
Reviewer opens one application detail.

### Step 5
Reviewer inspects:
- applicant identity summary
- application content
- current state/history

### Step 6
Reviewer chooses action:
- request more info
- approve
- reject

### Step 7
Reviewer submits action with note/reason where required.

### Step 8
Frontend updates:
- application state
- queue counts
- success feedback
- audit-sensitive action acknowledgement

## Desired UX outcome
Reviewer can process applications quickly and clearly without leaving the platform.

---

# 10. Newly Approved Member Activation Flow

## Actor
Newly approved member

## Intent
Recognize new status and begin governance participation.

## Primary route path
`/app/dashboard` -> `/app/governance`

## Flow

### Step 1
User returns after approval or refreshes authenticated session.

### Step 2
Dashboard shows updated status: Member.

### Step 3
New governance modules become visible:
- proposals
- votes
- current draft
- activity

### Step 4
User selects Governance workspace or Current Draft.

## Desired UX outcome
Membership feels meaningful immediately and unlocks obvious new civic functionality.

---

# 11. Member Proposal Creation Flow

## Actor
Member

## Intent
Create and submit a governance proposal.

## Primary route path
`/app/governance/proposals` -> `/app/governance/proposals/new` -> `/app/governance/proposals/[proposalId]`

## Flow

### Step 1
Member opens Proposal Index.

### Step 2
Member clicks Create Proposal.

### Step 3
New Proposal screen opens with structured fields.

### Step 4
Member writes draft and saves as needed.

### Step 5
Member submits proposal.

### Step 6A: Success path
- redirected to Proposal Detail
- state shows Submitted
- success notice displayed
- action expectations clarified

### Step 6B: Validation failure
- field-specific errors displayed
- draft preserved
- submission not completed

## Desired UX outcome
The member understands that the proposal is now in formal workflow, not just saved locally.

---

# 12. Member Proposal Participation Flow

## Actor
Member

## Intent
Read, discuss, and follow an active proposal.

## Primary route path
`/app/governance/proposals` -> `/app/governance/proposals/[proposalId]` -> `/discussion`

## Flow

### Step 1
Member browses Proposal Index.

### Step 2
Member filters/searches to find relevant proposal.

### Step 3
Member opens Proposal Detail.

### Step 4
Member sees:
- proposal state
- current revision
- rationale
- action availability
- discussion summary
- vote summary if relevant

### Step 5
Member enters full Discussion screen.

### Step 6
Member reads comments and replies or adds own comment if discussion is open.

### Step 7
Member may watch/follow proposal and later return through notifications or My Activity.

## Desired UX outcome
Proposal participation feels organized, contextual, and serious.

---

# 13. Proposal Revision Flow

## Actor
Proposal author, sometimes operator

## Intent
Improve a proposal after feedback or return-for-revision.

## Primary route path
`/app/governance/proposals/[proposalId]` -> `/revisions`

## Flow

### Step 1
Author sees proposal was returned for revision or wants to improve it.

### Step 2
Author enters Revisions screen.

### Step 3
Author reviews prior revision(s) and comments.

### Step 4
Author creates new revision.

### Step 5
Author updates text and revision note.

### Step 6
Author submits revision or marks it ready according to workflow.

### Step 7
Proposal returns to relevant next state after backend processing.

## Desired UX outcome
Revision is clearly a versioned improvement, not a destructive overwrite.

---

# 14. Ready-for-Vote and Voting Flow

## Actor
Operator first, then eligible members

## Intent
Move a proposal into voting and allow ballots.

## Primary route path
Operator:
`/ops/governance/proposals/[proposalId]` -> `/ops/governance/voting/[voteWindowId]`

Member:
`/app/governance/votes` -> `/app/governance/votes/[voteWindowId]`

## Flow

### Operator side
1. Operator opens proposal detail in ops view.
2. Operator marks proposal ReadyForVote.
3. Operator configures or opens vote window.
4. Frontend confirms voting state is live.

### Member side
5. Member sees notification or open-vote listing.
6. Member opens Vote Window detail or Proposal Voting screen.
7. Frontend checks eligibility and current vote state.
8. If eligible and open, ballot interface is shown.
9. Member casts vote.
10. Frontend confirms successful ballot submission.
11. If vote changes are allowed, member may update before close.

## Desired UX outcome
Voting feels formal, unambiguous, and time-bounded.

---

# 15. Outcome Review Flow

## Actor
Member, author, operator, public reader where allowed

## Intent
Understand result of a proposal after voting.

## Primary route path
`/app/governance/proposals/[proposalId]`
or
`/app/governance/votes/[voteWindowId]`

## Flow

### Step 1
User returns to proposal or vote detail after close.

### Step 2
Frontend now shows:
- vote closed/certified state
- outcome
- totals/summary as policy allows
- resulting proposal state
- links to current draft if adopted and reflected there

### Step 3
User may navigate to history or archive to inspect full record.

## Desired UX outcome
Users understand not only what happened, but how that changed institutional reality.

---

# 16. Current Draft Reading Flow

## Actor
Member, operator, public reader if visible

## Intent
Read the current authoritative drafting state.

## Primary route path
`/app/governance/current-draft` or public equivalent if policy allows

## Flow

### Step 1
User navigates to Current Draft.

### Step 2
Frontend clearly labels this as:
- current
- authoritative
- not merely a proposal

### Step 3
User reads text and version metadata.

### Step 4
User may inspect:
- effective date
- related adopted proposals
- previous authoritative states

### Step 5
User may jump to archive for history.

## Desired UX outcome
The user never confuses the current draft with in-progress proposal text.

---

# 17. Archive / History Exploration Flow

## Actor
Member, operator, public reader where allowed

## Intent
Understand past states, proposals, and outcomes.

## Primary route path
`/app/archive` -> list -> detail

## Flow

### Step 1
User enters Archive Index.

### Step 2
User selects category:
- historic proposals
- historic draft states
- record timeline

### Step 3
User filters/searches for relevant item.

### Step 4
User opens archive detail.

### Step 5
Frontend shows:
- historic status
- relevant dates
- linked revisions/outcomes/draft states
- clear archive labeling

## Desired UX outcome
History is explorable and meaningful, not just a storage dump.

---

# 18. Notification-Driven Re-Entry Flow

## Actor
Applicant, member, operator

## Intent
Return to the correct working context from a notification.

## Primary route path
`/app/notifications` -> linked object detail

## Flow

### Step 1
User sees notification badge or receives external notice.

### Step 2
User opens Notification Center or direct deep link.

### Step 3
Notification points to specific object/context:
- application status
- proposal change
- open vote
- moderation issue
- draft update

### Step 4
User lands directly on relevant detail screen with context intact.

### Step 5
Page highlights relevant action or recent change where possible.

## Desired UX outcome
Notifications reduce friction and improve responsiveness without causing disorientation.

---

# 19. Moderation Flow

## Actor
Moderator

## Intent
Review report and take moderation action.

## Primary route path
`/ops/moderation/queue` -> `/ops/moderation/reports/[reportId]`

## Flow

### Step 1
Moderator opens Moderation Queue.

### Step 2
Moderator filters/reviews reports.

### Step 3
Moderator opens report detail.

### Step 4
Moderator reviews:
- report reason
- target content
- surrounding context
- prior moderation history if visible

### Step 5
Moderator chooses:
- dismiss
- hide/remove content
- lock thread
- restrict user

### Step 6
Moderator submits action with reason if required.

### Step 7
Frontend updates queue and target state accordingly.

## Desired UX outcome
Moderation is efficient, explicit, and accountable.

---

# 20. Editorial Publication Flow

## Actor
Editor / publisher

## Intent
Create or update official publication content.

## Primary route path
`/ops/editorial/publications` -> detail/edit

## Flow

### Step 1
Editor opens Editorial Publications.

### Step 2
Editor selects existing publication or creates new draft.

### Step 3
Editor edits content.

### Step 4
Editor reviews publication state.

### Step 5
Editor publishes, unpublishes, or archives as permitted.

### Step 6
Public or authenticated publication view updates accordingly.

## Desired UX outcome
Official content publication is distinct from governance drafting work and clearly controlled.

---

# 21. Administrative Intervention Flow

## Actor
Administrator

## Intent
Resolve operational or exceptional issue.

## Primary route path
`/ops/admin/users`, `/ops/admin/audit`, `/ops/admin/settings`, or direct object detail

## Flow

### Step 1
Admin identifies issue from dashboard, audit trail, queue, or report.

### Step 2
Admin navigates to affected object or user.

### Step 3
Admin reviews current status, related history, and possible actions.

### Step 4
Admin performs permitted intervention:
- role change
- account deactivation/reactivation
- override state
- fix visibility/configuration

### Step 5
Frontend requests reason/confirmation for sensitive actions.

### Step 6
Success state confirms completion and updated object history.

## Desired UX outcome
Exceptional intervention remains controlled, explicit, and never feels like a hidden backdoor.

---

# 22. Cross-Flow Transition Rules

The frontend should reinforce these cross-flow truths:

## 22.1 Registration does not lead directly to governance participation
It leads first to membership progression.

## 22.2 Membership status changes the shape of the app
Dashboard and navigation should visibly change after approval.

## 22.3 Proposal state changes alter available actions
The same detail screen may present different action sets as state changes.

## 22.4 Voting is a time-bound subflow of proposal lifecycle
It should feel distinct and formal.

## 22.5 Archive and current draft are re-entry destinations after outcomes
Users often want to know what changed institutionally after a result.

---

# 23. Flow Failure Cases the UI Must Handle

The frontend should handle:

- sign-in failure
- expired session during action
- invalid form submission
- proposal submission blocked by status
- discussion locked while user is viewing page
- vote closed before ballot submission completes
- user loses membership/relevant permission mid-session
- object not found or no longer visible
- admin/operator action conflict due to stale state

These cases must produce understandable recovery paths.

---

# 24. MVP-Critical User Flows

For the earliest serious release, the most important flows are:

1. Visitor discovery
2. Registration
3. Sign in
4. Registered user -> applicant
5. Applicant status tracking
6. Reviewer membership decision
7. Member activation
8. Proposal creation
9. Proposal discussion
10. Proposal revision
11. Vote participation
12. Outcome review
13. Current draft reading
14. Basic operator governance queue handling

---

# 25. Exhaustive-Version High-Priority Additional Flows

For the “nothing left undefined” version, also treat these as first-class:

- archive exploration
- notification-driven re-entry
- moderation flow
- editorial publication flow
- administrative intervention flow
- historic draft-state comparison flow
- user activity / watchlist return flow
- audit review flow for operators

---

# 26. Summary

The frontend user experience should be designed as a connected set of role-aware flows that take people from:

- public understanding,
- to registration,
- to membership progression,
- to governance participation,
- to voting and institutional outcomes,
- to current draft comprehension,
- to historical understanding,
- all while preserving clear operational workflows for reviewers, moderators, editors, and administrators.

That is the user-flow foundation required for the fully defined version of the platform.
