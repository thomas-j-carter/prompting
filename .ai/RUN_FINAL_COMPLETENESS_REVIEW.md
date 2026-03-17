FILE: `docs/ai/RUN_FINAL_COMPLETENESS_REVIEW.md`

```md
Use the attached prompt stack and perform a final implementation-completeness review pass.

Objective:
Review the current system state as a serious implementation artifact and identify what remains before it can credibly be described as strongly implemented.

In this run, do all of the following:
- review architecture coherence
- review repository coherence
- review domain/model coherence
- review API coherence
- review web integration coherence
- review testing coverage gaps
- review contract coherence gaps
- review documentation gaps
- review operational and deployment gaps
- review verification gaps

Then:
- implement the strongest remaining dependency-correct fixes that fit in this batch
- explicitly distinguish estimated completeness from verified completeness
- produce a final remaining-work list organized by severity and dependency order

Requirements:
- do not restate the whole project unnecessarily
- do not use vague language
- be precise about what is generated versus verified
- state assumptions explicitly where needed
- preserve coherence with prior decisions unless a change is explicitly justified

End with:
- what was completed
- updated estimated implementation completion
- updated verified completion, if any
- exact next step
- final remaining path to strong implementation completeness

Now begin.