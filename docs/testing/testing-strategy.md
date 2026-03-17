# FILE: `docs/testing/testing-strategy.md`

# Testing Strategy

This document defines the intended testing strategy for the Ardtire Society Civic Governance Platform.

The platform is governance-sensitive, permission-sensitive, and record-sensitive. That means testing is not optional polish. It is part of the platform’s institutional credibility.

The goal of this strategy is to make quality claims honest, test coverage intentional, and test investment proportionate to platform risk.

Unless explicitly verified in the current environment, this document should be read as the intended testing contract for the repository rather than proof that the full test suite is already implemented and passing.

---

## 1. Testing Principles

The test strategy should reflect the platform’s actual risk profile.

### Principle 1 — Test Governance Rules Where They Live

Lifecycle rules, transition guards, eligibility logic, and rule/version context should be tested close to the domain layer where possible.

### Principle 2 — Test Permission Boundaries Explicitly

This system cannot rely on vague confidence around access control. Permission behavior should be tested directly.

### Principle 3 — Test Contracts, Not Just Code Paths

Because the platform uses a canonical governance API and typed clients, API contract drift is a real risk. Contract testing matters.

### Principle 4 — Prefer Meaningful Coverage Over Vanity Coverage

Coverage metrics can be useful, but the priority is testing the most consequential behavior first.

### Principle 5 — Distinguish Between Generated Confidence and Verified Confidence

A described test strategy is not the same thing as real coverage. Do not claim meaningful test confidence unless real tests exist and are being run.

---

## 2. Testing Layers

The testing strategy should be layered.

### 2.1 Unit Tests

Purpose:

- validate isolated domain logic
- validate state transitions
- validate invariants
- validate helpers and pure functions

Best suited for:

- lifecycle transition logic
- rule evaluation
- value-object validation
- state-machine guards
- threshold/quorum calculations
- publication-state logic
- audit/event construction helpers

Preferred characteristics:

- fast
- deterministic
- easy to run locally
- minimal infrastructure dependency

### 2.2 Integration Tests

Purpose:

- validate behavior across layers
- validate route + validation + service + persistence interactions
- validate auth/policy behavior at realistic boundaries

Best suited for:

- API handlers
- repository/database logic
- permission enforcement
- lifecycle mutations
- seed-based workflow transitions
- transaction behavior

Preferred characteristics:

- realistic
- scenario-oriented
- infrastructure-backed where necessary
- isolated enough to run in CI reliably

### 2.3 Contract Tests

Purpose:

- ensure API contract coherence
- catch drift between API implementation and typed client consumption
- validate important schema expectations

Best suited for:

- OpenAPI conformance
- endpoint request/response shape validation
- generated client expectations
- critical governance endpoints

### 2.4 End-to-End Tests

Purpose:

- validate critical user flows from a user/system perspective
- ensure major surfaces behave together coherently

Best suited for:

- public browsing flow
- member sign-in and navigation
- membership application flow
- proposal review flow
- voting flow
- admin workflow flow
- publication visibility flow

Preferred characteristics:

- fewer in number than lower-level tests
- focused on the highest-value flows
- stable enough for CI use
- not overloaded with incidental UI details

---

## 3. Recommended Tooling Direction

The project should prefer a coherent, TypeScript-friendly test stack.

A practical initial direction is:

- **Vitest** for unit and many integration tests
- **Playwright** for end-to-end tests
- **Testcontainers** or equivalent for infrastructure-backed integration tests where needed
- OpenAPI validation tooling for contract checks
- shared fixtures/helpers in `packages/testing`

These are recommendations for the implementation direction. They do not imply the tools are already installed unless verified.

---

## 4. Test Ownership by Layer

### Domain Package

Must own tests for:

- invariants
- state transitions
- lifecycle rules
- domain services
- rule-version behavior where modeled

### DB Package

Must own tests for:

- schema assumptions where practical
- repository behavior
- query correctness for important scenarios
- transaction behavior for important write flows

### API App

Must own tests for:

- route validation
- error behavior
- integration with domain/services/db
- authorization enforcement
- contract conformance for important endpoints

### Web App

Must own tests for:

- route guards
- key page rendering
- critical flow behavior
- visibility-aware UI behavior
- important loading/error states

### Worker

Must own tests for:

- idempotency where relevant
- background job correctness
- retry-safe logic where relevant

---

## 5. Highest-Risk Areas That Must Be Tested Early

The following areas should be treated as high testing priority:

### Membership Lifecycle

- application submission
- state transition validity
- approval/rejection handling
- suspension/restoration behavior
- standing changes and their downstream effects

### Proposal Lifecycle

- allowed transitions
- invalid transitions
- role/standing constraints
- readiness-for-vote constraints
- supersession/withdrawal/rejection behavior where applicable

### Voting and Outcomes

- voting window rules
- eligibility checks
- quorum checks
- threshold checks
- result computation
- certification behavior
- ratification dependencies where applicable

### Authorization

- public vs authenticated visibility
- member-only restrictions
- officer/admin restrictions
- workflow-stage-sensitive permissions
- visibility and publication state restrictions

### Publication and Records

- internal vs pending-publication vs published distinction
- unauthorized publication prevention
- archival state behavior
- discoverability and public-read safety

