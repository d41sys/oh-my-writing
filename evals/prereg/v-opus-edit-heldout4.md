# Pre-registration: v-opus-edit-heldout4

Written and committed before any run on the 16 `style/nat-ho4-edit-*` cases. The rules do not change after results are seen.

## Why this run

In `v-opus-heldout3` the pair `anti-slop-editing` 1.29.0 and `structured-drafting` 1.18.0 failed its ship rule: faithful was 13-18 against the versions in the repo. All of that loss was in drafting (5-13). In editing the new version was ahead (reads human 12-4, faithful 8-5). That split was seen after the fact, so it only justifies a new test. `structured-drafting` is back at 1.17.0 and is not tested here.

The 16 cases (4 in Vietnamese) were written by an agent told not to open the skills or any results. Nobody has read their content or run them.

## Design

- One change under test: `anti-slop-editing` 1.29.0 (condition skill) against 1.27.0 (condition variant-v127, `6594f66`).
- Writer `claude-opus-5-6`, thinking medium, on omp. Judge `gpt-6-sol`, blind, both orders.
- 3 repetitions, 48 pairs per comparison, 16 independent cases. Also run: baseline, sepia, humanizer.
- Errors are resumed until complete. One run; no skill edit between this file and the verdict.

"Net" is wins minus losses; ties and inconsistent verdicts count for neither side.

## 1.29.0 ships only if all hold

1. Against 1.27.0: reads human net > 0 and faithful net >= 0.
2. Check pass rate no more than 5 points under 1.27.0's and at least the baseline's.
3. `gate.py check --reference-condition variant-v127` passes and no reader-facing file carries a marker.
4. Against no skills, sepia and humanizer: net > 0 on reads human and net >= 0 on faithful.

If any rule fails, 1.27.0 stays and this is the last attempt in this round.
