Load when: running step 2 of `/paper`, or filling `brief.md`.

# /paper interview

Twelve questions. Each row gives the question, where a proposal usually comes from, and the step that uses the answer. Propose in the author's terms: reuse the names the code and notes already use for the method, datasets and metrics.

## The claim

| # | Question | Propose from | Used by |
|---|---|---|---|
| 1 | What problem does this solve, for whom, and why is it hard or timely? | README, docstrings, notes; the motivation the closest papers give | Storyline; introduction |
| 2 | What kind of paper is it? (see "Pick the argument" in the paper spine) | Shape of the code: a method with baselines, a dataset builder, an analysis | Storyline |
| 3 | What is the contribution in one sentence a reader could dispute? Which supporting claims go with it? | Two or three framings from the result files, strongest first | Evidence map; abstract; contribution list |
| 4 | Which earlier work is closest, and what differs here? Has the main claim been published already? | The literature step: the nearest papers with links, and what the search found for the claim itself | Related work; kind of paper; novelty wording |

## The evidence

| # | Question | Propose from | Used by |
|---|---|---|---|
| 5 | Which experiment supports each claim: baselines, datasets, metrics, number of runs? | Configs, experiment scripts, result tables, logs | Evidence map; experiments |
| 6 | What was not done, did not work, or cuts against the story? | Failed or partial runs, TODO notes, settings absent from the configs | Gaps; limitations |
| 7 | Which figures and tables must the paper have? What should Figure 1 show? | Saved figures, plotting scripts, the main result table | `results-visualization`; storyline |
| 8 | May a reviewer model outside this session read the draft? | Never proposed | Review step |

## The frame

| # | Question | Propose from | Used by |
|---|---|---|---|
| 9 | Venue, page limit, deadline, language (English or Vietnamese). Is review double-blind? Is a checklist required? | A template or style file in the repository; otherwise name two venues that publish the closest papers. The language the venue requires, otherwise that of your request | Template; page budget; anonymity rule; language |
| 10 | Who is the reader: a specialist in the subfield or a general ML audience? | The venue | Background depth; terms defined |
| 11 | Which of your earlier papers should this sound like? Is notation or terminology already fixed? | Earlier drafts or papers in the material | `author-voice`; notation |
| 12 | Authors, acknowledgements, funding, code and data release, any required statement on AI assistance? Which existing text must stay as it is? | Never proposed. Skipped for an anonymous submission apart from release | Front matter; checklist; draft scope |

## Ask first

When more than five are open, these come first:

1. The contribution in one sentence (3).
2. The closest earlier work, and whether the search missed one (4).
3. What was not done or cuts against the story, when result files disagree or a run is missing (6).
4. The venue, when no template settles it (9).
5. Whether a reviewer model outside this session may read the draft (8). Not asked or not answered means no.

## Asking

A question with a proposal reads like this:

> 3. Contribution (proposed from `results/main.csv` and `train.py`): (a) "the method reaches the baseline's accuracy with a third of the labels on both datasets"; (b) a narrower one, "the sampling step alone accounts for the gain", which the ablation in `results/ablation.csv` supports. I would lead with (a). Confirm, pick, or correct?

> 4. Closest work (found by search, log in `paper/work/literature.md`): Chen et al. 2023 study the same question on vision models only [link]; Okafor and Lind 2024 use the same sampling step for a different goal [link]. I found no paper reporting (a). Did the search miss one you know?

Keep each proposal to three lines. An assumption takes one. When a proposal rests on a result the files do not show was run, say so in the proposal.

## Never proposed

- That the idea is new. The search log is evidence; the author decides.
- Permission to send the draft to another model.
- Authors, affiliations, funding and acknowledgements.
- A number, baseline or dataset the material does not contain.
