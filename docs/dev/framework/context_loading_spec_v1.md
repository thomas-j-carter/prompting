## Save as: `docs/dev/framework/context_loading_spec_v1.md`

# Context Loading Specification v1

## Purpose

This document defines how context must be loaded for AI use.

The AI must not “just read everything.”

Context loading must be deterministic, layered, and profile-driven.

---

# 1. Context Loading Principle

A valid framework implementation must be able to answer:

- what is always loaded
- what is loaded based on project type
- what is loaded based on enabled modules
- what is loaded based on current task
- what is loaded based on current runtime state
- what is omitted for slim/token-constrained contexts

This must be explicit.

---

# 2. Load Layers

The framework defines the following context load layers.

## 2.1 Kernel layer
Always loaded.
Contains:
- kernel config
- governance rules
- canonical framework fundamentals

## 2.2 Project-pack layer
Loaded for the active project.
Contains:
- project identity
- requirements
- architecture
- constraints
- decisions
- open questions

## 2.3 Module layer
Loaded for enabled modules.
Contains:
- module rules
- module prompts
- module templates
- module context hooks

## 2.4 Runtime layer
Loaded from `.framework/runtime/`.
Contains:
- current task
- current phase
- progress
- blockers
- handoff
- session state

## 2.5 AI-operational overlay layer
Loaded as needed by context profile.
Contains:
- task docs
- plans
- handoff notes
- prompts
- continuity guidance

---

# 3. Context Profiles

The framework requires at least five context profiles:

- canonical
- implementation
- current-task
- handoff
- slim

Each profile must define:
- included layers
- inclusion rules
- exclusion rules
- max-depth preferences if needed
- output target type

---

# 4. Determinism Requirement

The same repo state and same profile selection must produce the same context load set.

This is a core requirement.

If context loading is ambiguous, the framework is broken.

---

# 5. Summary

Context loading is a deterministic assembly process, not an ad hoc reading strategy.

That is how the framework turns repository knowledge into usable working context.