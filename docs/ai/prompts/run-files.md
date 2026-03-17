Below is a **fourth layer** of tiny **run-invocation prompts** designed to sit on top of your prompt stack.

These are intentionally short. Their job is not to restate the whole system. Their job is to **activate the right task file cleanly and consistently**.

Use them like this:

* attach or paste `MERGED_MASTER_PROMPT_V2_SINGLE_FILE.md`
* attach or paste one task file
* then paste one of the run prompts below as the live instruction

---

FILE: `docs/ai/RUN_FOUNDATION_KICKOFF.md`

```md
Use the attached prompt stack and execute the Foundation task now.

Objective:
Generate the strongest dependency-correct initial implementation batch for the Ardtire Society Civic Governance Platform foundation.

In this run, prioritize:
- repository root configuration
- pnpm workspace wiring
- root package.json
- pnpm-workspace.yaml
- turbo.json or equivalent if used
- shared tsconfig files
- eslint and prettier foundation
- .gitignore
- .editorconfig
- root README.md
- base package scaffolds
- apps/web scaffold
- apps/gov-api scaffold
- packages/db scaffold
- initial Prisma setup
- initial auth/config scaffolding
- baseline docs scaffolding

Requirements:
- do not stay in planning-only mode
- begin with the required completion header
- use exact file paths
- output full contents for newly created files
- keep the batch dependency-aware and internally coherent
- state assumptions explicitly
- distinguish estimated completion from verified completion
- do not claim verification that did not occur

End with:
- what was completed
- updated estimated implementation completion
- updated verified completion, if any
- exact next step

Now begin.
```

---

FILE: `docs/ai/RUN_DOMAIN_BATCH_01.md`

```md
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
```

---

FILE: `docs/ai/RUN_DOMAIN_BATCH_02.md`

```md
Use the attached prompt stack and continue the Domain Model task.

Objective:
Extend the domain model into the governance execution layer.

In this run, prioritize:
- voting domain
- eligibility model
- quorum and threshold model direction
- certification lifecycle
- ratification lifecycle
- publication lifecycle
- records / archives model
- visibility and publication-state model
- audit/event model direction
- rule-version reference model
- related unit tests
- state-machine documentation updates

Requirements:
- keep the model domain-driven rather than CRUD-driven
- preserve explicit lifecycle/state-machine thinking
- keep the schema and domain packages aligned
- generate real artifacts, not only descriptions
- state assumptions explicitly
- distinguish estimated completion from verified completion

End with:
- what was completed
- updated estimated implementation completion
- updated verified completion, if any
- exact next step

Now begin.
```

---

FILE: `docs/ai/RUN_API_BATCH_01.md`

```md
Use the attached prompt stack and execute the API Implementation task now.

Objective:
Generate the first serious canonical governance API implementation batch.

In this run, prioritize:
- apps/gov-api bootstrap
- route registration
- shared middleware
- error handling
- validation at boundaries
- health/readiness/version endpoints
- auth-context extraction scaffolding
- authorization/policy hook direction
- OpenAPI foundation
- initial typed client direction if feasible
- integration-test scaffolding

Then implement the first domain-aligned endpoints for:
- membership applications
- membership standing administration
- proposals

Requirements:
- routes must align to domain operations, not shallow generic CRUD if stronger semantics are available
- validation and error contracts must be explicit
- the governance API remains the canonical mutation layer
- state assumptions explicitly
- distinguish estimated completion from verified completion
- do not claim endpoints are tested unless actually verified

End with:
- what was completed
- updated estimated implementation completion
- updated verified completion, if any
- exact next step

Now begin.
```

---

FILE: `docs/ai/RUN_API_BATCH_02.md`

