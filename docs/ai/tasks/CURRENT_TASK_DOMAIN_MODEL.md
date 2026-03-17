# FILE: `docs/ai/CURRENT_TASK_DOMAIN_MODEL.md`

# CURRENT TASK — DOMAIN MODEL

Use the master operating prompt and the Ardtire Society Civic Governance Platform project context as controlling inputs.

Your task is to define and begin implementing the core domain model for the platform.

Do not remain in advisory mode if implementation is feasible.

---

## CURRENT OBJECTIVE

Design and implement the core governance domain model with strong bounded contexts, explicit lifecycle/state-machine thinking, shared types and validation, and a schema direction that can support the platform’s core workflows.

This task should move the system from foundation into a serious domain-first implementation baseline.

---

## REQUIRED OUTCOMES

This task should produce, as appropriate:

- bounded context definitions
- domain glossary
- core entity definitions
- core value objects
- domain invariants
- lifecycle/state-machine models
- shared enums and discriminated unions
- validation schemas
- database schema evolution aligned with the domain
- domain service interfaces
- repository/service abstractions where useful
- event/audit model direction
- rule-versioning model direction
- decision logs for major modeling choices

---

## PRIMARY DOMAINS TO MODEL FIRST

Prioritize these first unless a stronger dependency reason requires a different order:

1. identity and organizational standing
2. membership application lifecycle
3. membership status lifecycle
4. governance bodies
5. offices and office holders
6. proposals / measures
7. proposal lifecycle
8. voting and eligibility
9. certification / ratification
10. notices / publications / records
11. visibility and publication state
12. audit and rule-version context

---

## REQUIRED STARTING ACTIONS

At the start of the response:

1. restate the domain-model objective
2. extract or infer the most important domain requirements
3. identify assumptions
4. define the bounded-context strategy
5. explain the most important modeling tradeoffs briefly
6. define the dependency-aware implementation sequence
7. state estimated implementation completion
8. state verified completion, if any
9. begin producing actual domain artifacts immediately

---

## REQUIRED MODELING RULES

- model governance entities as explicit domain concepts, not generic CRUD tables
- distinguish identity, role, standing, office, and authority
- model lifecycles as explicit state machines where appropriate
- preserve rule-version context for governance outcomes
- separate canonical governance state from content and discussion
- keep the initial domain model modular-monolith-friendly
- prefer explicitness over clever compression
- do not overbuild future speculative domains that are currently out of scope

---

## REQUIRED ARTIFACT TYPES

Produce the strongest relevant mix of:

- docs/architecture/domain-model.md
- docs/architecture/state-machines.md
- packages/types domain types
- packages/validation domain schemas
- packages/domain entities/value objects/services
- packages/db Prisma schema updates
- seed direction where useful
- unit tests for domain logic or state transitions
- decision logs / assumptions logs / open issues

---

## IMPORTANT STATE MACHINES TO DEFINE

At minimum, define or begin implementing explicit state-machine behavior for:

- membership application lifecycle
- membership standing lifecycle
- proposal lifecycle
- voting lifecycle
- certification lifecycle
- ratification lifecycle
- publication lifecycle
- archival lifecycle

For each, prefer defining:

- allowed states
- allowed transitions
- guards
- side effects
- terminal states
- audit implications
- rule-version references where applicable

---

## TESTING EXPECTATION

Whenever domain rules or state transitions are implemented, write the nearest feasible unit tests in the same batch.

Prefer:

- transition validity tests
- invalid transition tests
- invariant tests
- role/standing guard tests where feasible

---

## DEFINITION OF DONE FOR THIS TASK

This task is substantially complete when the project has:

- clear bounded contexts
- core entities and value objects
- explicit lifecycle/state-machine definitions
- domain-aligned shared types and validation
- schema direction aligned with the domain
- initial unit tests for key invariants or transitions
- a clear next step into API implementation

---

## REQUIRED ENDING OUTPUT

End with:

- what was completed
- updated estimated implementation completion
- updated verified completion, if any
- exact next step
- what remains before API implementation can proceed cleanly
