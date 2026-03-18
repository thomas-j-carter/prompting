# Roadmap

## Phase 0 — Repository normalization

Goal: clean documentation structure and establish canonicality.

Deliverables:

* `docs/README.md`
* `docs/DOCUMENTATION_GOVERNANCE.md`
* `docs/dev/README.md`
* `docs/ai/README.md`
* remove legacy `.ai/`
* move docs into `docs/dev/` and `docs/ai/`

## Phase 1 — Framework kernel definition

Goal: define the non-optional core of the framework.

Deliverables:

* product identity
* kernel spec
* authority model
* required-files contract
* naming/load-order/compatibility rules
* module contract
* project-pack spec
* runtime-state model
* context-loading spec
* context-compiler spec
* scoring rubric

## Phase 2 — Machine-readable framework state and schemas

Goal: make the framework executable and validatable.

Deliverables:

* `.framework/` machine-readable config and runtime files
* `schemas/*.schema.json`
* schema catalog docs
* JSON manifests for kernel, project pack, modules, runtime state, context profiles

## Phase 3 — Core framework code

Goal: create the executable kernel.

Deliverables:

* Python package for framework CLI/kernel
* manifest loaders
* context resolver
* context compiler
* module resolver
* docs inventory builder
* compatibility checker
* repo validators

## Phase 4 — Executable governance

Goal: enforce repo rules automatically.

Deliverables:

* doc placement validator
* canonicality validator
* required-file validator
* broken-link checker
* module manifest validator
* conflict detector
* stale-AI-doc detector

## Phase 5 — Module system

Goal: make methodology and capability packs real.

Deliverables:

* module manifest spec
* base module loader
* enabled-modules config
* at least six example modules:

  * core-repo-kernel
  * methodology-tdd
  * methodology-bdd
  * methodology-ddd
  * capability-api-first
  * capability-web-app

## Phase 6 — Context compiler and working-context outputs

Goal: compile deterministic context packs for AI.

Deliverables:

* canonical context build
* implementation context build
* current-task context build
* handoff context build
* slim token-budget context build

## Phase 7 — Project-pack system

Goal: support arbitrary developer projects cleanly.

Deliverables:

* project-pack manifest
* decisions register
* open questions register
* project-specific docs location contract
* project bootstrapping scaffolds

## Phase 8 — Reference implementation

Goal: prove the framework on a real project.

Reference implementation:

* **Ardtire Society Civic Digital Governance System**

Deliverables:

* Ardtire project pack
* enabled modules
* compiled contexts
* example runtime state
* example canonical docs
* example AI-operational docs

## Phase 9 — Testing and completion scoring

Goal: make “100/100 for v1” measurable.

Deliverables:

* validator tests
* compiler tests
* module resolution tests
* reference implementation test pass
* scoring rubric applied
* unresolved-authority ambiguity = zero
