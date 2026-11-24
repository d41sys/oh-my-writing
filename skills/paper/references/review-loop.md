Load when: running step 11 or 12 of `/paper`.

# Review loop

A draft is finished when a reader who knows nothing about how it was made finds it sound, not when its writer does. Two rounds of outside reading catch most of what one misses; more rounds mostly teach the draft to please one reviewer.

## Compile first

1. Build with `latexmk -pdf` (or `pdflatex`, `bibtex`, `pdflatex` twice). Fix every error.
2. No undefined reference or citation, no duplicate label, no text running into the margin.
3. Count the pages the venue counts (usually the body up to the references). Over the limit: cut by priority from the storyline, never by shrinking type or margins. Far under the limit: name the section that came in short and what it is missing; do not pad.
4. Read the first sentence of every paragraph in order. They should tell the story on their own. A paragraph whose opening does not move the story is rewritten or cut.

## The reviewer

- A fresh context: a subagent, a separate process, or another model family when the host offers one. A different family is better; a reviewer from the same model shares the writer's blind spots, so say in the reply which was used.
- It receives the PDF (or the compiled text and figures), the venue name, and the brief below. It does not receive the brief file, the storyline, the evidence map, earlier reviews, or any account of what was fixed. Telling a reviewer what changed makes it check the changes instead of reading the paper.
- Unpublished work goes only to a reviewer the author allowed at the interview.

Ask the reviewer for this, in this order:

1. The paper's main claim in two sentences, in its own words.
2. A score from 1 to 10 for this venue, where 6 is just above the acceptance line, with one line of reason.
3. Soundness, significance, novelty against the cited work, and clarity: one line each.
4. Weaknesses ranked critical, major or minor. Each names the place in the paper and what would resolve it.
5. Experiments a reviewer would require and that are absent.
6. Related work that is missing or misdescribed.
7. Whether a reader who sees only the title, abstract, Figure 1 and introduction would know what was found.
8. Sentences that hedge a result the paper's own data supports, and sentences that claim more than the data shows.

## Reading the review

- Compare answer 1 with the one-sentence contribution in the storyline. If they differ, the story did not land: fix the title, abstract, introduction and Figure 1 before anything else.
- Triage the weaknesses with `independent-review`. Fix critical ones first, then major.
- A fix is the smallest of: rewording, a new analysis of existing data, a new experiment. A new experiment follows the experiments step and stays inside the author's permission and budget.
- A weakness that cannot be fixed with the material goes to `open-questions.md` with what would fix it.
- Do not add defensive sentences to answer a criticism. Fix the evidence or narrow the claim.

Save each review with its score as `paper/work/review-1.md` and `review-2.md`, then the triage and what was changed.

## Rounds

1. Round 1: review, triage, fix, recompile.
2. Round 2: a new reviewer in a new context reads the revised PDF with the same brief. It is not told a first round happened.
3. Stop after round 2. Stop after round 1 only when the score is 6 or more and no weakness is critical.

After the last fix, rerun the claim check on every changed passage: fixes are where wrong numbers get in.

## Reporting

Give both scores as the reviewers gave them and the count of critical and major weaknesses still open. A score is one reader's judgement of the draft; do not present it as a chance of acceptance.
