## Save as: `docs/dev/README.md`

```markdown
# DOC_SET_DEV

This directory contains the **canonical human-facing documentation corpus** for the project.

It is the authoritative source of truth for the product, project, architecture, requirements, workflows, engineering decisions, and operational expectations of the system.

If another documentation set conflicts with this one, this one is authoritative unless an explicit governance decision states otherwise.

---

## Purpose

`docs/dev/` exists to document the actual system being built.

It should answer questions such as:

- What is the product?
- What problem does it solve?
- What are the requirements?
- What workflows and state models govern it?
- What architecture are we building?
- What are the major engineering decisions?
- How is the system tested, deployed, and operated?

This directory should remain intelligible to:

- developers
- architects
- reviewers
- maintainers
- future contributors
- future operators
- and any human who needs a reliable understanding of the real project

---

## Authority

This directory is the **canonical documentation set**.

That means:

- product truth belongs here
- system truth belongs here
- architectural truth belongs here
- formal engineering decisions belong here

AI-operational documents may derive from this set, but they do not replace it.

If `docs/ai/` and `docs/dev/` conflict:

**`docs/dev/` is authoritative.**

---

## Recommended Structure

```text
docs/dev/
├── README.md
├── requirements/
├── architecture/
├── adr/
├── testing/
├── deployment/
├── reference/
└── setup/
````

---

## Subdirectories

### `docs/dev/requirements/`

Use this directory for deep source-of-truth specification documents such as:

* vision
* personas
* user stories
* product principles
* MVP scope
* information architecture
* state machines
* permissions matrix
* domain model
* data entities
* workflow sequences
* API surface
* event model
* database schema blueprint

This is the detailed spec corpus.

### `docs/dev/architecture/`

Use this directory for implementation-facing architecture documents such as:

* backend architecture
* frontend architecture
* service boundaries
* module responsibilities
* security architecture
* trust boundaries
* authorization architecture
* integration architecture
* observability architecture
* runtime/system overview

This directory should translate requirements into build-oriented architecture.

### `docs/dev/adr/`

Use this directory for Architecture Decision Records.

ADRs should capture formal decisions such as:

* stack choices
* repository strategy
* architecture boundary decisions
* data ownership decisions
* security posture decisions
* integration decisions

### `docs/dev/testing/`

Use this directory for:

* testing strategy
* test matrix
* coverage expectations
* contract testing approach
* QA workflow guidance

### `docs/dev/deployment/`

Use this directory for:

* deployment topology
* environment strategy
* production architecture
* release flow
* operations/deployment requirements

### `docs/dev/reference/`

Use this directory for:

* environment variables
* constants
* integration reference
* external dependency reference
* conventions reference

### `docs/dev/setup/`

Use this directory for:

* local development setup
* bootstrapping instructions
* developer environment requirements

---

## File Naming Guidance

Use stable, descriptive, project-facing names.

Examples:

* `vision_v2.md`
* `user_stories_v1.md`
* `state_machines_v1.md`
* `backend_architecture_v1.md`
* `security_architecture_v1.md`

Prefer names that describe the subject, not the AI workflow that produced them.

---

## Versioning Guidance

Use version suffixes when the repository is intentionally preserving named versions of significant docs.

Examples:

* `_v1`
* `_v2`

Do not create unnecessary version sprawl. Promote stable documents when appropriate.

---

## Canonicality Rule

No product truth should exist only in `docs/ai/`.

If something is important enough to define the real system, it must live in `docs/dev/`.

Examples of things that must live here:

* membership model
* proposal lifecycle
* voting rules model
* permissions model
* current architectural decisions
* security model
* deployment model
* domain invariants

---

## Relationship to `docs/ai/`

`docs/ai/` may do any of the following:

* summarize `docs/dev/`
* operationalize `docs/dev/`
* translate `docs/dev/` into tasks
* sequence implementation work based on `docs/dev/`
* preserve AI working context derived from `docs/dev/`

But it must not silently replace or redefine `docs/dev/`.

---

## Recommended Authoring Standard

Documents in `docs/dev/` should aim to be:

* precise
* explicit
* readable
* stable
* implementation-relevant
* durable over time

They should not assume the reader already knows the chat history or the AI generation context.

---

## When to Add a New DEV Document

Add a document here when:

* the system needs a new canonical specification
* the architecture needs a formal description
* a major decision needs durable documentation
* a workflow, state model, or security rule must be made explicit
* the implementation would be materially safer with a stable written source of truth

---

## Summary

`docs/dev/` is the project’s authoritative documentation corpus.

It defines what the system is, how it should work, and how it is expected to be built, tested, operated, and maintained.

If it matters to the real product, it belongs here.