## Save as: `docs/dev/product/framework_roadmap_v1.md`

# Framework Roadmap v1

## Purpose

This document defines the implementation roadmap for the framework itself.

---

# 1. Roadmap Logic

The framework must be built in the following order:

1. authority and taxonomy
2. kernel contract
3. module and project-pack contracts
4. runtime state and context-loading rules
5. schemas
6. validators
7. compiler
8. modules
9. reference implementation
10. tests and scoring

This order is intentional.

The framework must first know what it is before it can validate or compile anything.

---

# 2. Phase Breakdown

## Phase 0 — normalize docs
Deliver:
- docs split finalized
- legacy `.ai/` removed
- governance docs active

## Phase 1 — define the kernel
Deliver:
- kernel spec
- authority model
- required-files contract
- naming/load-order rules
- compatibility rules

## Phase 2 — define composition
Deliver:
- module contract
- project-pack spec
- runtime-state model
- context-loading spec
- context-compiler spec
- executable-governance spec

## Phase 3 — machine-readable contracts
Deliver:
- `.framework/` file model
- JSON Schemas
- docs inventory contract

## Phase 4 — build the kernel code
Deliver:
- loaders
- validators
- compiler
- reporting
- CLI commands

## Phase 5 — build core modules
Deliver:
- core kernel module
- TDD module
- BDD module
- DDD module
- API-first module
- web-app module

## Phase 6 — reference implementation
Deliver:
- Ardtire project pack
- Ardtire enabled modules
- Ardtire runtime state
- compiled contexts
- reference implementation docs

## Phase 7 — scoring and hardening
Deliver:
- scoring rubric execution
- full validator pass
- compiler pass
- reference implementation pass
- no unresolved authority ambiguity

---

# 3. Completion Standard

The roadmap is complete for v1 when:

- kernel is defined
- composition model is defined
- schemas exist
- validators exist
- compiler exists
- modules exist
- reference implementation exists
- tests exist
- scoring rubric can be applied honestly

---

# 4. Summary

The roadmap is intentionally front-loaded toward kernel definition and executable governance, because that is what prevents the framework from collapsing into unstructured documentation.