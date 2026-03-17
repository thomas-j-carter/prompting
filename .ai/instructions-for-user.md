## Wording to submit multiple files to ChatGPT as a single prompt

Use this exact wrapper when you upload or paste multiple files together.

### Version for uploaded files

```text
Treat the attached files as a single unified prompt stack for this conversation.

Apply precedence in this exact order:

1. the explicit instructions in this message
2. the task file
3. the merged master prompt or, if separate files are provided, the current-task file
4. the project-context file
5. the master-operating file

Read all attached files in full before responding.

Do not summarize the prompt stack back to me unless I explicitly ask.
Do not remain in advisory mode if implementation is feasible.
Follow the honesty, verification, non-fabrication, batching, and output-format rules exactly.
Use exact file paths and full file contents for newly created files unless I explicitly request patches.

Current instruction for this run:
[PASTE YOUR SPECIFIC REQUEST HERE]

Now begin.
```

---

### Version for the merged single-file edition plus one task file

```text
Treat the attached merged master prompt file and the attached current-task file as one unified prompt stack.

The current-task file overrides the task placeholder section inside the merged file.
The explicit instructions in this message override both files.

Read both files fully before responding.
Then execute the task immediately according to the prompt rules.

Current instruction for this run:
[PASTE YOUR SPECIFIC REQUEST HERE]

Now begin.
```

---

### Version for inline copy-paste in one message

```text
I am pasting multiple prompt files below. Treat them as one unified prompt stack.

Precedence order:
1. explicit instructions in this message
2. the task file pasted last
3. the project-context section
4. the master-operating section

Read the entire prompt stack before responding.
Do not summarize it back to me unless asked.
Execute it directly.

Current instruction for this run:
[PASTE YOUR SPECIFIC REQUEST HERE]

--- BEGIN PROMPT STACK ---

[PASTE MERGED FILE OR MASTER FILE]

[PASTE PROJECT CONTEXT FILE IF USING SEPARATE FILES]

[PASTE TASK FILE LAST]

--- END PROMPT STACK ---

Now begin.
```

---

## Best practical usage pattern

The cleanest workflow is:

1. upload or paste `MERGED_MASTER_PROMPT_V2_SINGLE_FILE.md`
2. upload or paste exactly one task file
3. add a short run-specific instruction such as:

```text
Use the attached prompt stack. Execute the foundation task. Generate the strongest dependency-correct first implementation batch for the repository root, shared packages, apps/web, apps/gov-api, packages/db, and the initial Prisma schema.
```

That keeps the stable rules stable, and only changes the active task.

If you want, I can next produce a **fourth layer** consisting of **tiny run-invocation prompts** like:

* `RUN_FOUNDATION_KICKOFF.md`
* `RUN_DOMAIN_BATCH_01.md`
* `RUN_API_BATCH_01.md`
* `RUN_WEB_BATCH_01.md`
* `RUN_HARDENING_AUDIT.md`

so you can trigger each phase with almost no typing.
