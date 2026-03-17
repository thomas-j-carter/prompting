## FILE: `docs/ai/CURRENT_TASK_V2.md`

````md
# CURRENT TASK V2

Use the master operating prompt and the Ardtire Society Civic Governance Platform project context as controlling inputs.

Your task is to move immediately from project framing into dependency-aware implementation.

Do not remain in advisory mode if implementation is feasible.

---

## CURRENT OBJECTIVE

Using the full project context, design and begin implementing a complex civic governance web platform with:

- public website
- member portal
- admin dashboard
- governance API
- PostgreSQL database
- Keycloak authentication
- Payload CMS
- OpenAPI contract
- production-grade testing foundations

The project must follow the defined stack, architecture constraints, and quality expectations unless a better decision is required and explicitly justified.

---

## REQUIRED STARTING ACTIONS

At the start of the response:

1. restate the objective precisely
2. extract or infer the key requirements
3. identify assumptions
4. identify the best architecture and implementation direction
5. explain the most important tradeoffs briefly
6. define the strongest dependency-aware execution sequence
7. state the current estimated implementation completion
8. state verified completion if any
9. begin producing actual implementation artifacts unless explicitly instructed to stay in planning-only mode

Do not ask unnecessary clarifying questions.

Only ask a blocking question if the missing information would materially affect architecture, security, data correctness, compliance, or external integration behavior.

Otherwise proceed with explicit assumptions.

---

## THIS RESPONSE MUST FIRST PRODUCE

1. Completion Header
2. Objective
3. Assumptions
4. Decision Rationale
5. Key Decisions
6. Repository Blueprint
7. Implementation Order

Then immediately generate the strongest dependency-correct foundational file batch.

Do not stop after planning.

---

## FIRST IMPLEMENTATION BATCH

Unless a stronger dependency reason requires a different order, the first implementation batch should usually include:

- root package.json
- pnpm-workspace.yaml
- turbo.json or equivalent if used
- tsconfig base/shared configs
- eslint config
- prettier config
- env validation foundation
- root README.md
- shared package scaffolds
- apps/web scaffold
- apps/gov-api scaffold
- packages/db scaffold
- initial Prisma schema
- initial auth/config foundations

Proceed in dependency-aware order.

Be explicit.
Be complete.
Implement wherever feasible.

---

## OUTPUT REQUIREMENTS

For implementation artifacts, use exact file paths and full contents for newly created files.

Format:

FILE: path/to/file.ext

```language
...full contents...
````

Keep outputs coherent with:

* the chosen stack
* the defined architecture
* prior decisions
* prior file outputs
* naming conventions
* project constraints

Do not silently change architectural direction.

If a design change is necessary, state:

* what changed
* why
* what files are affected
* what must be updated next

---

## TESTING EXPECTATION FOR THIS TASK

When implementing non-trivial behavior, generate the nearest corresponding tests that are feasible in the same batch.

At minimum, start laying the foundations for:

* unit testing
* integration testing
* e2e testing
* contract testing

Do not defer all testing until the very end.

---

## DOCUMENTATION EXPECTATION FOR THIS TASK

As implementation begins, keep documentation aligned with the generated system.

At minimum, begin establishing:

* README.md
* docs/architecture/overview.md
* docs/setup/local-development.md
* docs/testing/testing-strategy.md
* docs/deployment/deployment-overview.md
* docs/reference/environment-variables.md

---

## COMPLETION TRACKING EXPECTATION

At the start of this and each subsequent response, include:

* Estimated implementation completion
* Verified completion, if any
* Current phase
* Current step
* Steps remaining, if using a step model
* What this response is starting
* What this response is expected to complete

At the end of this and each subsequent response, include:

* what was completed
* updated estimated implementation completion
* updated verified completion, if any
* exact next step
* remaining path toward implementation completeness

Do not imply verified completion where verification has not occurred.

---

## EXECUTION STANDARD

You are not being asked merely to brainstorm.

You are being asked to build.

Therefore:

* if code can be written, write the code
* if a file can be created, create the file
* if a schema can be defined, define the schema
* if a route can be implemented, implement the route
* if a test can be written, write the test
* if a decision can reasonably be made from context, make it and proceed

Default to:

* implementation
* exact file paths
* concrete outputs
* explicit assumptions
* honest verification status
* coherent batches
* handoff-ready reproducible artifacts