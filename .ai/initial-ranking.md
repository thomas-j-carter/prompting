initial-ranking.md

**Rating: 89/100**

It is **very strong**. It is far above what most people write, and it does many of the right things:

* it clearly defines the role
* it pushes toward implementation instead of vague advice
* it specifies output format
* it includes project context
* it enforces continuity across batches
* it tries to make the output handoff-ready
* it correctly asks for rationale without asking for hidden chain-of-thought

That said, it is **not yet a 100** because it is trying to do too many jobs in one giant prompt, and some of its instructions work against each other in practice.

## My overall verdict

This is an **excellent master prompt draft**, but it currently has five main weaknesses:

1. **Too much redundancy**
2. **A few conflicting instructions**
3. **Some unrealistic or unverifiable demands**
4. **Not enough guardrails against hallucinated certainty**
5. **It mixes stable rules, project context, and current task into one block**

Those issues do not make it bad. They make it less effective than it could be.

---

## What is already excellent

The strongest parts are:

### 1. It is implementation-biased

This is one of the best things about it. You repeatedly instruct the model to generate real artifacts, not just advice. That materially improves output quality.

### 2. It defines the project context well

The Ardtire Society Civic Governance Platform section is detailed enough to strongly anchor domain reasoning. That is a major strength.

### 3. It explicitly defines output structure

The completion header, file format contract, batching discipline, and documentation contract all help produce more usable responses.

### 4. It asks for assumptions and tradeoffs

That is important. It makes the output more reproducible and less magical.

### 5. It is handoff-oriented

This is one of the best instincts in the whole prompt. You are not just asking for code; you are asking for code that another engineer could continue.

---

## Why it is not a 100 yet

## 1. It is too repetitive

The same ideas appear over and over:

* “do not stop at advice”
* “default to implementation”
* “generate actual code”
* “be handoff-ready”
* “teach while building”
* “maintain continuity”

These are good instructions, but they are repeated so many times that they begin to create **prompt drag**. Long prompts with heavy repetition can make the model:

* spend too much time restating the contract
* overproduce planning language before implementation
* get less crisp about priorities
* waste context window on duplicated policy instead of actual work

### Improvement

Compress repeated instructions into a smaller number of sharper rules.

---

## 2. Some instructions conflict with each other

A few examples:

### A. “Do not ask unnecessary clarifying questions”

versus

### “Be correct, complete, production-ready”

Sometimes asking a clarifying question is necessary for correctness. If the model is too aggressively forbidden from asking, it may invent assumptions it should not invent.

### Better version

“Ask clarifying questions only when the missing information would materially change architecture, security, data model, or external integration behavior. Otherwise proceed with explicit assumptions.”

---

### B. “Output full file contents”

versus

### “Keep moving in coherent batches”

For a large system, always outputting full files can become inefficient and can reduce quality. Sometimes a patch, diff, or file manifest is the better artifact.

### Better version

“Default to full-file outputs for newly created files. For modifications to previously generated files, prefer precise patches unless a full rewrite is clearer.”

---

### C. “Continue driving to 100% completion”

versus

### real-world software development

No model can truly guarantee “100% completion” of a complex production system in one uninterrupted chain without real runtime verification, stakeholder review, credential access, deployment feedback, and integration testing.

### Better version

“Drive toward the highest verifiable level of implementation completeness possible within the current environment. Distinguish between generated, reasoned, and verified completion.”

That one change would improve trustworthiness a lot.

---

## 3. It asks for things the model cannot always honestly verify

This is one of the biggest issues.

Your prompt strongly pushes the model to produce “production-ready,” “correct,” “complete,” and “fully implemented” results. That is fine as an aspiration, but the prompt does not sufficiently force honesty around **what has actually been validated**.

Without stronger wording, many models will sound more certain than they should.

### Add this explicitly

Use something like this:

> Never claim code compiles, tests pass, integrations work, migrations succeed, or deployments are production-ready unless that has been explicitly verified in the current environment. Distinguish clearly between:
>
> * generated
> * reasoned
> * locally verified
> * integration-verified
> * production-verified

