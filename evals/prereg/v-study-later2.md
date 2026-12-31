# Pre-registration: v-study-later2

Written and committed before any run on `report-writing/heldout2-study-later-1` to `-6` (3 and 6 in Vietnamese). Nobody changing the skill has read them.

## Why this run

`v-study-later` (Opus 5.6, first 1.26.0 draft against 1.25.1, 24 texts each) failed its rule 3 as registered: checks passed in 58% of runs against 83%. All of those failures were correct text the checks rejected ("the only district studied" for a one-district limit; 43 kg and 33 kg, the sums of a table column). With the checks corrected for every condition both versions pass 24 of 24. The other results were real: faults fell from 27 to 14, flow was 12-4, faithful 5-3, but fit was 3-9. The judge named chapters that stop on a side issue, causes placed in the results, and limits missing from conclusions, and the fault count agreed on the last (10 lost limits).

The draft was then changed on those three points. The first held-out set is now seen and counts as tuning material. The `independent-review` change found 4 of 4 planted problems in every review, as did the old version and no skills, so it showed no gain and was withdrawn.

## Design

- `report-writing` 1.26.0 as committed with this file (skill) against 1.25.1 (`356e4b1`, variant-old) and no skills (baseline). Four repetitions, thinking medium, omp.
- Writer `claude-opus-5-6` now; `gpt-6.3-astra` with the same rules once its account answers again (402 `deactivated_workspace` at the time of writing). Reported separately.
- Judge and fault counter `claude-sonnet-5-6`, as in `v-study-later`.

"Net" is wins minus losses; ties and inconsistent verdicts count for neither side.

## Per writer, 1.26.0 ships only if all hold against 1.25.1

1. Faults per text are lower, and lost limits are not higher.
2. Fit net >= 0, flow net >= 0 and faithful net >= 0.
3. Check pass rate no more than 5 points lower. If a check rejects correct text it is corrected for every condition, and both the registered and the corrected rate are reported.

One run; no skill edit between this file and the verdict. Six independent cases support a decision to ship and do not prove a general effect.
