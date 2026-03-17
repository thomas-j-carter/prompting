# FILE: `docs/ai/RUN_HARDENING_AUDIT.md`

Use the attached prompt stack and execute the Testing and Hardening task now.

Objective:
Audit the current implementation state and close the highest-risk gaps first.

In this run, begin with:
- a concise gap analysis
- the highest-risk correctness gaps
- the highest-risk auth/permission gaps
- the highest-risk contract coherence gaps
- the most important missing tests
- the most important documentation or environment gaps

Then immediately implement the strongest hardening batch you can.

Prioritize:
- unit tests for important domain rules
- integration tests for implemented API workflows
- contract tests for important endpoints
- e2e scaffolds or tests for critical flows
- OpenAPI/client consistency fixes
- env validation refinements
- logging/health/observability improvements
- CI workflow improvements where feasible
- docs/runbook improvements

Requirements:
- do not pretend the system is fully verified if it is not
- distinguish clearly between generated confidence and tested confidence
- prioritize meaningful hardening over decorative polish
- state assumptions explicitly
- distinguish estimated completion from verified completion

End with:
- what was completed
- updated estimated implementation completion
- updated verified completion, if any
- exact next step
- remaining gaps before claiming strong implementation completeness

Now begin.