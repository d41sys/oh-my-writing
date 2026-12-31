# Pre-registration: v-study-later

Written and committed before any run on the nine held-out cases below. The rules do not change after results are seen.

## Change under test

`report-writing` 1.26.0 (condition skill) against 1.25.1 (`356e4b1`, variant-old). New guidance for the results, discussion and conclusions chapters of a study report: a result against the study is stated with its size and place, an untested cause is never given as fact, each distinct limit is kept once, and every question or promise the text opens is followed to its answer. `independent-review` 1.27.0 against 1.26.0: the reviewer prompt also asks for questions and promises the document never comes back to.

Tuned on `study-report-results-bicycles` and `study-report-conclusions-lunches`. The held-out cases were written by agents that did not see the skills or results. The person changing the skills has not read them.

## Design

- Cases: `report-writing/heldout-study-later-1` to `-6` (3 and 6 in Vietnamese) and `independent-review/heldout16` to `18` (18 in Vietnamese).
- Writers: `claude-opus-5-6` and `gpt-6.3-astra`, thinking medium, on omp, reported separately. Four repetitions. Conditions: skill, variant-old, baseline.
- At the time of writing the Codex account answers every request with 402 (`deactivated_workspace`), so no OpenAI model runs. The Astra half waits until it does; no other model stands in for it.
- Judge `claude-sonnet-5-6`, blind, both orders, reader questions (fit, flow, faithful). It is from the same family as the Opus writer. Both sides of a pair come from the same writer, so this does not favour a side, but it is not a cross-family check.
- `study_check.py` with the same judge counts five faults per text: untested cause as fact, own explanation, excuse, lost limit, dropped question.
- Reviewer prompts: `review_stage.py`, reviewer model = writer model, grader `claude-sonnet-5-6`; the count is planted defects found.

"Net" is wins minus losses; ties and inconsistent verdicts count for neither side.

## Per writer, `report-writing` 1.26.0 ships only if all hold against 1.25.1

1. Faults per text (all five kinds) are lower.
2. Faithful net >= 0 and flow net >= 0.
3. Check pass rate no more than 5 points lower.

`independent-review` 1.27.0 ships only if it finds at least as many planted defects as 1.26.0, and more of the "question or promise never picked up" kind.

A failed rule is reported as failed. With six and three independent cases, a pass supports shipping and is not proof of a general effect.
