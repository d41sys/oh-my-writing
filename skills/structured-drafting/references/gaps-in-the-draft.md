Load when: drafting (stage 9) and the material lacks something a block needs, two values conflict, a shape slot cannot be filled, or before returning any draft.

# Gaps in the draft

A gap is something the material does not say. The draft the reader gets states it as a fact about the material, or leaves the sentence out. The author's question goes to the reply and, for a saved file, to `open-questions.md`. Nothing is filled with a plausible guess. Tags: **[M]** official standard or study; **[P]** practitioner advice.

## Contents

- What is author-facing
- Spotting gaps
- Slot status
- Information, assumption, judgment
- Gap to wording
- Writing the question
- open-questions.md
- Meta-notes stay out
- Draft for the author to edit

## What is author-facing

| Artifact | Audience | Markers and source labels |
|---|---|---|
| brief, decisions, outline with grounding ledger, material inventory | the author, shown in the reply | allowed (`[ASK AUTHOR]`, `from: U7`) |
| skeleton returned when there is no material | the author; it is not a draft | allowed |
| co-author mode: brainstorm lists and curation notes | the author, in conversation | allowed |
| the draft, the saved file, a drafted section in co-author mode | the reader | none |

If the outline is saved to a file for the author, it is a separate file from the draft.

## Spotting gaps

Do this before drafting each block and again before handing over.

