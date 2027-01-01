Load when: running step 2 of `/report`, or filling `brief.md`.

# /report interview

Twelve questions. Each row gives the question, where a proposal usually comes from, and the step that uses the answer.

## The decision

| # | Question | Propose from | Used by |
|---|---|---|---|
| 1 | Who reads this, what will they decide or do with it, and by when? | The request, an email or brief in the material | Storyline; review step |
| 2 | What kind of report is it: decision memo, research or market report, status report, post-mortem, internship or study report, final project report? | The request and the shape of the material | Section order |
| 3 | Do you already have an answer or recommendation? If so, state it in a sentence. | A recommendation written in the notes. Never inferred from the data | First screen of the report |
| 4 | What does the reader believe or want now, and what will they push back on? | Earlier emails, review comments | How much proof the lead carries |

## The evidence

| # | Question | Propose from | Used by |
|---|---|---|---|
| 5 | Which file is the source of truth for each key number, and as of what date? | Data files, the latest dated document | Claim check; list of shared numbers |
| 6 | Which options were considered, and which were ruled out and why? | Notes, meeting minutes | Options section |
| 7 | What is unknown, disputed or still to be measured? | Conflicting figures, TODO notes, missing periods | Open questions; limits stated in the report |
| 8 | Which tables, charts or diagrams does the reader need? | Existing charts, the comparisons the data allows | `results-visualization` |

## The frame

| # | Question | Propose from | Used by |
|---|---|---|---|
| 9 | Is there a template, an earlier report to match, a length limit or required sections? | A template or earlier report in the material | Section order and size |
| 10 | Which of your earlier reports or messages should this sound like? | Writing by the author in the material | `author-voice` |
| 11 | Format (Markdown, HTML, document) and language (English or Vietnamese), who else will see it, and what must stay out? | The request | Output; language; what is omitted |

## A report on your own study or project

| # | Question | Propose from | Used by |
|---|---|---|---|
| 12 | Which parts did you do yourself, which did others do, and which came after the project ended? | Captions, file dates and notes that say when work was done. Who did it is never proposed | Results; reflection; what counts as the study |

## Ask first

When more than five are open, these come first:

1. Two figures, dates or statements in the material that disagree, when nothing shows which stands (5, 7).
2. The recommendation, when the material gives none or gives two (3).
3. What the author did, and what came after the project, for a study report (12).
4. Who decides or assesses, by when, and the required format or length (1, 9).

## Asking

A question with a proposal reads like this:

> 5. Source of truth (proposed): `q3-costs.csv`, dated 30 September, for spend; the contract summary PDF for renewal terms. `notes.md` gives a different total for August; I will use the CSV unless you say otherwise. Confirm, or correct?

An assumption takes one line: "I will keep the six chapters and the present length." When two sources disagree, show both values and ask which stands.

## Never proposed

- A recommendation the material does not state.
- Who did which part of the work.
- An owner, a date or a cost that no file gives.
- What the reader believes, unless a message from the reader says it.
