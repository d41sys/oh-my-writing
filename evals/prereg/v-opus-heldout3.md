# Pre-registration: v-opus-heldout3

Written and committed before any run on the 24 `style/nat-ho3-*` cases. The rules do not change after results are seen.

## What is tested

Two versions of the skills with Claude Opus 5.6 as the writer:

- **new** (condition skill): `anti-slop-editing` 1.29.0 and `structured-drafting` 1.18.0 as committed with this file. Added: a pass for lines anyone could have said, no unasked extras, exact limit words, no heading the source lacks.
- **current** (condition variant-v127, `6594f66`): `anti-slop-editing` 1.27.0 and `structured-drafting` 1.17.0. All other skills are the same.

On the 44 seen cases the new version was only slightly ahead of the current one (reads human 34-26, faithful 29-27 over 88 pairs), so a tie is a likely outcome here.

The 24 cases (12 drafting, 12 editing; 6 in Vietnamese) were written by two agents told not to open the skills or any results. Nobody has read their content or run them.

## Design

- Writer `claude-opus-5-6`, thinking medium, on omp. Judge `gpt-6-sol`, blind, both orders.
- 2 repetitions, 48 pairs per comparison, which is 24 independent cases and not 48.
- Conditions: skill, baseline (no skills), variant-v127, competitor sepia, competitor humanizer.
- Judge pairs: new against each other condition, and current against baseline, sepia and humanizer.
- Errors are resumed until complete. One run; no skill edit between this file and the verdict.

"Net" is wins minus losses; ties and inconsistent verdicts count for neither side.

## Which version ships

New ships if, against current, reads human is net > 0, faithful is net >= -3, and its check pass rate is no more than 5 points lower. Otherwise current stays.

## What may be claimed for the version that ships

1. "Better than no skills" for drafting, and separately for editing: net > 0 on both questions in that half, and overall check pass rate at least the baseline's.
2. "Better than sepia" and "better than humanizer": net > 0 on both questions over all cases. The split for pairs where the competitor loaded is reported beside it.
3. `gate.py check --reference-condition variant-v127` passes and no reader-facing file carries a marker.

A claim whose rule fails is reported as not shown.
