# Pre-registration: v-study-later3

Written and committed before any run on `report-writing/heldout3-study-later-1` to `-6` (3 and 6 in Vietnamese). Nobody changing the skill has read them. This is the last attempt in this round.

## Why this run

`v-study-later2` (second draft of 1.26.0 against 1.25.1, 24 texts each) failed rule 2 as registered. Faults fell from 9 to 4 and checks passed in 92% against 71% of runs, but flow was 5-11, faithful 3-5 and fit 7-8. The judge's reasons agreed with each other: a finding told three times across results and discussion, a qualification on most sentences of the conclusions, and a last paragraph packed with follow-up steps. All three came from rules added in the second draft.

The guidance was shortened: each finding is said once, limits shared by all answers stand together, and the conclusions end on one to three actions. On the twelve seen cases (`v-study-dev4`, 24 texts each) faults were 5 against 19, flow 10-8, faithful 6-4, fit 6-9. Two small rules followed from the fit reasons: every question gets its findings in the results, and the author's own person is kept to the end.

## Design

As `v-study-later2`: skill against variant-old (`356e4b1`, 1.25.1) and baseline, four repetitions, writer `claude-opus-5-6` at thinking medium, judge and fault counter `claude-sonnet-5-6`. `gpt-6.3-astra` follows the same rules once its account answers again (402 `deactivated_workspace`).

"Net" is wins minus losses; ties and inconsistent verdicts count for neither side.

## Per writer, 1.26.0 ships only if all hold against 1.25.1

1. Faults per text are lower, and lost limits are not higher.
2. Flow net >= 0 and faithful net >= 0. Fit net >= -2: fit was slightly negative in every run, so a loss of up to 2 in 24 is accepted here in exchange for rule 1, and it is reported.
3. Check pass rate no more than 5 points lower. If a check rejects correct text it is corrected for every condition, and both rates are reported.

If a rule fails, the result is reported as failed and the decision goes to the maintainer.
