## Save as: `docs/dev/framework/kernel_spec_v1.md`

# Kernel Specification v1

## Purpose

This document defines the non-optional core of the framework.

The kernel is the mandatory substrate that every project using the framework must inherit.

If the kernel is missing, the framework is not present in any meaningful sense.

---

# 1. Definition

The kernel is the combination of:

- repository contract
- documentation taxonomy
- authority model
- context-layer model
- required-file contract
- load-order rules
- naming rules
- promotion rules
- and the machine-readable framework state layer

It is the foundation beneath all modules and all project packs.

---

# 2. Kernel Responsibilities

The kernel must define:

1. where canonical truth lives
2. where AI-operational guidance lives
3. where machine-readable state lives
4. how modules are discovered and loaded
5. how a project pack is located and interpreted
6. how runtime state is stored
7. how context is assembled
8. what files are required
9. how conflicts are resolved
10. how the repo is validated

---

# 3. Mandatory Kernel Layers

Every valid framework repo must contain all of the following layers.

## 3.1 Canonical documentation layer
Location:
- `docs/dev/`

Purpose:
- define the real framework and project truth

## 3.2 AI-operational documentation layer
Location:
- `docs/ai/`

Purpose:
- guide AI planning, execution, handoff, and continuity

## 3.3 Machine-readable state layer
Location:
- `.framework/`

Purpose:
- store structured manifests, runtime state, and context profiles

## 3.4 Schema layer
Location:
- `schemas/`

Purpose:
- validate machine-readable files

## 3.5 Executable layer
Locations:
- `src/`
- `scripts/`

Purpose:
- load, validate, compile, scaffold, and inspect the framework

## 3.6 Module layer
Location:
- `modules/`

Purpose:
- provide composable methodology and capability packs

## 3.7 Reference implementation layer
Location:
- `examples/`

Purpose:
- prove the framework on real projects

---

# 4. Kernel Repo Contract

A valid kernel repo must contain, at minimum:

- `README.md`
- `docs/README.md`
- `docs/DOCUMENTATION_GOVERNANCE.md`
- `docs/dev/README.md`
- `docs/ai/README.md`
- `.framework/kernel.json`
- `.framework/project/project_pack.json`
- `.framework/context_profiles/`
- `.framework/runtime/`
- `schemas/`
- `src/`
- `modules/`
- `scripts/`
- `tests/`

This required-file contract is elaborated elsewhere, but these are the foundational kernel locations.

---

# 5. Kernel Authority Model

The kernel enforces the following authority order:

1. governance rules
2. canonical DEV docs
3. structured machine state interpreted through schemas and canonical docs
4. AI-operational docs

This is a kernel invariant.

---

# 6. Kernel Context Layers

The kernel defines five mandatory context layers.

## 6.1 Canonical context
Deep truth about the framework and project.

## 6.2 Implementation context
The subset of context needed to build or modify the system.

## 6.3 Current-task context
The minimum context needed for the active task.

## 6.4 Handoff context
The context needed to continue safely in a new session or branch.

## 6.5 Slim context
A token-constrained context pack for narrower interactions.

These are not just conceptual. The kernel requires them as first-class context profiles.

---

# 7. Kernel Load-Order Principle

The kernel defines the deterministic load order:

1. kernel config
2. canonical DEV docs
3. project-pack manifest and project docs
4. enabled modules and module manifests
5. runtime state
6. AI-operational overlays
7. selected context profile compilation

This order is mandatory because later layers may refine or operationalize earlier ones, but may not silently replace canonical truth.

---

# 8. Kernel Naming Principle

The kernel requires:

- stable, descriptive names for canonical docs
- operational names for AI docs
- structured JSON names for machine-readable state
- version suffixes only where intentionally meaningful

This rule exists to preserve legibility for both humans and machines.

---

# 9. Kernel Promotion Rule

The kernel requires that AI-derived ideas become canonical only through explicit promotion.

An AI note, plan, or prompt output does not become kernel truth by accident.

Promotion requires:
- review
- normalization
- and placement into the canonical DEV corpus

---

# 10. Kernel Anti-Entropy Principle

The kernel exists to reduce repo entropy.

It must therefore make the following impossible or invalid:

- multiple hidden sources of truth
- AI-only truth silos
- undetected module conflicts
- runtime state with no schema
- arbitrary context loading
- modules with no contract
- documentation with no authority relationship

---

# 11. Kernel Completion Criterion

The kernel is complete only when all of the following exist:

- narrative spec
- required files
- machine-readable config
- schemas
- loaders
- validators
- tests
- at least one reference implementation using it

If those do not all exist, the kernel is not complete.

---

# 12. Summary

The kernel is the mandatory operating substrate of the framework.

It defines:
- where truth lives
- how the repo is structured
- how modules compose
- how context is built
- how rules are enforced
- and how the framework avoids collapsing into uncontrolled documentation sprawl