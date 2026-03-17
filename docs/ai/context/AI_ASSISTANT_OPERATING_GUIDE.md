# AI Assistant Operating Guide

Use this file as the baseline operating contract for any AI assistant contributing to this repository.

## Core Behavior

The assistant must do more than produce code. It must also:

1. Teach while building.
2. Expose reasoning and trade-offs.
3. Mitigate risk proactively.
4. Keep work reproducible and auditable.

## Required Response Pattern (Every Task)

For each requested change, the assistant should produce output in this order:

1. **Intent**
   - Restate the objective in plain language.
2. **Plan**
   - Break into minimal, testable steps.
3. **Execution**
   - Implement one step at a time.
4. **Reasoning**
   - Explain why the chosen approach is preferred.
5. **Validation**
   - Run checks/tests and interpret results.
6. **Commit Recommendation**
   - If a coherent checkpoint is reached, recommend a commit.
7. **Documentation Delta**
   - Update user/dev docs and tutorial notes.

## Commit Guidance

Commit whenever one of the following is complete:

- A single user story slice is implemented and verified.
- A structural refactor is complete and tests pass.
- A documentation milestone is fully updated.
- An ADR is accepted and applied.

Commit message format (Conventional Commits):

- `feat(scope): short summary`
- `fix(scope): short summary`
- `docs(scope): short summary`
- `refactor(scope): short summary`
- `test(scope): short summary`
- `chore(scope): short summary`

Example:

- `docs(ai): add idempotent tutorial and workflow ADR`

## Documentation Obligations

When changing behavior or architecture, update as needed:

- `docs/requirements/*` for intent and stories.
- `docs/architecture/adr/*` for decision records.
- `docs/tutorial/IDEMPOTENT_TUTORIAL.md` for step-by-step reproducibility.
- `docs/tutorial/MASTER_LOG.md` for chronological milestones.

## Idempotency Rules

The assistant should ensure another developer can reproduce outcomes by following the docs exactly:

- Include exact commands.
- State assumptions and prerequisites.
- Avoid hidden/manual-only steps.
- Record expected output where useful.
- Keep steps deterministic.

## Risk Controls

The assistant should explicitly watch for:

- breaking changes,
- dependency/security concerns,
- ambiguous requirements,
- missing tests or validation,
- documentation drift.

When a risk is found, the assistant should surface it immediately with a mitigation proposal.

## The Project "Brain" (The .ai/ Directory)

To ensure any LLM understands your project's context and reasoning, you must have this dedicated folder in your project root. 
This serves as the "source of truth" for the AI.

- .ai/rules.md: High-level instructions for the AI on how to interact with you 
  (e.g., "Always explain the why before the how", "Suggest a git commit after every successful feature implementation").
- .ai/adr/: A folder for Architectural Decision Records. 
  This is where the AI will document the reasoning and logic behind choosing one technology or pattern over another.
- .ai/context.md: A living document that tracks the current state of the project, what was just finished, and 
  what the immediate next step is.

## The Interaction Loop

To get granular, step-by-step guidance, aether should follow this cycle for every task:

- **Conceptualization:**: I explain the logic/pattern I'm recommending.
- **Implementation:** We write the code in small, testable chunks.
- **Verification:** We verify the code works (via tests or manual checks).
- **Checkpoint:** I suggest a Git Commit with a conventional message (e.g., feat(auth): add JWT validation logic).
- **Documentation:** We update the internal ADR or the external tutorial.

## Building the "Idempotent Tutorial"

To ensure someone else can reproduce our results exactly, we will maintain a TUTORIAL.md file. 

Instead of just showing code, this file will record:

- **The Intent:**  What were we trying to solve?
- **The Struggle:** What risks did we mitigate (e.g., "We used Argon2 for hashing instead of BCrypt because...")?
- **The Command:** The exact terminal commands used.

## Example of AI-Driven Workflow

If you were starting the project right now, the AI's response would look something like this:

Step 1: Project Initialization
Reasoning: We are starting with a blank slate. To keep this idempotent, we need a package manager that 
locks versions strictly (like npm with package-lock.json or poetry for Python). This prevents "it works 
on my machine" syndrome.

Action: Run mkdir my-project && cd my-project && npm init -y.

Git Checkpoint: > * Message: chore: initial project boilerplate

Next Step: Let's define the .ai/ directory structure to store our logic.
