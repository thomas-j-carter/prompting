## FILE: `docs/DOCUMENTATION_GOVERNANCE.md`

# Documentation Governance

## Purpose

This document defines the documentation governance policy for this repository.

Its purpose is to establish:

- the documentation taxonomy
- the distinction between canonical and non-canonical documentation
- file placement rules
- naming and versioning conventions
- authority precedence
- anti-drift rules
- promotion rules between documentation sets
- and maintenance expectations

This policy exists so that the repository can support both human-driven and AI-assisted development without losing clarity or creating conflicting sources of truth.

---

# 1. Documentation Sets

This repository uses **two coordinated documentation sets**.

## 1.1 DOC_SET_DEV

Location:

- `docs/dev/`

Purpose:

- canonical human-facing documentation for the product, project, and system

Examples:

- requirements
- architecture
- ADRs
- testing strategy
- deployment architecture
- environment/reference documentation
- setup guidance

This set is the authoritative description of the real system.

## 1.2 DOC_SET_AI

Location:

- `docs/ai/`

Purpose:

- AI-operational documentation used to guide planning, implementation, continuation, review, and handoff

Examples:

- prompts
- task files
- implementation order
- handoff notes
- progress logs
- context packs
- AI rules

This set is operational and derived unless explicitly promoted.

---

# 2. Authority Hierarchy

The authority hierarchy is:

1. `docs/DOCUMENTATION_GOVERNANCE.md`
2. `docs/dev/` canonical documentation
3. `docs/ai/` derived operational documentation

In plain terms:

- repo-wide documentation governance rules apply to all docs
- canonical project/system truth lives in `docs/dev/`
- `docs/ai/` may summarize or operationalize canonical truth, but does not outrank it

---

# 3. Conflict Rule

If `docs/ai/` and `docs/dev/` conflict:

**`docs/dev/` is authoritative.**

This rule is absolute unless a document has been explicitly promoted from `docs/ai/` into `docs/dev/`.

---

# 4. Canonicality Rule

No project-defining truth may exist only in `docs/ai/`.

If a document defines something real about the product or system, it must eventually exist in `docs/dev/`.

This includes, but is not limited to:

- membership rules
- proposal lifecycle
- state machines
- permissions model
- architecture boundaries
- security model
- deployment architecture
- testing expectations
- domain invariants

---

# 5. Placement Rules

## 5.1 Put a file in `docs/dev/` if it answers:

- What is the system?
- What must it do?
- How does it work?
- What are the requirements?
- What architecture are we building?
- What engineering decisions are authoritative?
- What is the canonical workflow or state model?

## 5.2 Put a file in `docs/ai/` if it answers:

- How should the AI continue from here?
- What should be implemented next?
- What implementation prompt should be used?
- What context does the AI need?
- What tasks remain?
- What handoff or progress record is needed?

## 5.3 Put a file directly under `docs/` if it is:

- a repo-wide docs index
- a repo-wide documentation policy
- a taxonomy/governance file affecting both DEV and AI sets

---

# 6. Canonical Subtree Definitions

## 6.1 `docs/dev/requirements/`

Use for deep source-of-truth specification documents.

Examples:

- vision
- personas
- user stories
- product principles
- MVP scope
- information architecture
- state machines
- permissions matrix
- domain model
- workflow sequences
- API surface
- event model
- schema blueprint

## 6.2 `docs/dev/architecture/`

Use for implementation-facing architecture documents.

Examples:

- backend architecture
- frontend architecture
- service boundaries
- security architecture
- authorization model
- trust boundaries
- module responsibilities
- integration architecture
- observability architecture

## 6.3 `docs/dev/adr/`

Use for architecture decision records.

## 6.4 `docs/dev/testing/`

Use for testing strategy and QA-oriented documentation.

## 6.5 `docs/dev/deployment/`

Use for deployment and operations architecture.

## 6.6 `docs/dev/reference/`

Use for stable reference materials.

## 6.7 `docs/dev/setup/`

Use for local/dev environment setup guidance.

---

# 7. AI-Operational Subtree Definitions

## 7.1 `docs/ai/context/`

Use for AI-readable project/repo context packs.

## 7.2 `docs/ai/prompts/`

Use for prompt artifacts.

## 7.3 `docs/ai/tasks/`

Use for implementation task files.

## 7.4 `docs/ai/plans/`

Use for sequencing and milestone planning.

## 7.5 `docs/ai/handoff/`

Use for continuation and session handoff materials.

## 7.6 `docs/ai/progress/`

Use for progress ledgers and implementation status logs.

## 7.7 `docs/ai/rules/`

Use for AI operating constraints.

## 7.8 `docs/ai/tutorial/`