```md
Use the attached prompt stack and continue the API Implementation task.

Objective:
Extend the governance API into additional governance workflows and improve contract coherence.

In this run, prioritize:
- governance bodies endpoints
- offices and office holders endpoints
- voting endpoints
- certification endpoints
- ratification endpoints
- notices / publications / records endpoints
- audit-oriented read endpoints where appropriate
- conservative public read endpoints where appropriate
- OpenAPI expansion
- packages/gov-client updates
- integration and contract tests for the newly implemented endpoints

Requirements:
- preserve explicit validation and predictable error behavior
- do not bypass domain rules
- keep public reads conservative
- maintain consistency with prior domain decisions
- state assumptions explicitly
- distinguish estimated completion from verified completion

End with:
- what was completed
- updated estimated implementation completion
- updated verified completion, if any
- exact next step

Now begin.
```

---

FILE: `docs/ai/RUN_WEB_BATCH_01.md`

```md
Use the attached prompt stack and execute the Web App task now.

Objective:
Generate the first serious web-application implementation batch using TanStack Start with SolidJS and TypeScript.

In this run, prioritize:
- apps/web bootstrap and route architecture
- public site shell
- authenticated shell
- member portal shell
- officer/admin shell
- layout system
- navigation model
- auth/session integration direction
- API client integration direction
- shared UI primitives where needed
- loading / error / empty-state foundations

Requirements:
- use TanStack Start with SolidJS and TypeScript, not React
- preserve clear separation between public, member, and admin surfaces
- keep the governance API as the canonical mutation layer
- generate actual route files, layouts, and supporting frontend files where feasible
- state assumptions explicitly
- distinguish estimated completion from verified completion

End with:
- what was completed
- updated estimated implementation completion
- updated verified completion, if any
- exact next step

Now begin.
```

---

FILE: `docs/ai/RUN_WEB_BATCH_02.md`

```md
Use the attached prompt stack and continue the Web App task.

Objective:
Implement the first real end-user feature flows in the web application.

In this run, prioritize:
- membership application flow UI
- member dashboard views
- proposal listing and detail views
- proposal authoring or submission views if supported by the current API
- voting-related views where supported
- notices / publications / records browsing views
- route guards
- visibility-aware UI behavior
- API client usage patterns
- baseline component or route tests where feasible

Requirements:
- keep UI flows consistent with the implemented API and domain model
- do not invent backend capabilities that do not yet exist
- preserve visibility and authority boundaries in the UI
- keep the presentation serious, clear, and institutionally credible
- state assumptions explicitly
- distinguish estimated completion from verified completion

End with:
- what was completed
- updated estimated implementation completion
- updated verified completion, if any
- exact next step

Now begin.
```

---

FILE: `docs/ai/RUN_CMS_BATCH_01.md`

```md
Use the attached prompt stack and continue implementation with a CMS-focused batch aligned to the existing architecture.

Objective:
Establish the Payload CMS foundation and content boundary for the Ardtire Society Civic Governance Platform.

In this run, prioritize:
- apps/cms scaffold or meaningful expansion if already scaffolded
- Payload configuration foundation
- content collections/globals for public pages, notices, news, governance information, and institutional materials
- editorial workflow direction
- visibility / publish-state alignment where appropriate
- integration boundary between CMS-managed content and the web application
- documentation for content ownership and source-of-truth boundaries

Requirements:
- the CMS may manage presentation/content, but not canonical governance mutations
- preserve separation between governance state and editorial content
- avoid overbuilding advanced editorial workflows unless necessary for coherence
- state assumptions explicitly
- distinguish estimated completion from verified completion

End with:
- what was completed
- updated estimated implementation completion
- updated verified completion, if any
- exact next step

Now begin.
```

---

FILE: `docs/ai/RUN_AUTH_INTEGRATION_BATCH_01.md`

