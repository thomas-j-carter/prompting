## FILE `docs/README.md`

# Documentation

This repository maintains **two coordinated documentation sets**:

- **DOC_SET_DEV**: the canonical human-facing documentation for the product, project, and system
- **DOC_SET_AI**: the AI-operational documentation used to guide LLM-assisted planning, implementation, review, and handoff

These two sets serve different purposes and must not be confused.

---

## Documentation Sets

### `docs/dev/` — DOC_SET_DEV

This is the **canonical source of truth** for the project and product.

It contains the documentation that defines:

- what the product is
- what the system must do
- how the system is architected
- what decisions have been made
- how the system is tested, deployed, and operated

If a developer, architect, reviewer, or future maintainer needs to know what the project actually is, they should trust `docs/dev/`.

### `docs/ai/` — DOC_SET_AI

This is the **AI-operational working set**.

It contains documents used to help an AI system:

- understand repo context
- plan work
- break work into tasks
- continue implementation
- perform handoff
- follow repo-specific rules
- preserve implementation continuity

These documents are useful, but they are **not the authoritative source of product truth** unless explicitly promoted into `docs/dev/`.

---

## Authority Rule

If `docs/ai/` and `docs/dev/` ever conflict:

**`docs/dev/` wins.**

That rule is intentional and absolute unless a document is explicitly promoted from AI-operational status into canonical developer/project status.

---

## Recommended Top-Level Structure

```text
docs/
├── README.md
├── DOCUMENTATION_GOVERNANCE.md
├── ai/
│   ├── README.md
│   ├── context/
│   ├── prompts/
│   ├── tasks/
│   ├── plans/
│   ├── handoff/
│   ├── progress/
│   ├── rules/
│   └── tutorial/
└── dev/
    ├── README.md
    ├── requirements/
    ├── architecture/
    ├── adr/
    ├── testing/
    ├── deployment/
    ├── reference/
    └── setup/
```

---

## What Goes in `docs/dev/`

Use `docs/dev/` for canonical documentation such as:

* product vision
* user stories
* personas
* requirements
* domain model
* state machines
* permissions model
* security architecture
* backend architecture
* frontend architecture
* ADRs
* testing strategy
* deployment architecture
* environment/reference documentation

This is the stable documentation corpus that should describe the actual intended system.

---

## What Goes in `docs/ai/`

Use `docs/ai/` for AI-operational materials such as:

* implementation prompts
* AI rules and guardrails
* task files
* implementation order
* current context packs
* handoff notes
* progress ledgers
* repo summaries
* AI-oriented tutorials
* build instructions specifically written for AI continuation

This set may summarize or operationalize `docs/dev/`, but it should not become a shadow source of product truth.

---

## File Placement Rule

When creating a new document, ask:

### Is this defining the product/system/project itself?

Put it in `docs/dev/`.

### Is this helping an AI agent work on the repo?

Put it in `docs/ai/`.

### Is this a repo-wide documentation policy or taxonomy file?

Put it directly under `docs/`.

---

## Practical Rule of Thumb

If a document answers:

* “What is this system?”
* “How should this work?”
* “What decision did we make?”
* “What architecture are we building?”
* “What are the system invariants?”

then it belongs in **DOC_SET_DEV**.

If a document answers:

* “How should the AI continue from here?”
* “What should the AI build next?”
* “What files should the AI generate?”
* “How should the AI interpret the repo?”
* “What implementation prompt should the AI use?”

then it belongs in **DOC_SET_AI**.

---

## Documentation Governance

All documentation in this repository is governed by:

* `docs/DOCUMENTATION_GOVERNANCE.md`

Read that file before introducing new doc categories, moving documentation, or creating AI-operational documents that summarize canonical project truth.

---

## Summary

This repo uses a deliberate two-set documentation model:

* `docs/dev/` defines the system
* `docs/ai/` helps AI work on the system

That distinction is what keeps the repository understandable, durable, and resistant to documentation drift.
