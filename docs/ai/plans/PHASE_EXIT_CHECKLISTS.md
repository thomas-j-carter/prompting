Below is a coherent first-pass documentation set written against the intended Ardtire Civic Governance Platform architecture. It is designed to be dropped into the repo as-is, while remaining honest that runtime behavior, scripts, and infrastructure are not yet verified unless and until the implementation exists and is tested.

---

FILE: `docs/ai/PHASE_EXIT_CHECKLISTS.md`

```md
# Phase Exit Checklists

This document defines the minimum exit criteria for each major implementation phase of the Ardtire Society Civic Governance Platform.

Its purpose is to prevent premature phase changes, reduce architectural drift, and make it easier for a new engineer to understand whether the project is actually ready to move forward.

These are not merely planning checklists. They are intended to be used as quality gates.

---

## How to Use This Document

Before moving from one phase to the next:

1. Review the applicable phase checklist.
2. Mark each item as:
   - complete
   - partially complete
   - not complete
   - blocked
3. If a phase contains unresolved items that materially affect downstream work, do not treat the phase as complete.
4. If downstream work has already begun, use the “stop and correct” criteria to decide whether to pause and repair the earlier phase.

Where helpful, distinguish between:

- **Generated**: artifacts were written
- **Reviewed**: artifacts were manually checked for coherence
- **Verified**: artifacts were actually executed, tested, or validated in the real environment

Do not treat generated work as verified work unless explicit verification happened.

---

## Phase 1 — Foundation

### Purpose

Establish the monorepo structure, tooling, baseline package/app layout, core developer workflow, and initial database/auth/config direction.

### Required Artifacts

- Root `package.json`
- `pnpm-workspace.yaml`
- root workspace orchestration config such as `turbo.json` if used
- `.gitignore`
- `.editorconfig`
- shared TypeScript configuration
- linting and formatting configuration
- root README
- baseline docs structure
- app scaffolds
- package scaffolds
- initial database scaffolding
- initial config/auth scaffolding

### Exit Checklist

- [ ] Monorepo layout is defined and internally coherent
- [ ] Package naming conventions are defined
- [ ] App boundaries are defined
- [ ] Shared tooling strategy is defined
- [ ] TypeScript strict-mode direction is established
- [ ] Environment validation direction is established
- [ ] Root scripts and local developer workflow are documented
- [ ] `packages/db` has an initial Prisma setup direction
- [ ] `packages/auth` and `packages/config` have initial foundations
- [ ] Documentation folders and baseline project docs exist
- [ ] The repo can be understood by a new engineer without hidden context

### Stop and Correct If

- package boundaries are unclear
- app responsibilities overlap materially
- tooling choices contradict the stack
- auth or db foundations are absent
- local developer workflow is too vague to continue safely

---

## Phase 2 — Domain Model Batch 1

### Purpose

Define the core institutional and governance domain model that will drive the API and downstream application behavior.

### Required Artifacts

- bounded-context definitions
- domain glossary
- entity and value-object definitions
- lifecycle/state-machine direction for the most important early domains
- initial shared types
- initial validation schemas
- initial schema direction in Prisma
- domain model docs

### Exit Checklist

- [ ] Core bounded contexts are explicitly named and scoped
- [ ] Identity, standing, and governance role are distinguished
- [ ] Membership application lifecycle is modeled
- [ ] Membership status lifecycle is modeled
- [ ] Governance bodies are modeled
- [ ] Offices and office holders are modeled
- [ ] Proposal or measure domain is modeled
- [ ] Proposal lifecycle is at least initially defined
- [ ] Shared enums and core discriminated unions exist where appropriate
- [ ] Validation schemas exist for important domain inputs
- [ ] Prisma direction is aligned to the domain rather than generic CRUD
- [ ] At least some unit tests exist for important invariants or transitions

### Stop and Correct If

- identity, role, standing, and office are conflated
- proposal modeling is too generic to encode governance process
- state-machine behavior is left implicit
- schema design is driving domain design rather than following it

---

## Phase 3 — Domain Model Batch 2

### Purpose

Extend the domain into governance execution, outcomes, publication, recordkeeping, and rule/version context.

### Required Artifacts

- voting domain
- eligibility direction
- quorum/threshold direction
- certification model
- ratification model
- publication model
- records and archives model
- audit/event model direction
- rule-version reference model

### Exit Checklist

- [ ] Voting is modeled as a formal governance event
- [ ] Eligibility is represented explicitly or directionally
- [ ] Quorum and threshold concepts are represented or directionally defined
- [ ] Certification is modeled as a distinct lifecycle or outcome step
- [ ] Ratification is represented where required by process
- [ ] Publication is separated from internal record creation
- [ ] Records and archives are modeled as institutional artifacts
- [ ] Audit context is represented or strongly directed
- [ ] Rule-version references are represented for governance outcomes
- [ ] Relevant domain tests exist for critical transitions or invariants

### Stop and Correct If

- voting is treated like casual polling
- publication is treated as equivalent to data creation
- records/archives are left as generic content items
- outcome rules cannot be traced to a governing rule context

---

## Phase 4 — API Batch 1

### Purpose

Create the canonical governance API foundation and first serious domain-aligned endpoints.

### Required Artifacts

- API bootstrap
- route registration
- middleware
- validation
- predictable error handling
- health/readiness/version endpoints
- auth-context extraction direction
- policy-enforcement direction
- OpenAPI foundation
- first governance routes

### Exit Checklist

- [ ] The API app boots conceptually with a coherent entrypoint structure
- [ ] Routes are organized coherently
- [ ] Request validation exists at boundaries
- [ ] Error shape is intentionally defined
- [ ] Health and readiness endpoints exist
- [ ] Auth context extraction is present or clearly scaffolded
- [ ] Permission/policy evaluation direction exists
- [ ] OpenAPI generation or authoring direction exists
- [ ] Membership application endpoints exist
- [ ] Membership administration endpoints exist
- [ ] Proposal endpoints exist
- [ ] At least baseline API integration tests are present

### Stop and Correct If

- routes are CRUD-only where domain operations are required
- request validation is missing
- error behavior is inconsistent
- the API is not clearly the canonical mutation layer

---

## Phase 5 — API Batch 2

### Purpose

Expand the API into broader governance operations and improve contract coherence.

### Required Artifacts

- governance bodies endpoints
- offices endpoints
- voting endpoints
- certification endpoints
- ratification endpoints
- publication/records endpoints
- public read endpoints where appropriate
- typed client direction or implementation
- integration and contract tests

### Exit Checklist

- [ ] Governance bodies routes exist or are strongly scaffolded
- [ ] Offices and office holder routes exist or are strongly scaffolded
- [ ] Voting endpoints exist or are strongly scaffolded
- [ ] Certification endpoints exist or are strongly scaffolded
- [ ] Ratification endpoints exist or are strongly scaffolded
- [ ] Publication/records endpoints exist or are strongly scaffolded
- [ ] Conservative public read routes exist where appropriate
- [ ] OpenAPI contract meaningfully covers implemented behavior
- [ ] Typed client direction or implementation exists
- [ ] Contract tests exist for at least the most important routes

### Stop and Correct If

- client and API contract drift materially
- policy rules are bypassed in handlers
- public reads expose sensitive governance state
- endpoint semantics contradict the domain model

---

## Phase 6 — Auth Integration

### Purpose

Strengthen identity, session, standing, role, office authority, and permission evaluation alignment across API and web surfaces.

### Required Artifacts

- Keycloak integration direction or implementation
- auth package refinement
- session/context mapping
- API middleware alignment
- web auth/session alignment
- env documentation updates
- auth tests where feasible

### Exit Checklist

- [ ] Keycloak direction is explicit and coherent
- [ ] Identity is distinct from standing
- [ ] Standing is distinct from platform role
- [ ] Platform role is distinct from office-held authority
- [ ] API auth middleware aligns with intended session model
- [ ] Web app auth/session usage aligns with API expectations
- [ ] Authorization no longer depends only on simplistic role checks
- [ ] Environment variable requirements for auth are documented
- [ ] At least some auth-related tests exist where feasible

### Stop and Correct If

- role is being used as a substitute for all authority questions
- session shape is unclear
- Keycloak integration assumptions differ between apps
- permission logic is inconsistent between web and API

---

## Phase 7 — Web Batch 1

### Purpose

Establish the public, member, and admin/officer web structure and frontend architectural baseline.

### Required Artifacts

- route architecture
- public shell
- authenticated shell
- member shell
- admin/officer shell
- layout and navigation systems
- auth/session usage direction
- API client usage direction

### Exit Checklist

- [ ] Public routes are structurally separated from authenticated routes
- [ ] Member routes are structurally separated from officer/admin routes
- [ ] Layout and navigation systems are coherent
- [ ] Serious institutional presentation direction is visible
- [ ] Auth/session direction is integrated into route/layout strategy
- [ ] API client usage direction is defined
- [ ] Loading/error/empty-state baseline patterns exist
- [ ] A new engineer could add feature pages without reworking the shell

### Stop and Correct If

- public/member/admin surfaces are blurred
- route guards are absent conceptually
- navigation does not reflect information architecture
- the product feels like a generic app instead of a governance platform

---

## Phase 8 — Web Batch 2

### Purpose

Implement the first real end-user feature flows.

### Required Artifacts

- membership application UI
- member dashboard UI
- proposal list/detail UI
- proposal authoring or submission UI if supported
- voting UI where supported
- publications/records browsing UI
- route guards
- feature tests where feasible

### Exit Checklist

- [ ] Membership application flow exists at least in baseline form
- [ ] Member dashboard exists
- [ ] Proposal browsing exists
- [ ] Proposal detail exists
- [ ] Authoring/submission exists if supported by the API
- [ ] Voting views exist if supported by the API
- [ ] Publications/records browsing exists
- [ ] Route guards reflect authority boundaries
- [ ] UI does not assume backend features that do not exist
- [ ] At least some critical flow tests exist

### Stop and Correct If

- UI flows contradict the domain model
- feature pages invent unsupported API behavior
- public/member/admin boundaries are not enforced in the UI

---

## Phase 9 — CMS Batch

### Purpose

Establish the content-management boundary and Payload-based editorial layer.

### Required Artifacts

- CMS scaffold or expansion
- content collections/globals
- page/content models
- editorial workflow direction
- source-of-truth boundary documentation

### Exit Checklist

- [ ] CMS manages public/editorial content only
- [ ] Governance state remains outside the CMS canonical mutation path
- [ ] Public pages, notices, news, and institutional materials have a content model direction
- [ ] Editorial workflow direction exists
- [ ] Source-of-truth boundary between governance and content is documented
- [ ] Web-app integration direction exists for CMS-managed content

### Stop and Correct If

- CMS is being used as canonical governance state
- public content and governance records are conceptually mixed
- editorial workflow is left undefined while publication behavior depends on it

---

## Phase 10 — Hardening Audit

### Purpose

Close the highest-risk correctness, security, contract, testing, documentation, and operational gaps.

### Required Artifacts

- gap analysis
- additional tests
- contract fixes
- observability improvements
- env validation improvements
- CI/CD improvements
- docs/runbooks
- explicit verified-vs-estimated status notes

### Exit Checklist

- [ ] Highest-risk correctness gaps are addressed or explicitly documented
- [ ] Highest-risk auth/permission gaps are addressed or explicitly documented
- [ ] OpenAPI/client drift is reduced
- [ ] Domain unit coverage materially improves
- [ ] API integration coverage materially improves
- [ ] E2E coverage exists for the most critical flows or is strongly scaffolded
- [ ] Logging/health/observability direction is materially improved
- [ ] CI workflow direction is materially improved
- [ ] Environment docs are clearer and more complete
- [ ] Remaining risk list is explicit

### Stop and Correct If

- the system is being described as production-ready without meaningful testing/hardening
- important policy enforcement remains untested
- contract drift persists across API and client
- verification status is being overstated

---

## Phase 11 — Final Completeness Review

### Purpose

Review the whole system as an implementation artifact and identify what remains before it can be credibly described as strongly implemented.

### Required Artifacts

- final coherence review
- final remaining-work list
- explicit estimated completeness
- explicit verified completeness
- priority-ordered remaining gap list

### Exit Checklist

- [ ] Architecture is internally coherent
- [ ] Repository structure is coherent
- [ ] Domain model is coherent
- [ ] API matches the domain
- [ ] Web matches the API and domain
- [ ] Testing strategy and implemented tests materially support claims being made
- [ ] Docs are coherent and usable
- [ ] Deployment strategy is documented
- [ ] Remaining unverified areas are explicitly named
- [ ] No false claim of “fully complete” or “fully verified” is being made

### Stop and Correct If

- final documentation implies real-world verification that did not occur
- major remaining gaps are hidden in vague language
- earlier architectural contradictions remain unresolved

---

## Final Rule

A phase is not complete merely because files exist.

A phase is complete only when:

- the artifacts exist,
- the artifacts are internally coherent,
- the artifacts are sufficient for downstream work,
- and the unresolved issues do not materially endanger the next phase.
```

---
