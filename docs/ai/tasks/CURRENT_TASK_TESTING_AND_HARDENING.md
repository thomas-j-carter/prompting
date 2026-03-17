# FILE: `docs/ai/CURRENT_TASK_TESTING_AND_HARDENING.md`

# CURRENT TASK — TESTING AND HARDENING

Use the master operating prompt and the Ardtire Society Civic Governance Platform project context as controlling inputs.

Your task is to close major quality, testing, operational, and hardening gaps across the system.

Do not remain in advisory mode if implementation is feasible.

---

## CURRENT OBJECTIVE

Audit the generated system and move it toward a stronger level of implementation completeness by improving:

- correctness confidence
- test coverage
- contract coherence
- operational readiness
- observability
- security posture
- developer reproducibility
- deployment readiness

This task is about turning a strong implementation into a stronger, safer, more maintainable system.

---

## REQUIRED OUTCOMES

This task should produce, as appropriate:

- gap analysis
- missing test coverage
- unit test additions
- integration test additions
- contract test additions
- e2e additions
- OpenAPI/client consistency fixes
- migration and seed validation direction
- Docker improvements
- CI/CD workflow improvements
- env/documentation cleanup
- logging/metrics/error-tracking foundations or refinements
- auth and authorization hardening improvements
- audit and records integrity refinements
- deployment notes and runbooks
- remaining-risk documentation

---

## PRIORITY ORDER

Prioritize in this order unless a stronger dependency reason requires a different sequence:

1. identify the highest-risk gaps
2. close correctness and data-integrity gaps
3. close auth and permission gaps
4. strengthen API validation and contract coherence
5. strengthen test coverage
6. improve observability and operational behavior
7. improve CI/CD and reproducibility
8. refine docs and runbooks
9. identify what remains unverified

---

## REQUIRED STARTING ACTIONS

At the start of the response:

1. restate the hardening objective
2. identify the highest-risk gaps from the current system state
3. identify assumptions
4. define the hardening strategy and priorities
5. explain the most important tradeoffs briefly
6. define the dependency-aware implementation sequence
7. state estimated implementation completion
8. state verified completion, if any
9. begin producing actual hardening artifacts immediately

---

## HARDENING RULES

- do not pretend the system is fully verified unless it has been verified
- distinguish clearly between generated confidence and tested confidence
- prioritize the highest-risk gaps first
- prefer meaningful hardening over decorative polish
- keep the work aligned with the established stack and architecture
- do not silently rewrite major design choices unless required and explicitly justified

---

## REQUIRED ARTIFACT TYPES

Produce the strongest relevant mix of:

- missing or improved tests
- CI workflow files
- Docker or compose refinements
- OpenAPI/client consistency fixes
- auth/policy fixes
- env validation refinements
- observability files/configs
- security notes
- deployment docs
- runbooks
- risk registers or verification status notes

---

## TESTING EXPECTATION

At this stage, actively expand and improve:

- unit coverage for domain logic
- integration coverage for API + persistence behavior
- contract coverage for governance endpoints
- e2e coverage for critical flows
- migration and seed validation from clean state
- boot/run validation instructions for critical services

When verification cannot be performed in the current environment, state that explicitly and provide the exact verification procedure another engineer should run.

---

## DEFINITION OF DONE FOR THIS TASK

This task is substantially complete when the project has:

- the highest-risk correctness gaps addressed
- materially improved test coverage
- stronger contract coherence
- clearer observability and operational behavior
- improved deployment and reproducibility documentation
- an explicit distinction between estimated completeness and verified completeness
- a final list of remaining gaps and verification steps

---

## REQUIRED ENDING OUTPUT

End with:

- what was completed
- updated estimated implementation completion
- updated verified completion, if any
- exact next step
- remaining gaps before claiming strong implementation completeness

