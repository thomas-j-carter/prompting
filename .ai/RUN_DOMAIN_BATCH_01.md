# FILE: `docs/ai/RUN_DOMAIN_BATCH_01.md`

Use the attached prompt stack and execute the Domain Model task now.

Objective:
Generate the first serious domain-model implementation batch for the Ardtire Society Civic Governance Platform.

In this run, prioritize:
- bounded context definitions
- domain glossary
- core entity definitions
- core value objects
- shared enums and discriminated unions
- explicit lifecycle/state-machine definitions for the most important workflows
- initial validation schemas
- initial Prisma/domain alignment updates
- initial unit tests for key domain invariants or transitions
- domain architecture documentation

Prioritize these domains first:
- identity and standing
- membership application lifecycle
- membership status lifecycle
- governance bodies
- offices and office holders
- proposals and proposal lifecycle

Requirements:
- do not stop at abstract modeling language if concrete artifacts can be generated
- produce actual files in packages/types, packages/validation, packages/domain, packages/db, and docs where appropriate
- preserve separation between canonical governance state and content/discussion layers
- preserve rule-versioning direction where applicable
- state assumptions explicitly
- distinguish estimated completion from verified completion

End with:
- what was completed
- updated estimated implementation completion
- updated verified completion, if any
- exact next step

Now begin.