1. **Inventory pass.** What example, number, counter-case, definition or source does each claim imply that the pile lacks? ([outlining](outlining.md#material-inventory))
2. **Shape slots.** Every shape expects certain blocks (a recommendation in a decision piece, a method in a report, a result in a findings section, a lesson in a story). Mark each slot and see [slot status](#slot-status).
3. **Old information missing.** If a sentence needs a link the reader cannot supply (a step skipped, a term never introduced, an unstated reason), the reader sees a hole [P: Gopen and Swan]. Supply it from the material, cut the sentence, or log the gap. Revising to repair such holes often shows that the substance, not the prose, was missing.
4. **Reader questions.** List the five to ten questions the reader will ask of this piece (who is affected, how much, by when, what could go wrong, why this and not that). A question the material cannot answer is a gap.
5. **Claims outrunning evidence.** A figure, cause or comparison that the material states more weakly than the draft does is a gap in support; keep the author's strength. The sibling skill `evidence-grounded-writing` owns the checks.
6. **Identifiers and credentials.** Approval numbers, grant or registration numbers, author roles, conflict-of-interest statements, dates of acceptance, licences, citations: if the material lacks the value, it is a gap. Never generate one.

## Slot status

Give each expected slot one of three statuses in the outline (author-facing):

| Status | Meaning | In the draft |
|---|---|---|
| covered | the material fully supports the slot | write it |
| partial | the material supports part of it | write only the supported part, state the limit plainly |
| missing | the material has nothing | drop the sentence or block, or state the absence as a fact; log the question |

A missing slot is never closed by inference. Unsupported content stays on the author's unresolved list and does not appear in prose [P: evidence-outline practice for manuscripts].

## Information, assumption, judgment

Keep three kinds of statement apart in the material and in the draft [M: US Intelligence Community Directive 203, analytic standards, signed 2 January 2015 as amended; as of November 2026]:

| Kind | Meaning | Handling |
|---|---|---|
| information | what a source or the author states | state it, attributed where the source matters |
| assumption | a supposition used to frame or bridge | attributed to the author; never the drafter's own; if it carries an argument or bridges a gap, say so and say what changes if it is wrong |
| judgment | a conclusion drawn from information and assumptions | keep its original strength and owner ("the author's view", "the vendor says") |

The drafter's own assumptions go in the reply (assumptions line) and never into the draft as if they were the author's. Note too:
- Name critical information gaps explicitly rather than writing around them.
- Use one consistent set of terms for likelihood and do not mix a likelihood term and a confidence level in one sentence; where the author gave "likely", "about" or "I think", copy it, do not upgrade or tighten it.
- When a claim is declined for lack of support, say what evidence would let it in (a number, a source, a signed statement), so the gap is an action for the author and not a dead end [P].

## Gap to wording

Pick the wording that fits the genre. State only what the material supports; the statement is about the material or the work, never a reason you made up.

| Gap | In the draft (reader language) | In the reply and `open-questions.md` |
|---|---|---|
| missing number, example or quote | omit the sentence, or "The notes do not give the number of failed uploads." An example the request itself asks for is written as a plain, typical one instead (see the rule in SKILL.md) | `[ASK AUTHOR: how many uploads failed in March?]` |
| missing recommendation or decision | "No option has been chosen yet; the team needs to pick one by the date in the notes." | `[ASK AUTHOR: which option do you recommend?]` |
| unconfirmed item | keep the status: "The vendor may help; it has not replied." | `[ASK AUTHOR: has the vendor replied?]` |
| two values for one thing | both values with who gave each, "the interview does not settle which is right"; nothing computed from either | `[ASK AUTHOR: which baseline is right, 30% or 25%?]` |
| claim that needs an outside check | state it as the material states it, attributed ("the vendor says ..."), or omit it | `[VERIFY: vendor's quoted price against the current list]` |
| missing credential, citation or source | omit the claim, or attribute it to the person who said it | `[ASK AUTHOR: source for the 2021 benchmark?]` |
| something not done, in a paper-style piece | "We did not evaluate X." / "X is outside the scope of this study." | `[ASK AUTHOR: was X evaluated anywhere?]` |
| missing step in a procedure | omit the step only if the procedure still works; otherwise end before it and say the remaining steps are not in the material | `[ASK AUTHOR: what happens after the install step?]` |
| missing result or null result in a findings section | report the null or absent result as such; do not leave a hole that implies success | `[ASK AUTHOR: result of the second run?]` |
| the one question the email can put to its recipient | ask it in the email, in plain words ("Are you happy for legal to see the draft first?") | none, unless the author must also decide |

Rules of thumb:

- A short deliverable that cannot support a section drops the section and says so in the reply; padding to fill it is invention.
- Do not explain why the gap exists ("the author did not provide ...", "the notes were incomplete"). State the fact the reader can use.
- A gap statement keeps the same strength as the material: "not yet confirmed" stays "not yet confirmed".
- Computing a figure from the material (a difference, a ratio, a total) is a new claim; compute only when the author asked, and give the inputs as stated.
- When many gaps remain, the piece may be too thin to ship; say so in the reply instead of writing around every hole.

## Writing the question

- One question per gap, specific enough to answer in a line. Name what it blocks and what the draft says meanwhile.
- Before drafting, ask only what changes the structure (the question limits are in SKILL.md); the rest go to `open-questions.md`. In non-interactive runs proceed on stated assumptions.
- A recommended default is allowed for a choice (which of two readers to prioritise), never for a fact (a figure, a name, a date): a suggested fact invites a rubber stamp.
- Ask for the cheapest form of the missing item: a number, a name, a link, a yes or no.

## open-questions.md

Write it beside the saved draft when at least one question is open. Same items, same numbering, as in the reply.

```markdown
# Open questions: upload-failures update

1. [ASK AUTHOR: which fix do you recommend?]
   Blocks: the "What we need" paragraph. The update says: "No option has been chosen yet."
2. [VERIFY: the vendor's role against its reply, once received]
   Blocks: the third paragraph. The update says: "The vendor may help; it has not replied."
```

## Meta-notes stay out

None of these belongs in the saved draft; they go in the reply:

- process narration: "based on your notes", "as requested", "I summarised", "here is a draft";
- source tags and per-block source lists (`[source: notes.md]`, `(from U7)`); attribute inside the prose only where the source matters (a conflict, an opinion, an unconfirmed item);
- outline lines, block labels, brief fields, decision lists;
- comment lines (`%` in LaTeX, `<!-- -->` in Markdown) that hold outline or source notes: the working outline stays in the reply, not in the file;
- slot markers, data-needed tags and placeholder text left in a file meant for a reader.

## Draft for the author to edit

Only when the author asks for a draft to mark up (for example "give me a draft with the gaps flagged"): leave `[ASK AUTHOR: ...]` and `[VERIFY: ...]` in place at the gap, still write `open-questions.md`, and say in the reply that the file is a draft with open markers. Source tags and process narration stay out even then.
