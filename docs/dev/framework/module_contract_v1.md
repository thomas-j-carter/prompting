## Save as: `docs/dev/framework/module_contract_v1.md`

# Module Contract v1

## Purpose

This document defines what a module is, what a module may contribute, how modules are loaded, and how module conflicts are handled.

Without this contract, “module” remains an idea rather than a real framework feature.

---

# 1. Definition

A module is a composable framework extension that contributes one or more of the following in a governed way:

- methodology knowledge
- capability-specific rules
- prompts
- templates
- docs
- context hooks
- compatibility declarations

A module is not just a folder of notes.

A valid module must have:
- a manifest
- a declared purpose
- declared compatibility information
- explicit contribution types

---

# 2. Required Module Identity Fields

Every module must declare:

- module ID
- module name
- module version
- module type
- module purpose
- module author/owner optional
- module status

Example module types:
- methodology
- capability
- platform
- policy
- integration

---

# 3. Required Module Manifest Capabilities

Every module manifest must be able to declare:

- dependencies
- optional dependencies
- conflicts
- files contributed
- prompts contributed
- rules contributed
- templates contributed
- context hooks
- load precedence
- merge behavior

Without these fields, module resolution is incomplete.

---

# 4. Dependencies

A module may depend on other modules.

Dependencies must be explicit and machine-readable.

Examples:
- `methodology-tdd` may depend on `core-repo-kernel`
- `capability-web-app` may depend on `capability-api-first`

The loader must reject unresolved required dependencies.

---

# 5. Conflicts

A module may conflict with another module when:

- they define incompatible rules
- they attempt to own the same contribution slot incompatibly
- they require mutually exclusive operating assumptions

Conflicts must be declared explicitly where known.

The framework must also support conflict detection beyond self-declared conflicts.

---

# 6. Contribution Types

A module may contribute any of the following:

## 6.1 Docs
Narrative docs that extend or specialize framework guidance.

## 6.2 Rules
Operational rules for AI or project behavior.

## 6.3 Prompts
Prompt templates or prompt fragments.

## 6.4 Templates
Scaffold files or project-pack additions.

## 6.5 Context hooks
Instructions for how the module should affect context loading or compilation.

## 6.6 Compatibility metadata
Rules about what may or may not compose with the module.

---

# 7. Merge and Precedence Rules

Modules must not merge arbitrarily.

The framework must define how multiple module contributions are combined.

The contract for each contribution should include one of the following merge modes:

- append
- override
- replace
- extend
- exclusive

A module may not silently override kernel truth.

A module may not silently override canonical project truth.

---

# 8. Context Hooks

A module may declare context hooks such as:

- always include these docs in implementation context
- include these rules when this module is enabled
- include these prompts when current task type matches X
- include these templates during project-pack scaffolding

These hooks must be deterministic and schema-valid.

---

# 9. Module Boundaries

A module may influence:
- implementation guidance
- methodology
- project scaffolding
- context assembly

A module may not:
- redefine kernel authority hierarchy
- replace canonical DEV truth without promotion
- mutate runtime state arbitrarily
- bypass validation

---

# 10. Module Lifecycle

A module should have lifecycle states such as:

- draft
- active
- deprecated
- archived

The loader may refuse or warn on deprecated/archived modules depending policy.

---

# 11. Required Module Files

Every module should contain, at minimum:

- `module.json`
- `README.md`
- `docs/module_overview.md`

And may additionally contain:
- `rules/`
- `prompts/`
- `templates/`

---

# 12. Summary

A module is a governed, schema-validated, composable extension unit of the framework.

It is real only when it has:
- identity
- purpose
- declared dependencies/conflicts
- declared contributions
- deterministic context behavior
- and enforceable merge/precedence rules