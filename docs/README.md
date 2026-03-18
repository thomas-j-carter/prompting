## Save as: `docs/README.md`

````markdown
# Documentation

This repository uses a two-set documentation model:

- **DOC_SET_DEV**: canonical project, product, and system truth
- **DOC_SET_AI**: AI-operational planning, execution, and continuity materials

This distinction is mandatory.

---

## Purpose

The purpose of this documentation structure is to support a composable, repo-native framework for AI-assisted software delivery without allowing:

- documentation drift
- multiple conflicting sources of truth
- AI-only knowledge silos
- or “docs all the way down” without executable enforcement

---

## Top-Level Documentation Model

```text
docs/
├── README.md
├── DOCUMENTATION_GOVERNANCE.md
├── ai/
└── dev/
````

### `docs/dev/`

This is the canonical human-facing documentation corpus.

Use it for:

* product identity
* requirements
* architecture
* ADRs
* testing strategy
* deployment model
* reference and setup docs
* framework specifications

### `docs/ai/`

This is the AI-operational documentation corpus.

Use it for:

* prompts
* plans
* tasks
* handoff notes
* progress ledgers
* AI rules
* continuity/context packs

---

## Authority Rule

If `docs/ai/` and `docs/dev/` ever conflict:

**`docs/dev/` is authoritative.**

That rule is intentional and non-negotiable unless a canonical promotion decision is made.

---

## Relationship to `.framework/`

The repository also includes a machine-readable framework layer:

```text
.framework/
```

That directory contains structured state and manifest files used by:

* loaders
* validators
* module resolution
* context compilation
* runtime state tracking

The relationship is:

* `docs/dev/` = canonical human/system truth
* `docs/ai/` = AI-operational derived guidance
* `.framework/` = machine-readable execution layer

These three layers work together.

---

## Relationship to `schemas/`

The `schemas/` directory contains JSON Schemas that make the framework executable and validateable.

These schemas define the shape of:

* kernel config
* module manifests
* project packs
* runtime state
* context profiles
* compiled context outputs

---

## Relationship to `modules/`

The `modules/` directory contains composable methodology and capability packs that can extend the framework in controlled ways.

Examples:

* TDD
* BDD
* DDD
* API-first
* event-driven
* web-app conventions

Modules may contribute:

* docs
* prompts
* rules
* templates
* structured manifests

But module behavior is governed by the kernel and validated through schemas and scripts.

---

## Relationship to `examples/`

The `examples/` directory contains reference implementations that prove the framework can work on real projects.

The primary v1 reference implementation is:

* `examples/ardtire-society-civic-digital-governance-system/`

---

## Key Rule

This repository is **not** intended to become a pile of markdown files with no execution model.

Accordingly, every major documentation concern must eventually connect to one or more of:

* a schema
* a manifest
* a validator
* a loader
* a compiler
* a scaffold
* a test
* a reference implementation

That is how the repository avoids becoming “docs all the way down.”

---

## Governance

Documentation placement, canonicality, promotion, and conflict rules are governed by:

* `docs/DOCUMENTATION_GOVERNANCE.md`

Read that file before introducing new documentation categories or changing the authority model.

---

## Summary

This repository treats documentation as part of a larger system:

* canonical truth in `docs/dev/`
* AI-operational guidance in `docs/ai/`
* machine-readable state in `.framework/`
* executable contracts in `schemas/`
* composable extensions in `modules/`
* proof through `examples/`

That is the documentation model for the framework.

