Load when: sending a draft to an independent reviewer (fresh session, ideally a different model family).

# Reviewer prompt

Fill every required `{{placeholder}}`. Keep a line marked *(optional)* only when the author's request or material supplies its value; otherwise delete the line. Never guess a value, insert today's clock date, or invent a constraint. Scale the prompt to the brief's scope: start from the lean core block below and add only the conditional lines that apply to this document and request. Send the finished prompt as the reviewer's entire input in a new, read-only session.

## Before you send

Check the filled prompt against this list. Remove anything that matches.

- A statement of what the writer wants, hopes, or meant the text to do.
- A summary or paraphrase of the draft written by you.
- Earlier versions, earlier findings, or a list of changes and fixes.
- Any hint of the verdict you want, or reassurance or warnings about weak spots.
- Leading questions ("is the opening strong?", "isn't this clear?").
- Anything about the writer's process, tools, or model.
- A rule or warning that names a kind of gap you saw in the draft ("do not assume a form exists", "internal committee names"): it is a finding written in advance, however general it sounds.
- An experienced-reader role that arrives with a list of things to check ("an accountant who will look at the VAT figures"): give the role only.
- An invented reading date (today's clock date, or a calendar date worked out from a relative day like "on Friday" or "next week").
- Boilerplate checks or headers the task does not need (date/weekday checks on a dateless document, fix instructions when the author asked for a problem list only, or formal verdict/model-ID headers on a lean practical brief).
- Confidential or unpublished material the owner has not cleared to leave this session (see step 3 of the skill).

Allowed: who reads the text, what that reader knows and needs, the role of someone experienced in the task (the role only), the author's own question about what the reader can understand or do, what the reader must be able to answer after reading, hard constraints (length, format, venue, house style) when the request or the material states them, sources the text must agree with, the rubric, conditional add-ons that genuinely apply, and the output structure below. Not allowed: the draft's known weak spots, even as "check X carefully"; derive the reader's questions from the reader's job, not from what you already see missing.

## The prompt (lean core)

```
You are reviewing this document on behalf of its intended reader, as
{{EXPERIENCED_READER}} would: someone who knows this kind of task well and is
checking whether this reader, with only what they already know, could act on
the document safely and correctly. You have not seen how it was written.
Judge only what is on the page.

Document to review ({{ARTIFACT_FILE_NAME}}), copied exactly:

BEGIN DOCUMENT
{{ARTIFACT_TEXT_VERBATIM}}
END DOCUMENT

Read these directly; do not rely on any summary (omit block if none apply):
- Sources the document must agree with (optional): {{SOURCE_PATHS}}
- Rubric (optional): {{RUBRIC_PATH_OR_TEXT}}

Reader: {{WHO_THEY_ARE_AND_WHAT_THEY_ALREADY_KNOW}}
After reading, the reader has to: {{READER_NEXT_ACTION_OR_DECISION}}
The question this review answers: {{REVIEW_QUESTION}}
Questions the reader must be able to answer from the page (optional):
{{READER_NEEDS}}
Hard constraints (optional): {{LENGTH_FORMAT_VENUE_STYLE_RULES}}
Review in this language (optional): {{REVIEW_LANGUAGE}}

Do not edit any file or rewrite the document. Use what you know to see what is
missing or risky, never to fill a gap: when the reader needs a fact the page
does not give (a limit, a time, a contact, a safety step), say what the author
must supply; do not state the value or the procedure yourself.

1. Answer the review question above first, in one or two plain sentences.
2. Read the whole document once more for what a careful reader would catch:
   sections that disagree with each other, figures and totals that do not
   add up, steps in an order the reader cannot follow, and steps that need
   something the reader will not have yet.
3. Then ask what someone experienced in this task would make sure this reader
   knows before starting, and whether the page says it. A beginner may not
   know to ask; an omission that could hurt them or waste their work is a
   problem even if no reader question names it.
4. List the problems this reader would actually hit, worst first: what stops
   them acting at all, then what makes them act wrongly, then what slows them
   down. For each, give a short exact quote (or the section) and what goes
   wrong for the reader. A problem that one fix solves is one item, even if
   it shows in two places. A reader question the page does not answer is a
   problem in this list. If something is missing, say what the author must
   supply without inventing facts or procedures. If sources were given,
   include anything that differs from them; if a rubric was given, score each
   criterion with a reason.
   Report only real problems. If none would make the reader act wrongly or
   stall, say "no critical or major findings".
```

## Conditional add-ons (include only when they apply)

Add these lines to the prompt above only when the document or request calls for them:

- **Suggested fixes:** When the author wants concrete fix ideas (not just a problem list), add to item 4: *"For each problem, give the smallest fix that adds no fact the document does not contain."* **Omit** fix or rewrite instructions when the author asks for a short prioritized list of problems or risks without fixes.
- **Calendar dates and reading date:** Include date checks **only** when the document itself contains calendar dates, named weekdays, or relative/yearless dates. When it does, add to item 2: *"check whether any named weekday agrees with its calendar date, and flag yearless or relative dates the reader cannot place; name date problems without repairing them."* Add a reading-date line (`Reading date: <author's exact wording>`) **only** when the author or source material explicitly fixes the day the reader opens the text AND relative or yearless dates depend on it; when that line is present, tell the reviewer to call a full date past only after comparing day, month, and year with that stated reading date. Never insert today's clock date, never compute a calendar date from "on Friday" or "next week", and never invent a reading date.
- **Formal or recorded review metadata:** For formal, recorded, or multi-round reviews (Standard or High depth tracked in a review report), add before the numbered steps:
  `Open your reply with one line: Reviewer-Model: <your own model id, or unknown>`
  and add at the end:
  `5. End with two lines: Read: <all of the document | the sections you read> and VERDICT: ready | revise`
  **Drop** these metadata lines when the author asks for a lean, plain brief focused on one practical question.
- **Analytical or research drafts (belief-update check):** When the draft argues a conclusion from data or evidence (an evaluation memo, research paper, or technical analysis), optionally add after item 3: *"State in one or two sentences what—if anything—actually changed in your assessment after reading this, and which evidence in the document moved you or failed to."*
- **Multiple independent reviewers (perspective diversity):** When sending the same draft to two or more fresh sessions, assign each reviewer a distinct broad evaluation lens through `{{EXPERIENCED_READER}}` (for example, one focused on claim-evidence rigor and one on practical execution by the stated reader) so parallel reviews do not collapse into identical feedback. Never pair a lens with a list of specific flaws seen in the draft.

## Placeholder notes

| Placeholder | Fill with | Do not fill with |
|---|---|---|
| `WHO_THEY_ARE_AND_WHAT_THEY_ALREADY_KNOW` | role, background, vocabulary they have | what you wish they believed |
| `EXPERIENCED_READER` | a role, not a person: whoever normally does this task for this reader, trains them in it, or answers their questions about it ("a payroll clerk who handles new starters", "a shift supervisor who trains new staff") | a role followed by what to check, or a role chosen to match a weakness you saw in the draft |
| `READER_NEXT_ACTION_OR_DECISION` | the concrete act: approve, run, apply, reply | the conclusion you want them to reach |
| `REVIEW_QUESTION` | the author's own question about the reader, in the author's words, when it asks what the reader can understand or do from the page ("could a new volunteer do this from the page alone?"); if the author gave none: could this reader take the next action using only this document, and where would they go wrong? | a question that names a part of the draft or a suspected weak spot, the writer's hopes, or the verdict wanted |
| `READER_NEEDS` | three to five questions anyone in that role would ask before acting, in plain words, one per line (funding call: what it costs, what it commits us to, by when, how success is judged; instructions: what to have ready, what each step does, how to know it worked) | questions that name the draft's gaps, the writer's worries or an expected answer |
| `ARTIFACT_FILE_NAME` | the document's file name or path, so findings can be traced back to it | a description of the document |
| `ARTIFACT_TEXT_VERBATIM` | the whole document, copied character for character, so a reviewer in a new session needs none of your files. Only when it is too long to paste or is not text, replace the BEGIN/END block with its path and tell the reviewer to open it | an excerpt, a summary, or a tidied copy |
| `LENGTH_FORMAT_VENUE_STYLE_RULES` | limits the author or the material states: word or page limit, format, venue, house style | rules you think suit the genre or the reader ("plain English", "keep it short") |
| `SOURCE_PATHS` | files, raw data, spec | your summary of them |
| `RUBRIC_PATH_OR_TEXT` | a filled rubric; calibrated or labelled `calibration: none` | a rubric invented to fit the verdict |

When formal review metadata lines are requested: if the reply has no `VERDICT:` line, or ends before it, treat it as `revise` and a failed review, and rerun it in a new session; if the `Read:` line names less than the whole document, the verdict covers only those parts.

## Variant: rejection memo (High depth, or after a review that approved everything)

Two separate sessions, neither the writer's. Use the same header block as above (reader, constraints, sources). The writer's defence of the text is never given to either session.

Session 1, the attacker:

```
You are a senior reviewer who has decided to recommend rejecting the document.
Write the strongest case for rejection in about 200 words, from what is on the
page and in the sources only. Quote the passage behind each attack. Do not
invent problems and do not attack the author. If no case survives a careful
reading, write "no case for rejection" and stop.
```

Session 2, the adjudicator (not a defender): give it the document, the sources, and the attacker's memo verbatim.

```
For each attack in the memo, decide: answered by the text (quote where),
partly answered (say what is missing), or unresolved (say what evidence or
decision would resolve it). Judge the document and the memo; do not argue for
either side. Finish with one line: VERDICT: ready | revise
```

Unresolved attacks go through triage like any finding. The memo is a stress test, not a rewrite order: an attack that needs evidence the material lacks becomes a needs-author question in the findings (`[ASK AUTHOR: ...]`; findings are author-facing) or a stated limit, not an invented answer and never a marker inside the text.
