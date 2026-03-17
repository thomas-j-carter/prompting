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
