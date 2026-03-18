## Save as: `docs/dev/framework/runtime_state_model_v1.md`

# Runtime State Model v1

## Purpose

This document defines the runtime working-state layer of the framework.

The runtime state model exists so that an AI and a human collaborator can both know the current operational state of work without relying on ephemeral chat memory.

---

# 1. Why Runtime State Exists

The framework needs a structured answer to questions like:

- what is the current task?
- what phase are we in?
- what progress has been made?
- what blockers exist?
- what handoff is needed?
- what branch/session context is active?

Without structured runtime state, continuity collapses.

---

# 2. Required Runtime State Domains

The framework requires structured state for:

- current task
- current phase
- progress
- blockers
- handoff
- session state

These should live in `.framework/runtime/`.

---

# 3. Required Runtime Files

Minimum required files:

- `runtime_state.json`
- `current_task.json`
- `current_phase.json`
- `progress.json`
- `blockers.json`
- `handoff.json`
- `session_state.json`

---

# 4. Current Task

The current task file should represent:

- task ID
- task title
- task purpose
- owning phase
- inputs
- outputs expected
- current status
- dependencies
- related canonical docs
- related modules
- related reference implementation paths

---

# 5. Current Phase

The current phase file should represent:

- phase ID
- phase title
- phase purpose
- entry criteria
- exit criteria
- current status
- active workstreams

---

# 6. Progress

The progress file should represent:

- completed milestones
- in-progress items
- percent or stage progress if useful
- recent meaningful changes
- upcoming next items

---

# 7. Blockers

The blockers file should represent:

- blocker ID
- blocker type
- blocker description
- affected area
- severity
- owner
- resolution path
- current status

---

# 8. Handoff

The handoff file should represent:

- current state summary
- next recommended action
- important unresolved issues
- relevant files
- relevant context profile
- risks for next session

---

# 9. Session State

The session state file should represent:

- current branch
- current working stream
- current session type
- active context profile
- last update time
- current repo mode if relevant

---

# 10. Summary

Runtime state is not optional metadata.
It is a core operating layer of the framework.

Without it, AI continuity becomes guesswork.