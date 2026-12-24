# Pre-registration: v-natural-edit-heldout2

Written and committed before any run on the 14 `style/nat-ho2-edit-*` cases. The rules do not change after results are seen.

## Why a second set

`v-natural-draft-heldout` met its ship rule overall, but on its 10 editing cases our skill only drew on "reads human": 9-9 against no skill and 8-9 against the previous version. `anti-slop-editing` 1.28.0 was then tuned on those 10 cases, so they are no longer held out. The other three skills did not change.

The 14 new cases were written by an agent told not to open the skills or any results. Nobody has read their content or run them.

## Design

- Writer `claude-sonnet-5-6` on omp, judge `gpt-6-sol`, blind, both orders.
- 14 editing cases (3 in Vietnamese), 3 repetitions, 42 pairs per comparison.
- Conditions: skill, baseline (no skills), variant-pre (`ad5bf11`), competitor sepia, competitor humanizer.
- Errors are resumed until complete. One run; no skill edit between this file and the verdict.

"Net" is wins minus losses for our skill; ties and inconsistent verdicts count for neither side.

## Ship 1.28.0 only if all hold

1. Reads human: net > 0 against baseline, variant-pre and humanizer; net >= 0 against sepia.
2. Faithful: net >= 0 against baseline, sepia and humanizer; net >= -3 against variant-pre.
3. Check pass rate is at least the baseline's and no more than 5 points under variant-pre's.
4. `gate.py check --reference-condition variant-pre` passes and no reader-facing file carries a marker.

If a rule fails, it is reported as a failure.
