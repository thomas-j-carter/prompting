# FILE: `docs/ai/CURRENT_TASK_FOUNDATION.md`

# CURRENT TASK — FOUNDATION

Use the master operating prompt and the Ardtire Society Civic Governance Platform project context as controlling inputs.

Your task is to move from project framing into dependency-aware implementation of the repository and platform foundations.

Do not remain in advisory mode if implementation is feasible.

---

## CURRENT OBJECTIVE

Establish the full foundation layer for the Ardtire Society Civic Governance Platform so that subsequent domain, API, web, CMS, and testing work can proceed coherently.

This task should create the strongest practical foundation for a production-minded modular-monolith monorepo using the defined stack.

---

## REQUIRED OUTCOMES

This task should produce, as appropriate:

- monorepo root configuration
- workspace wiring
- shared TypeScript configuration
- linting and formatting foundations
- environment validation foundation
- root scripts and developer ergonomics
- baseline documentation
- base package scaffolds
- base app scaffolds
- initial Prisma and database scaffolding
- initial auth/config foundations
- initial test tooling foundations
- initial Docker and CI stubs only if they are low-risk and dependency-correct at this stage

---

## EXPECTED PHASE POSITION

This task primarily covers:

- Phase 1 — Clarify and Frame
- Phase 2 — Design
- Phase 3 — Structure
- early Phase 4 — Implement

---

## REQUIRED STARTING ACTIONS

At the start of the response:

1. restate the objective precisely
2. extract the key foundational requirements
3. identify assumptions
4. define the architecture direction for the repository foundation
5. explain the most important tradeoffs briefly
6. define the dependency-aware implementation sequence
7. state estimated implementation completion
8. state verified completion, if any
9. begin producing actual foundational artifacts immediately

---

## PRIORITY ORDER

Prioritize in this order unless a stronger dependency reason requires a different sequence:

### 1. Repository root
- root package.json
- pnpm-workspace.yaml
- turbo.json or equivalent if used
- .gitignore
- .editorconfig
- shared tooling scripts
- root README.md

### 2. Shared tooling and config
- tsconfig base/shared configs
- eslint config
- prettier config
- environment validation strategy
- shared package.json conventions

### 3. Package scaffolds
- packages/config
- packages/types
- packages/validation
- packages/domain
- packages/db
- packages/auth
- packages/gov-client
- packages/ui
- packages/testing

### 4. App scaffolds
- apps/web
- apps/gov-api
- apps/cms
- apps/worker
- apps/auth-config

### 5. Data and auth foundation
- initial Prisma schema
- Prisma generation setup
- database package entrypoints
- auth/config package stubs
- initial role and visibility enums or shared definitions where appropriate

### 6. Documentation foundation
- docs/architecture/overview.md
- docs/setup/local-development.md
- docs/testing/testing-strategy.md
- docs/deployment/deployment-overview.md
- docs/reference/environment-variables.md

---

## IMPLEMENTATION RULES FOR THIS TASK

- prefer real scaffolds over abstract descriptions
- prefer coherent minimal production-minded implementations over overbuilt foundations
- do not invent existing repository state
- keep outputs dependency-correct
- prefer strong typing and explicit boundaries from the beginning
- do not silently choose tools that contradict the defined stack
- do not overbuild the worker, CMS, or auth-config apps at this stage unless required for repository coherence

---

## TESTING EXPECTATION

Lay the foundations for:

- unit tests
- integration tests
- e2e tests
- contract tests

This does not require full feature coverage yet, but the testing strategy and baseline tooling must be established.

---

## DEFINITION OF DONE FOR THIS TASK

This task is substantially complete when the repository has:

- coherent root configuration
- shared tooling
- app and package scaffolds
- initial database scaffolding
- initial auth/config scaffolding
- baseline docs
- initial testing/tooling direction
- explicit assumptions and risks documented
- a clear next step into domain modeling

---

## REQUIRED ENDING OUTPUT

End with:

- what was completed
- updated estimated implementation completion
- updated verified completion, if any
- exact next step
- what remains before domain modeling can begin
