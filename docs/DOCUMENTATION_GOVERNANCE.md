## Save as: `docs/DOCUMENTATION_GOVERNANCE.md`

```markdown
# Documentation Governance

## Purpose

This document defines the documentation governance model for the repository.

Its purpose is to ensure that the framework remains:

- coherent
- canonical
- machine-compatible
- AI-usable
- developer-trustworthy
- and resistant to authority drift

This policy governs:

- documentation taxonomy
- authority hierarchy
- promotion rules
- placement rules
- duplication rules
- conflict resolution
- and maintenance expectations

---

# 1. Documentation Sets

The repository uses two primary documentation sets.

## 1.1 DOC_SET_DEV

Location:

- `docs/dev/`

Purpose:

- canonical human-facing documentation for the framework and the systems built with it

This is where actual product/system/project truth belongs.

## 1.2 DOC_SET_AI

Location:

- `docs/ai/`

Purpose:

- AI-operational guidance for planning, implementation, review, handoff, and continuation

This set is derived and operational unless explicitly promoted.

---

# 2. Authority Hierarchy

The authority order is:

1. `docs/DOCUMENTATION_GOVERNANCE.md`
2. `docs/dev/`
3. `.framework/` structured execution state, as interpreted through canonical DEV docs and schemas
4. `docs/ai/`

In plain terms:

- governance rules govern everything
- DEV docs define the intended system
- structured machine state must not contradict canonical DEV truth
- AI docs are useful but non-canonical by default

---

# 3. Conflict Rule

If `docs/ai/` conflicts with `docs/dev/`:

**`docs/dev/` wins.**

If `.framework/` state appears to conflict with `docs/dev/`, that is treated as a repo consistency error that must be resolved.

---

# 4. Canonicality Rule

No real project or framework truth may exist only in `docs/ai/`.

If a document defines something materially real about:

- the kernel
- the module contract
- the project pack
- the runtime state model
- the architecture
- the requirements
- the scoring rubric
- the reference implementation

then it must exist in `docs/dev/`.

---

# 5. Placement Rule

## Put files in `docs/dev/` if they define:
- what the framework is
- what the system is
- what must be true
- what architecture is intended
- what the requirements are
- what the rules are

## Put files in `docs/ai/` if they define:
- how the AI should continue
- what the AI should do next
- how a current task is sequenced
- how a handoff should occur
- how prompts should be applied

## Put structured machine state in `.framework/` if it must be:
- parsed
- validated
- compiled
- loaded deterministically
- enforced by code

## Put schemas in `schemas/` if they define:
- machine-readable contracts
- manifest formats
- runtime state structures
- compiled context structures

---

# 6. Anti-“Docs All the Way Down” Rule

A new framework concept is not considered complete merely because it has a Markdown document.

A concept is considered implemented only when the appropriate combination of the following exists:

- canonical doc
- machine-readable manifest or state file
- schema
- loader
- validator
- compiler or scaffold if relevant
- tests where relevant
- reference-implementation evidence where relevant

This rule is central to the framework.

---

# 7. Promotion Rule

A document or concept may move from `docs/ai/` to `docs/dev/`, but only through explicit promotion.

Promotion requires:

1. the content is important enough to define canonical truth
2. the content is reviewed for clarity and stability
3. the content is rewritten or normalized if necessary
4. the canonical version is placed in `docs/dev/`

AI documents do not become canonical merely by being useful.

---

# 8. Derivation Rule

`docs/ai/` may derive from:

- `docs/dev/`
- `.framework/`
- module manifests
- runtime state
- compiled contexts

But it may not silently redefine them.

AI documents should be treated as operational translations, not constitutional replacements.

---

# 9. Duplication Rule

Duplication is allowed only when the authority relationship is clear.

Example of good duplication:
- canonical kernel spec in `docs/dev/framework/kernel_spec_v1.md`
- AI task pack in `docs/ai/tasks/CURRENT_TASK_KERNEL.md`

Example of bad duplication:
- two files in different places both pretending to be the authoritative kernel spec

---

# 10. Required Header Convention for AI Docs

AI-operational documents should include a header block like:

```markdown
Status: derived
Authority: non-canonical
Derived from:
- docs/dev/...
- .framework/...
Purpose: ...
Last updated: YYYY-MM-DD
````

This header is strongly recommended for every AI-operational file.

---

# 11. Required Header Convention for DEV Docs

Canonical DEV docs should clearly state:

* title
* purpose
* scope
* audience
* version/status if useful

This keeps the DEV corpus readable and stable.

---

# 12. Machine-Readable Priority Rule

When a concept has both:

* a canonical narrative specification
* and a machine-readable implementation contract

both must remain aligned.

Examples:

* `docs/dev/framework/module_contract_v1.md`
* `schemas/module_manifest.schema.json`

If they diverge, the repo is in an invalid state and must be corrected.

---

# 13. Review Rule

Changes to any of the following should trigger review of related artifacts:

* kernel spec
* module contract
* project-pack spec
* runtime-state model
* context-loading rules
* compiler behavior
* schema contracts
* validators
* reference implementation assumptions

This is especially important because the framework is intentionally composable.

---

# 14. Maintenance Rule

The repository should be maintained so that:

* no stale AI documents continue to describe superseded truth
* no required files go missing silently
* no module manifest violates the contract
* no compiled context is built from invalid or contradictory inputs
* no unresolved authority ambiguity remains

---

# 15. Final Governance Principle

The framework is built on a simple principle:

**canonical truth, structured machine state, and AI-operational guidance must reinforce one another without becoming interchangeable.**

That is the governing doctrine for this repository.