Use for AI-oriented tutorials and build procedures.

---

# 8. File Naming Rules

## 8.1 DEV documents

Use stable, project-facing names.

Examples:

- `vision_v2.md`
- `state_machines_v1.md`
- `backend_architecture_v1.md`

## 8.2 AI documents

Use operational, workflow-facing names.

Examples:

- `MASTER_IMPLEMENTATION_PROMPT.md`
- `CURRENT_TASK_WEB_APP.md`
- `HANDOFF_CURRENT_STATE.md`
- `IMPLEMENTATION_STATUS.md`

---

# 9. Versioning Rules

## 9.1 Use version suffixes deliberately

Version suffixes such as `_v1` and `_v2` are appropriate when:

- preserving named iterations
- comparing alternative mature drafts
- freezing specific versions intentionally

## 9.2 Do not create unnecessary version sprawl

Once a document has stabilized, prefer promoting it or replacing prior unstable drafts rather than creating endless suffix chains.

---

# 10. Document Header Rules

## 10.1 Recommended header for DEV documents

DEV documents should ideally include:

- title
- purpose
- scope
- intended audience
- version/status where useful

## 10.2 Required-style guidance for AI documents

AI documents should include a header that makes their status explicit.

Recommended fields:

- `Status: derived`
- `Authority: non-canonical`
- `Derived from: ...`
- `Purpose: ...`
- `Last updated: ...`

This helps prevent ambiguity and future misuse.

---

# 11. Promotion Rule

A document or idea may move from `docs/ai/` to `docs/dev/`, but only by explicit promotion.

Promotion means:

1. the content has become important enough to define the real project
2. the content is reviewed and considered stable enough to be canonical
3. the content is rewritten or normalized as needed for human-facing clarity
4. the canonical version is placed in `docs/dev/`

A file should not quietly become canonical just because it exists in `docs/ai/`.

---

# 12. Derivation Rule

`docs/ai/` may derive from `docs/dev/` in the following ways:

- summarization
- sequencing
- task decomposition
- prompt translation
- continuity packs
- implementation checklists
- build-order planning

That is encouraged.

What is not allowed is silent redefinition of canonical system truth.

---

# 13. Anti-Drift Rules

To prevent documentation drift:

## Rule 1
If an AI document changes the intended behavior of the system, the canonical DEV document must be updated too.

## Rule 2
If a canonical DEV document changes, any AI-operational document derived from it should be reviewed for staleness.

## Rule 3
Do not maintain two independent canonical definitions of the same concept.

## Rule 4
Where possible, AI docs should cite the DEV docs they derive from.

## Rule 5
Duplicated material must have a clear authority relationship.

---

# 14. Duplicate-Topic Policy

Sometimes both `docs/dev/` and `docs/ai/` may contain documents about the same topic.

That is acceptable only if the relationship is clear.

Example:

- `docs/dev/requirements/state_machines_v1.md` = canonical system lifecycle specification
- `docs/ai/tasks/CURRENT_TASK_VOTING_IMPLEMENTATION.md` = AI work packet derived from that lifecycle specification

This is healthy duplication because one is canonical and the other is operational.

What is not acceptable is two files that both pretend to be the canonical lifecycle specification.

---

# 15. ADR Rule

Formal architecture decisions should live in `docs/dev/adr/`.

If an AI session proposes a major architecture decision, it should not be treated as final until captured as:

- an ADR
- or an updated canonical architecture document in `docs/dev/`

---

# 16. Review and Maintenance Rule

Documentation should be maintained as part of system design, not as an afterthought.

The repository should periodically review:

- whether `docs/ai/` has become stale relative to `docs/dev/`
- whether important truths still live only in AI-operational files
- whether new categories need formal homes
- whether documents should be promoted, archived, or consolidated

---

# 17. Migration Rule

When reorganizing docs:

1. preserve canonicality
2. preserve authority hierarchy
3. avoid silent meaning changes during file moves
4. keep redirects or notes where useful during transition
5. prefer structural clarity over temporary convenience

---

# 18. Practical Governance Summary

The governing model is simple:

- `docs/dev/` defines the system
- `docs/ai/` helps AI work on the system
- `docs/ai/` may derive from `docs/dev/`
- `docs/ai/` may not become the only home of product truth
- if there is conflict, `docs/dev/` wins

---

# 19. Final Rule

If a future contributor is unsure where a new document belongs, use this decision test:

### Is it defining the real project or product?
Put it in `docs/dev/`.

### Is it helping an AI continue work on the project?
Put it in `docs/ai/`.

### Is it governing the docs system itself?
Put it under `docs/`.

That is the repository documentation governance policy.
