---
name: skill-template
description: Use when a contributor starts a new Oh My Writing skill and needs the required file layout. Copy this folder to skills, rename it, and replace every section. In a real skill this field names the task classes the skill covers, the phrases a user would say, and what it is not for, so the agent can pick it among its siblings.
license: MIT
metadata:
  version: "0.1.0"
  skill-author: your-github-handle
---

# Skill title

<!-- Two or three sentences: what this kind of writing is for, what usually goes wrong when an agent
     writes it, and what this skill does about that. Write only what a capable model would get wrong
     without being told. -->

State the reader this kind of document serves and the failure this skill prevents.

## When to use

<!-- Task classes, not single prompts. End with "Not for:" lines that name the sibling skill to use. -->

- First class of request this skill covers.
- Second class of request.

Not for: a neighbouring task (use `structured-drafting`); another neighbouring task (use `evidence-grounded-writing`).

## Inputs

Read what the author supplied before asking anything. Ask at most three questions, and only when the answer changes the output. In a non-interactive run, proceed on stated assumptions and list them.

## Workflow

<!-- Numbered steps the agent follows in order. Each step is an action with a visible result.
     Link a reference file at the step that needs it. -->

1. **First step.** What to do and what it produces. Details in [the example reference](references/example.md).
2. **Second step.** What to do and what it produces.
3. **Self-check.** Run every check in `eval.md` and fix failures before returning.

## Rules

<!-- Each rule: a bold name, the rule, and the reason. A rule without a reason gets followed
     rigidly in the wrong cases. Domain skills (law, medicine, finance) state the limit here. -->

- **Never invent.** A missing fact is asked for or marked `[ASK AUTHOR: ...]` or `[VERIFY: ...]` outside the reader-facing text. Reason: a fluent guess is the failure readers cannot detect.
- **Language: the request's, English or Vietnamese.** Write in the language of the request unless the author says otherwise in so many words or the task is to rework a draft, which keeps its own language. An audience, platform, country or source in another language is not an instruction. Say which checks in this skill are English-only. Told in so many words to write in any other language, say in the reply that the skill covers English and Vietnamese only.
- **Not professional advice.** For a regulated domain, say what the skill does (drafting support) and what it does not (a legal, medical or financial conclusion).

## Output

What the author receives: the document, where it is saved, and what the reply lists (assumptions, open questions, checks that did not run).

## Reference files

| File | Load when |
|---|---|
| [the example reference](references/example.md) | The step that needs this detail |