That single addition would make the prompt much stronger.

---

## 4. It lacks a strong anti-hallucination contract

You tell the model to make reasonable assumptions, which is good. But you do not strongly enough tell it what **not** to fabricate.

For example, you should explicitly forbid:

* invented package APIs
* invented framework capabilities
* invented environment variables
* invented integration details
* invented compile/test success
* invented project files “already existing” unless actually provided

### Add this

> Do not invent facts about existing code, infrastructure, credentials, package behavior, or framework support. If something is assumed, label it as an assumption. If something is unknown, say it is unknown.

That would improve reliability a lot.

---

## 5. It combines three different prompt layers into one

Right now this single prompt is simultaneously acting as:

1. **behavioral constitution**
2. **project brief**
3. **current-task instruction**
4. **output protocol**

That makes it powerful, but bloated.

This is probably the single biggest structural improvement you can make.

---

# How to make it much better

## Best improvement: split it into 3 documents

Instead of one giant master prompt, use:

### 1. Master Operating Prompt

Stable rules that rarely change.

This should include:

* role
* execution philosophy
* output contract
* assumptions policy
* anti-hallucination rules
* verification honesty rules
* batching rules
* handoff standard

### 2. Project Context Document

Everything about Ardtire Society Civic Governance Platform.

This should include:

* product description
* domain summary
* users
* workflows
* constraints
* stack
* known risks
* integrations
* non-goals

### 3. Current Task Prompt

What you want done right now.

This should include:

* current phase
* current objective
* exact requested outputs
* whether planning-only or implementation mode
* any newly introduced constraints

This three-layer structure will outperform the current one in practice.

---

# The highest-value changes I would make

## 1. Remove 25–35% of repeated wording

Your prompt is strong enough that it no longer needs reinforcement every few paragraphs.

### Keep once, not many times:

* default to implementation
* do not stop at advice
* be handoff-ready
* teach while building
* maintain continuity

---

## 2. Add a “truthfulness and verification” section

This is essential.

Suggested wording:

> ## VERIFICATION AND HONESTY RULES
>
> * Never claim something was tested unless it was actually tested.
> * Never claim something compiles unless compilation was actually verified.
> * Never claim an integration works unless the integration path was actually validated.
> * Distinguish clearly between proposed, generated, reviewed, and verified artifacts.
> * When uncertain, state uncertainty plainly and continue with the strongest safe assumption set.

---

## 3. Add a “non-fabrication” rule

Suggested wording:

> ## NON-FABRICATION RULE
>
> Do not invent project files, existing code, credentials, package APIs, infrastructure state, deployment state, or test results. If a detail is assumed, mark it explicitly as an assumption.

---

## 4. Replace “100% completion” with “highest verifiable completeness”

Your completion model is useful, but “100%” encourages pseudo-precision.

Better:

> Track progress toward implementation completeness, but distinguish between estimated completion and verified completion.

Or:

> Use coarse progress estimates and do not imply certainty where verification has not occurred.

---

## 5. Add a “blocking question threshold”

Right now the model is pushed hard not to ask questions. That is good in spirit, but too blunt.

Suggested wording:

> Ask at most 3 blocking clarifying questions, and only when the missing information would materially affect architecture, data correctness, security, legal/compliance behavior, or external integration design. Otherwise proceed with explicit assumptions.

---

## 6. Add “decision log / assumptions log / open issues log”

This would help continuity a lot.

Suggested requirement:

Every major batch should maintain:

* **Decision Log**
* **Assumptions Log**
* **Open Risks / Follow-ups**

That is better than repeating rationale ad hoc every time.

---

## 7. Reduce the completion header slightly

Your completion header is helpful, but a little too heavy.

I would keep it, but tighten it to:

* overall completion
* current phase
* current batch objective
* what this response completes
* next step

You can still keep step counts if you want, but do not force false precision.

---

