## Save as: `docs/dev/framework/project_pack_spec_v1.md`

# Project Pack Specification v1

## Purpose

This document defines how a specific developer project is represented inside the framework.

The project pack is the place where the actual project being built becomes explicit.

---

# 1. Definition

A project pack is the framework’s formal representation of a specific project.

It contains the project’s:

- identity
- vision
- requirements
- architecture
- constraints
- stack decisions
- domain rules
- current decisions
- current open questions
- selected modules
- runtime working state

The project pack is the bridge between the general framework and a specific real system.

---

# 2. Required Project-Pack Components

Every project pack must include:

## 2.1 Project manifest
Machine-readable root project description.

## 2.2 Canonical project docs
Human-readable project truth in canonical DEV form.

## 2.3 Structured project registers
Machine-readable files for decisions, questions, constraints, and module enablement.

## 2.4 Runtime project state
Current task, phase, progress, blockers, handoff, and session state.

---

# 3. Required Human-Readable Project Pack Topics

Every serious project pack should define:

- project identity
- problem statement
- product vision
- scope
- core requirements
- architecture
- stack choices
- domain rules
- important invariants
- project-specific constraints
- current decisions
- current open questions

---

# 4. Required Machine-Readable Project Pack Files

At minimum:

- `project_pack.json`
- `decisions.json`
- `open_questions.json`
- `constraints.json`
- `enabled_modules.json`

These belong in the structured state layer and are validated by schema.

---

# 5. Relationship to the Framework

The framework kernel is general.
The project pack is specific.

The framework defines:
- how projects are represented

The project pack defines:
- what this actual project is

This distinction must remain clear.

---

# 6. Ardtire as Reference Project Pack

The v1 reference project pack is:

**Ardtire Society Civic Digital Governance System**

That pack will prove that the framework can represent a real, serious, multi-domain project rather than a toy application.

---

# 7. Summary

A project pack is the formal, framework-native representation of a real developer project.

Without project packs, the framework is only a generic shell.
With them, it becomes applicable to real work.