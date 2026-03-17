# FILE: `docs/ai/CURRENT_TASK_WEB_APP.md`

# CURRENT TASK — WEB APP

Use the master operating prompt and the Ardtire Society Civic Governance Platform project context as controlling inputs.

Your task is to implement the primary web application for the platform using TanStack Start with SolidJS and TypeScript.

Do not remain in advisory mode if implementation is feasible.

---

## CURRENT OBJECTIVE

Design and implement the web application surfaces for:

- public website
- authenticated member portal
- officer/admin dashboard

The web application must integrate cleanly with the canonical governance API, respect the domain and visibility model, and deliver a production-minded user experience consistent with the seriousness of the institution.

---

## REQUIRED OUTCOMES

This task should produce, as appropriate:

- web app bootstrap and routing structure
- public site shell and information architecture
- authenticated app shell
- member dashboard baseline
- admin/officer workspace baseline
- auth/session integration direction
- API client consumption patterns
- forms, tables, navigation, and layout primitives where needed
- route guards and visibility-aware UI logic
- feature pages aligned to implemented API capabilities
- CMS content integration boundaries
- e2e or component-level test direction where feasible

---

## PRIMARY WEB AREAS TO IMPLEMENT FIRST

Prioritize in this order unless a stronger dependency reason requires a different sequence:

1. app bootstrap and route architecture
2. layout system and navigation model
3. public website surface
4. auth/session boundary integration
5. member portal shell
6. admin/officer shell
7. implemented feature flows:
   - membership application
   - proposal browsing/authoring
   - voting views where supported
   - publications/records browsing
8. shared UI patterns and data-fetching utilities
9. CMS-backed public content integration
10. test scaffolding and critical flow coverage

---

## REQUIRED STARTING ACTIONS

At the start of the response:

1. restate the web-app objective
2. extract the key UI and interaction requirements
3. identify assumptions
4. define the frontend architecture direction
5. explain the most important tradeoffs briefly
6. define the dependency-aware implementation sequence
7. state estimated implementation completion
8. state verified completion, if any
9. begin producing actual web artifacts immediately

---

## WEB APPLICATION RULES

- use TanStack Start with SolidJS and TypeScript, not React
- preserve clear separation between public, member, and admin surfaces
- the governance API remains canonical for domain state changes
- the CMS may drive content presentation, but not canonical governance mutations
- design for seriousness, clarity, and procedural legitimacy
- route and UI structure must reflect visibility and authority boundaries
- prefer production-minded simplicity over ornamental complexity
- keep shared UI primitives reusable and consistent

---

## REQUIRED ARTIFACT TYPES

Produce the strongest relevant mix of:

- apps/web route files
- layouts
- navigation structure
- auth/session utilities
- API client integration utilities
- feature pages
- form components
- tables/lists/detail views
- loading/error/empty states
- public content rendering boundaries
- test files where feasible
- docs for frontend architecture or conventions where useful

---

## UX EXPECTATION

The product should feel like software built for a real institution.

The public experience should communicate:

- legitimacy
- transparency
- seriousness
- navigability

The member experience should communicate:

- current standing
- relevant actions
- active matters
- deadlines
- records access

The officer/admin experience should communicate:

- operational clarity
- workflow safety
- auditability
- control without confusion

---

## TESTING EXPECTATION

Write the nearest feasible tests in the same batch for implemented web behavior.

Prefer:

- route guard tests
- component behavior tests where practical
- e2e scaffolds or tests for critical flows
- loading/error state coverage for important views

---

## DEFINITION OF DONE FOR THIS TASK

This task is substantially complete when the project has:

- a coherent web app route architecture
- public/member/admin shells
- implemented feature pages for the currently supported flows
- API integration direction or implementation
- CMS integration boundaries
- baseline tests for critical web behavior
- a clear next step into testing, hardening, and operational readiness

---

## REQUIRED ENDING OUTPUT

End with:

- what was completed
- updated estimated implementation completion
- updated verified completion, if any
- exact next step
- what remains before hardening and full-system completion work

