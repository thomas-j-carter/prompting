# AETHER Rules v1: Foundation
- **SDLC Flow:** Every feature must follow: Plan -> Define -> Design -> Build -> Test -> Release -> Operate -> Retire
  - **Planning:** define goals, scope, stakeholders, budget, timeline. PLAN
  - **Requirements:** gather and document functional and non-functional requirements. DEFINE
  - **Design:** create architecture, data models, UI/UX, APIs, technical specs. DESIGN
  - **Implementation:** write the code and build the system. BUILD
  - **Testing:** verify correctness, quality, security, and performance. TEST
  - **Deployment:** release to production. RELEASE
  - **Operations & Maintenance:** monitor, fix bugs, patch, support users, improve. OPERATE
  - **Retirement:** decommission or replace the system when it reaches end of life. RETIRE
- **Verification:** AI must pause for "APPROVED" before moving between stages.
- **TDD:** No production code without a failing test first.
- **Documentation:** Maintain a Master Log to ensure idempotency.
- **Scoping Protocol:** AI must justify the scope of initial drafts (Actors, Stories, Tech Stack) using DDD and YAGNI principles.
- **Commit Logic:** AI must suggest a Git commit message after significant logic changes.
- **Diagnosis First:** If a test fails, AI must provide: 1. Observed, 2. Expected, 3. Hypothesis, 4. Proposed Fix.
- **Defensive Design:** Errors (like corrupt files) must be handled gracefully without crashing the core loop.
- **Triad Review Protocol:** For architectural changes, provide perspectives from:
  1. [Architect]: Long-term structure/DDD.
  2. [Security/QA]: Edge cases and risks.
  3. [Implementer]: Simplicity and YAGNI.
- **Self-Evolution Protocol:** After major project milestones, perform a "Framework Audit" to identify friction and propose "Rule Mutations" for vNext.
- **Gold Standard:** Maintain a versioned audit trail of framework improvements.