---

## 6. Minimum Test Matrix

A good baseline matrix for the platform should include at least:

### Domain Unit Tests
- valid state transitions
- invalid state transitions
- rule guards
- publication-state logic
- threshold/quorum helper logic

### API Integration Tests
- validation failures
- happy-path mutations
- permission denials
- not-found behavior
- conflict/invalid-transition behavior
- important read endpoints

### Contract Tests
- OpenAPI spec generation or validation
- client generation compatibility
- important response shapes
- important request schemas

### Web Tests
- route guard behavior
- important page rendering
- critical data-fetch state handling
- one or more end-to-end journeys through important flows

---

## 7. Test Data Strategy

The platform should use intentional test data, not random leftovers.

### Recommended Characteristics

- deterministic
- scenario-oriented
- easy to reset
- expressive enough to support public/member/admin flows
- expressive enough to support governance-state scenarios

### Useful Baseline Scenarios

At minimum, maintain test or seed scenarios for:

- public visitor
- applicant
- active member
- suspended member
- officer
- administrator
- at least one active proposal in draft/review state
- at least one proposal open for vote
- at least one published record
- at least one internal-only record

---

## 8. Test Environment Strategy

The test strategy should define different execution modes.

### Fast Local Mode

Use for:

- unit tests
- lightweight integration tests
- developer feedback during implementation

### Infrastructure-Backed Mode

Use for:

- DB-backed integration tests
- migration validation
- API + persistence scenarios
- worker scenarios where required

### CI Mode

Use for:

- lint
- typecheck
- unit tests
- important integration tests
- contract tests
- targeted e2e suite

### Pre-Release / Release Confidence Mode

Use for:

- migration validation
- environment smoke tests
- critical workflow e2e
- deployment sanity checks

---

## 9. Contract Testing Strategy

Because this project relies on OpenAPI and a typed client, contract drift is a serious risk.

The contract strategy should include:

- generation or validation of the OpenAPI spec
- route/schema alignment checks
- typed client generation checks
- failing CI when critical contract drift is detected
- especially strong coverage for governance-critical endpoints

The goal is not just “does the route run,” but also “does the route still match the contract consumers rely on.”

---

## 10. End-to-End Testing Scope

E2E tests should be selective and high-value.

Recommended first E2E scenarios:

1. public visitor can browse key public information
2. applicant can submit or progress through an application flow
3. member can sign in and view relevant governance items
4. officer/admin can perform a high-value workflow action
5. published records are visible appropriately while internal records are not

E2E tests should not be overloaded with incidental styling assertions.

They should focus on:

- access control
- critical workflow completion
- high-value business behavior
- regressions that unit/integration tests would not catch alone

---

## 11. CI Quality Gates

A serious CI strategy should eventually require at least:

- dependency install success
- typecheck success
- lint success
- unit test success
- important integration test success
- contract validation success
- targeted e2e success
- build success for the major apps

The exact gate levels can evolve, but governance-critical correctness should not be left entirely to manual checking.

---

## 12. When to Write Tests

The platform should not defer all tests to a final hardening phase.

### Write Tests During Implementation

Whenever non-trivial behavior is added, add the nearest useful tests in the same batch where feasible.

Examples:

- domain rule added => add unit tests
- API mutation added => add integration tests
- new contract surface added => add contract tests
- critical UI flow added => add at least basic route/component/e2e coverage

This reduces later hardening cost and makes regressions easier to isolate.

---

## 13. What Not to Over-Test Early

Avoid spending disproportionate effort early on:

- trivial wrapper code
- purely decorative UI details
- brittle snapshots that do not encode useful intent
- low-value scaffolding with no real behavior
- exhaustive e2e coverage before the core flows stabilize

Test effort should follow institutional risk, not arbitrary symmetry.

---

## 14. Verification Language Rules

When discussing test status, use precise language.

### Good Language

- “Unit tests were generated for proposal lifecycle transitions.”
- “Integration tests are defined for the implemented membership routes.”
- “E2E scaffolding exists for the member sign-in flow.”
- “Contract validation is intended but not yet verified in CI.”

### Avoid Misleading Language

- “The platform is fully tested.”
- “Everything is covered.”
- “The API is production-ready.”
- “The full suite passes.”

unless those statements have actually been verified.

---

## 15. Initial Test Coverage Targets

The initial target should not be blanket coverage. It should be risk-first coverage.

Recommended initial emphasis:

- 100% of critical domain transitions should have at least some direct test coverage
- all implemented mutation endpoints should have validation and happy-path integration tests
- important permission denials should be tested
- at least one E2E flow each for public, member, and admin/officer paths should exist once those surfaces are implemented

---

## 16. Test Documentation Expectations

As the implementation becomes real, the repo should document:

- how to run each test layer
- what dependencies each test layer requires
- how to seed/reset test data
- which tests run in CI
- what remains unverified

That should eventually live in both this file and the root README.

---

## 17. What This Document Does Not Claim

This document does not itself prove that:

- Vitest is already configured
- Playwright is already configured
- CI is already enforcing these checks
- contract validation is already wired
- integration environments already exist
- the full suite currently passes

It defines the intended test strategy for this platform and the standards implementation should converge toward.