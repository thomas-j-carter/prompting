# FILE: `docs/ai/RUN_API_BATCH_01.md`

Use the attached prompt stack and execute the API Implementation task now.

Objective:
Generate the first serious canonical governance API implementation batch.

In this run, prioritize:
- apps/gov-api bootstrap
- route registration
- shared middleware
- error handling
- validation at boundaries
- health/readiness/version endpoints
- auth-context extraction scaffolding
- authorization/policy hook direction
- OpenAPI foundation
- initial typed client direction if feasible
- integration-test scaffolding

Then implement the first domain-aligned endpoints for:
- membership applications
- membership standing administration
- proposals

Requirements:
- routes must align to domain operations, not shallow generic CRUD if stronger semantics are available
- validation and error contracts must be explicit
- the governance API remains the canonical mutation layer
- state assumptions explicitly
- distinguish estimated completion from verified completion
- do not claim endpoints are tested unless actually verified

End with:
- what was completed
- updated estimated implementation completion
- updated verified completion, if any
- exact next step

Now begin.