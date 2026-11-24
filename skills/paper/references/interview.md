Load when: running step 2 of `/paper`, or filling `brief.md`.

# /paper interview

Twelve questions. Each row gives the question, where a proposal usually comes from, and the step that uses the answer. Propose in the author's terms: reuse the names the code and notes already use for the method, datasets and metrics.

## The claim

| # | Question | Propose from | Used by |
|---|---|---|---|
| 1 | What problem does this solve, for whom, and why is it hard or timely? | README, docstrings, notes | Storyline; introduction |
| 2 | What kind of paper is it? (see "Pick the argument" in the paper spine) | Shape of the code: a method with baselines, a dataset builder, an analysis | Storyline |
| 3 | What are the one to three contributions, each as a sentence someone could dispute? | Result files and what the experiments compare | Evidence map; abstract; contribution list |
| 4 | Which earlier work is closest, and what differs here? | Never proposed. Citations in the notes are listed as leads only | Related work; novelty wording |

## The evidence

| # | Question | Propose from | Used by |
|---|---|---|---|
| 5 | Which experiment supports each contribution: baselines, datasets, metrics, number of runs? | Configs, experiment scripts, result tables, logs | Evidence map; experiments |
| 6 | What was not done, did not work, or cuts against the story? | Failed or partial runs, TODO notes, settings absent from the configs | Limitations; claim wording |
| 7 | Which figures and tables must the paper have? What should Figure 1 show? | Saved figures, plotting scripts, the main result table | `results-visualization`; storyline |

## The frame

| # | Question | Propose from | Used by |
|---|---|---|---|
| 8 | Venue, template, page limit, deadline. Is review double-blind? Is a checklist required? | A template or style file in the repository; otherwise open | Storyline length; anonymity rule; checklist |
| 9 | Who is the reader: a specialist in the subfield or a general ML audience? | The venue | Background depth; terms defined |
| 10 | Which of your earlier papers should this sound like? Is notation or terminology already fixed? | Earlier drafts or papers in the material | `author-voice`; notation |
| 11 | Authors, acknowledgements, funding, code and data release, compute used, any required statement on AI assistance? | Never proposed, except compute from logs. Skipped for an anonymous submission apart from compute and release | Front matter; checklist |
| 12 | How do you want to work: the whole draft or named sections, and which existing text must stay as it is? | An existing draft | Draft step scope |

## Asking

Send one numbered list, open questions first. A proposal reads like this:

> 3. Contributions (proposed from `results/main.csv` and `train.py`): (a) the method reaches the baseline's accuracy with a third of the labels on the two datasets tested; (b) the gain comes from the sampling step, shown by the ablation in `results/ablation.csv`. Confirm, or correct?

Keep each proposal to three lines. When a proposal rests on a result the files do not show was run, say so in the proposal.

## Never proposed

- The closest prior work, any citation, and whether the idea is new.
- Authors, affiliations, funding and acknowledgements.
- A number, baseline or dataset the material does not contain.