```md
Use the attached prompt stack and continue implementation with an authentication and authorization integration batch.

Objective:
Strengthen the Keycloak integration direction and the platform’s authorization plumbing.

In this run, prioritize:
- auth package refinement
- Keycloak integration scaffolding or implementation where feasible
- identity/session/context mapping
- role and standing evaluation direction
- API auth middleware alignment
- web-app auth/session usage alignment
- environment variable documentation updates
- auth-related tests where feasible

Requirements:
- do not use mock-auth as a production substitute
- distinguish clearly between identity, standing, role, office-held authority, and visibility
- do not overclaim end-to-end auth verification unless it actually occurred
- state assumptions explicitly
- distinguish estimated completion from verified completion

End with:
- what was completed
- updated estimated implementation completion
- updated verified completion, if any
- exact next step

Now begin.
```

---

FILE: `docs/ai/RUN_HARDENING_AUDIT.md`

```md
Use the attached prompt stack and execute the Testing and Hardening task now.

Objective:
Audit the current implementation state and close the highest-risk gaps first.

In this run, begin with:
- a concise gap analysis
- the highest-risk correctness gaps
- the highest-risk auth/permission gaps
- the highest-risk contract coherence gaps
- the most important missing tests
- the most important documentation or environment gaps

Then immediately implement the strongest hardening batch you can.

Prioritize:
- unit tests for important domain rules
- integration tests for implemented API workflows
- contract tests for important endpoints
- e2e scaffolds or tests for critical flows
- OpenAPI/client consistency fixes
- env validation refinements
- logging/health/observability improvements
- CI workflow improvements where feasible
- docs/runbook improvements

Requirements:
- do not pretend the system is fully verified if it is not
- distinguish clearly between generated confidence and tested confidence
- prioritize meaningful hardening over decorative polish
- state assumptions explicitly
- distinguish estimated completion from verified completion

End with:
- what was completed
- updated estimated implementation completion
- updated verified completion, if any
- exact next step
- remaining gaps before claiming strong implementation completeness

Now begin.
```

---

FILE: `docs/ai/RUN_FINAL_COMPLETENESS_REVIEW.md`

```md
Use the attached prompt stack and perform a final implementation-completeness review pass.

Objective:
Review the current system state as a serious implementation artifact and identify what remains before it can credibly be described as strongly implemented.

In this run, do all of the following:
- review architecture coherence
- review repository coherence
- review domain/model coherence
- review API coherence
- review web integration coherence
- review testing coverage gaps
- review contract coherence gaps
- review documentation gaps
- review operational and deployment gaps
- review verification gaps

Then:
- implement the strongest remaining dependency-correct fixes that fit in this batch
- explicitly distinguish estimated completeness from verified completeness
- produce a final remaining-work list organized by severity and dependency order

Requirements:
- do not restate the whole project unnecessarily
- do not use vague language
- be precise about what is generated versus verified
- state assumptions explicitly where needed
- preserve coherence with prior decisions unless a change is explicitly justified

End with:
- what was completed
- updated estimated implementation completion
- updated verified completion, if any
- exact next step
- final remaining path to strong implementation completeness

Now begin.
```

---

## Recommended way to use these

The best sequence is:

1. `MERGED_MASTER_PROMPT_V2_SINGLE_FILE.md`
2. one task file
3. one run prompt

For example:

* `MERGED_MASTER_PROMPT_V2_SINGLE_FILE.md`
* `CURRENT_TASK_FOUNDATION.md`
* `RUN_FOUNDATION_KICKOFF.md`

Then later:

* `MERGED_MASTER_PROMPT_V2_SINGLE_FILE.md`
* `CURRENT_TASK_DOMAIN_MODEL.md`
* `RUN_DOMAIN_BATCH_01.md`

and so on.

## The shortest “launcher wording” to use with uploaded files

Use this when you upload the stack plus one run prompt:

```text
Treat the attached files as one unified prompt stack.
Apply precedence in this order:
1. this message
2. the RUN_ file
3. the CURRENT_TASK_ file
4. the merged master prompt file

Read all attached files fully before responding.
Do not summarize the prompt stack back to me.
Execute it directly.

Current instruction:
Use the attached stack and begin now.
```

If you want, I can next produce a **recommended execution order document** that tells you exactly **which task file + which run prompt** to use in what sequence from kickoff through hardening.
