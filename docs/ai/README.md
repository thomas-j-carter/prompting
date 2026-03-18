## Save as: `docs/ai/README.md`

```markdown
# DOC_SET_AI

This directory contains the **AI-operational documentation corpus** for the repository.

Its purpose is to help GPT/LLM/AI systems understand the repository, continue work coherently, follow repository rules, and translate the canonical documentation into implementation plans, tasks, and build actions.

This documentation set is useful and important, but it is **not canonical product truth** unless a document is explicitly promoted into `docs/dev/`.

---

## Purpose

`docs/ai/` exists to support AI-assisted development.

It should answer questions such as:

- What is the current repo context?
- What should the AI build next?
- What sequence should the AI follow?
- What rules should the AI obey while generating code or docs?
- What implementation tasks are currently active?
- What handoff context does the next AI session need?
- What progress has already been made?

This directory is operational in nature.

---

## Authority

Documents in `docs/ai/` are generally:

- derived
- operational
- planning-oriented
- implementation-oriented
- non-canonical

If a document in `docs/ai/` conflicts with a canonical document in `docs/dev/`, then:

**`docs/dev/` wins.**

---

## Recommended Structure

```text
docs/ai/
├── README.md
├── context/
├── prompts/
├── tasks/
├── plans/
├── handoff/
├── progress/
├── rules/
└── tutorial/
````

---

## Subdirectories

### `docs/ai/context/`

Use for AI-readable context materials such as:

* repo summaries
* current architecture summaries
* project context packs
* current tree snapshots
* environment and layout summaries
* continuity notes

### `docs/ai/prompts/`

Use for:

* master implementation prompts
* specialized build prompts
* prompt stacks
* reusable AI instructions

### `docs/ai/tasks/`

Use for:

* current task files
* domain-specific work packets
* scoped implementation tasks
* phase-based task documents

### `docs/ai/plans/`

Use for:

* implementation order
* phased build plans
* milestone plans
* sequencing documents
* roadmap-to-code translation docs

### `docs/ai/handoff/`

Use for:

* current state handoff files
* branch/session handoff notes
* what remains to be done
* risks and open questions for the next session

### `docs/ai/progress/`

Use for:

* implementation ledgers
* build progress reports
* completion status documents
* master logs

### `docs/ai/rules/`

Use for:

* AI coding rules
* repository constraints for AI
* generation guardrails
* AI operating policies for the repo

### `docs/ai/tutorial/`

Use for:

* AI-oriented tutorials
* reproducible build/tutorial workflows
* idempotent repo construction instructions
* guided continuation procedures

---

## Required Rule

No document in `docs/ai/` should become the only place where product truth lives.

If an AI-facing file defines something real about the system, that same truth must also exist in `docs/dev/` unless it has not yet been promoted and is explicitly marked as provisional.

---

## Recommended Header Convention for AI Documents

AI-facing documents should include a header block like:

```markdown
Status: derived
Authority: non-canonical
Derived from:
- docs/dev/requirements/...
- docs/dev/architecture/...
Last updated: YYYY-MM-DD
Purpose: ...
```

This helps prevent ambiguity.

---

## Typical Uses

A document in `docs/ai/` may:

* summarize canonical architecture docs for an LLM
* convert requirements into task order
* define what batch of files to implement next
* describe how an AI should continue a partially built repo
* record a current implementation checkpoint
* provide a prompt bundle for autonomous generation

That is healthy.

A document in `docs/ai/` should not silently redefine:

* permissions model
* membership model
* proposal lifecycle
* voting rules
* architecture decisions
* deployment architecture

unless that redefinition is promoted into `docs/dev/`.

---

## Promotion Rule

If a document or insight created in `docs/ai/` becomes important enough to define the actual project, it must be promoted into `docs/dev/`.

That promotion should be:

* explicit
* intentional
* reviewed
* and documented

---

## Relationship to `docs/dev/`

Think of the relationship this way:

* `docs/dev/` defines the system
* `docs/ai/` helps AI work on the system

That distinction should remain clear in both naming and placement.

---

## File Naming Guidance

Use operational names here.

Examples:

* `MASTER_IMPLEMENTATION_PROMPT.md`
* `PROJECT_CONTEXT.md`
* `ARCHITECTURE_SUMMARY.md`
* `FILE_IMPLEMENTATION_ORDER.md`
* `CURRENT_TASK_API_IMPLEMENTATION.md`
* `HANDOFF_CURRENT_STATE.md`
* `IMPLEMENTATION_STATUS.md`
* `AI_RULES.md`

These names should communicate that the files are workflow-oriented rather than canonical product definitions.

---

## Summary

`docs/ai/` is the repository’s AI-operational documentation set.

It is meant to help GPT/LLM systems understand context, plan work, continue implementation, and preserve continuity.

It is valuable, but it is not the canonical source of system truth.

That role belongs to `docs/dev/`.

````

---