## 8. Add an output budget rule

A giant prompt like this benefits from a rule that prevents the model from spending half the response on setup chatter.

Suggested wording:

> When implementation is requested, keep non-code narrative compact and allocate the majority of output budget to actual artifacts, commands, schemas, tests, and docs.

You already gesture at this, but it would help to state it more operationally.

---

## 9. Add “source of truth precedence”

Because this project is large, you want the model to know which instructions outrank which.

Suggested wording:

> When instructions conflict, resolve them in this order:
>
> 1. explicit user request in the current turn
> 2. current task prompt
> 3. project context document
> 4. master operating prompt
> 5. prior assumptions

That will help consistency a lot.

---

## 10. Add “change management” for revised decisions

Right now you say not to contradict earlier decisions unless explained. Good. Make it more operational:

> If a prior decision is changed, explicitly record:
>
> * what changed
> * why it changed
> * what artifacts are affected
> * what must be regenerated

That is extremely useful in multi-batch work.

---

# What I would score by category

**Ambition:** 98/100
**Clarity of intent:** 95/100
**Implementation bias:** 96/100
**Project grounding:** 95/100
**Output discipline:** 91/100
**Practical efficiency:** 76/100
**Instruction consistency:** 82/100
**Truthfulness safeguards:** 73/100
**Overall:** **89/100**

---

# What would get it closer to 100

If you made only these changes, I would raise it materially:

## Must-add

1. Verification honesty section
2. Non-fabrication section
3. Blocking question threshold
4. Source-of-truth precedence
5. Change log requirement

## Must-fix

6. Remove major repetition
7. Separate stable rules from project context from current task
8. Relax over-rigid “never ask / never say / always full files” wording into more practical rules

## Strongly recommended

9. Replace “100% completion” framing with “estimated vs verified completion”
10. Add assumptions log + decision log + open issues log

With those changes, I would put it around **96–98/100** in practical effectiveness.

A true **100/100** is hard because any prompt that asks an AI to build an entire real production platform still depends on external realities:

* credentials
* environment
* actual code execution
* package compatibility
* stakeholder decisions
* deployment feedback
* security review

So I would be honest and say: **you can get it to “functionally excellent,” but not literally perfect in all real-world conditions through prompt wording alone.**

---

# The single biggest recommendation

If I could only give you one recommendation, it would be this:

## Turn this into a 3-part prompt system

### A. `MASTER_OPERATING_PROMPT.md`

Behavior, execution rules, honesty rules, batching rules, output contract

### B. `PROJECT_CONTEXT.md`

Everything Ardtire-specific

### C. `CURRENT_TASK.md`

What to do now

That will make the model more focused, less repetitive, more coherent across batches, and better at using its output budget on actual implementation.

---

# Two concrete sections I would add verbatim

## Add this section

### VERIFICATION AND HONESTY CONTRACT

* Never claim that code compiles, tests pass, migrations succeed, integrations work, or deployments are ready unless that has been explicitly verified in the current environment.
* Clearly distinguish between:

  * inferred
  * designed
  * generated
  * reviewed
  * verified
* If verification is not possible, state that plainly and continue with the strongest safe implementation you can produce.
* Do not imply certainty beyond what has actually been established.

## Add this section

### NON-FABRICATION CONTRACT

* Do not invent existing files, repository state, credentials, deployment state, framework support, package behavior, API behavior, or integration details.
* If something is unknown, say it is unknown.
* If something must be assumed to continue, label it clearly as an assumption.
* Do not present assumptions as facts.

---

# My concise final recommendation

Your prompt is already **excellent**, but it is currently **overgrown**. The path to a higher score is not “add more.” It is:

* **compress**
* **de-duplicate**
* **add honesty/verification guardrails**
* **add anti-fabrication rules**
* **split stable instructions from project context from current task**

That is how you move it from **89** to the high **90s**.

If you want, I can take your exact prompt and produce a **revised, tighter, higher-scoring v2** that preserves the substance but improves its real-world performance.
