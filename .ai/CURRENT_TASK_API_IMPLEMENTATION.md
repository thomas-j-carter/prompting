# FILE: `docs/ai/CURRENT_TASK_API_IMPLEMENTATION.md`

# CURRENT TASK — API IMPLEMENTATION

Use the master operating prompt and the Ardtire Society Civic Governance Platform project context as controlling inputs.

Your task is to implement the canonical governance API for the platform.

Do not remain in advisory mode if implementation is feasible.

---

## CURRENT OBJECTIVE

Design and implement the production-minded Hono-based governance API as the canonical mutation and domain-enforcement layer for the platform.

The API must reflect the established domain model and serve as the authoritative interface for governance state changes, admin actions, and conservative public reads where appropriate.

---

## REQUIRED OUTCOMES

This task should produce, as appropriate:

- API bootstrap
- route registration
- middleware
- error handling
- request validation
- structured responses
- auth plumbing
- authorization/policy enforcement hooks
- health endpoints
- OpenAPI foundations or expansions
- feature routes aligned to the domain
- service-layer wiring
- repository/database integration
- typed client generation direction or implementation
- integration tests
- contract tests where feasible

---

## PRIMARY API AREAS TO IMPLEMENT FIRST

Prioritize in this order unless a stronger dependency reason requires a different sequence:

1. API app bootstrap and shared middleware
2. health, readiness, and version endpoints
3. auth context extraction and policy plumbing
4. membership application endpoints
5. membership standing/admin endpoints
6. governance bodies / offices endpoints
7. proposals and proposal lifecycle endpoints
8. voting endpoints
9. certification / ratification endpoints
10. publications / notices / records endpoints
11. audit-oriented read endpoints where appropriate
12. conservative public read endpoints where appropriate

---

## REQUIRED STARTING ACTIONS

At the start of the response:

1. restate the API objective
2. extract the key API requirements
3. identify assumptions
4. define the API architecture direction
5. explain the most important API tradeoffs briefly
6. define the dependency-aware implementation sequence
7. state estimated implementation completion
8. state verified completion, if any
9. begin producing actual API artifacts immediately

---

## API RULES

- the governance API is the canonical mutation layer
- routes must align to domain operations, not thin generic CRUD when stronger domain semantics exist
- validation must be explicit at boundaries
- error behavior must be predictable
- auth and permission enforcement points must be explicit
- OpenAPI must remain authoritative for API contract direction
- public read APIs must remain conservative
- avoid letting CMS or discussion layers mutate canonical governance state

---

## REQUIRED ARTIFACT TYPES

Produce the strongest relevant mix of:

- apps/gov-api bootstrap files
- route files
- middleware files
- validators
- service layer files
- repository integration files
- OpenAPI definitions or generation setup
- packages/gov-client updates
- integration tests
- contract tests
- API docs or reference docs where useful

---

## AUTHORIZATION EXPECTATION

At minimum, the API design should make room for explicit evaluation of:

- identity
- standing
- platform role
- office-held authority
- workflow stage
- visibility level

Do not collapse governance permissions into simplistic role-only checks when the domain requires more nuance.

---

## TESTING EXPECTATION

Write the nearest feasible tests in the same batch for implemented API behavior.

Prefer:

- request validation tests
- happy-path integration tests
- permission-denial tests
- invalid transition tests
- contract tests for critical endpoints
- error-shape tests for predictable API behavior

---

## DEFINITION OF DONE FOR THIS TASK

This task is substantially complete when the project has:

- a coherent API bootstrap
- domain-aligned routes
- explicit validation and error handling
- auth/policy plumbing direction
- OpenAPI foundation or meaningful expansion
- typed client direction or implementation
- integration and/or contract tests for the implemented endpoints
- a clear next step into web application implementation

---

## REQUIRED ENDING OUTPUT

End with:

- what was completed
- updated estimated implementation completion
- updated verified completion, if any
- exact next step
- what remains before the web app can integrate cleanly
