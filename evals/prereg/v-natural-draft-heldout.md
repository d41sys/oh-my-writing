# Pre-registration: v-natural-draft-heldout

Written and committed before any run on the 20 `style/nat-ho-*` cases. The rules do not change after results are seen.

## What is tested

`anti-slop-editing` 1.27.0, `structured-drafting` 1.17.0, `post-writing` 1.18.0 and `career-documents` 1.10.0 on this branch: writing and fact checking are separate steps, a stiff text is said again instead of patched, and only specific content survives from puffery.

The skills were tuned on the 10 `style/nat-dev-*` cases and the 8 older `style/*` cases. The 20 held-out cases were written by separate agents that did not see the skills or any results, and were committed before the first skill edit. Nobody has read their content or run them.

## Design

- Writer: `claude-sonnet-5-6` on omp. Judge: `gpt-6-sol`, blind, both orders, two questions (reads human, faithful to the material).
- Cases: `style/nat-ho-*` (10 drafting, 10 editing; 4 in Vietnamese), 2 repetitions, so 40 pairs per comparison.
- Conditions: skill (this branch), baseline (no skills), variant-pre (`ad5bf11`: main plus the fact_diff fix and competitor registry), competitor sepia, competitor humanizer.
- Errors are resumed until complete. One run; no skill edit between this file and the verdict.

"Net" is wins minus losses for our skill; ties and inconsistent verdicts count for neither side.

## Ship only if all hold

1. Reads human: net > 0 against baseline and against humanizer; net >= 0 against sepia; net >= -3 against variant-pre.
2. Faithful: net >= 0 against baseline, sepia and humanizer; net >= -3 against variant-pre.
3. Check pass rate is at least the baseline's and no more than 5 points under variant-pre's.
4. `gate.py check --reference-condition variant-pre` passes and no reader-facing file carries a marker.

The -3 margin is there because an earlier revision was rejected over a single pair, which is inside the judge's noise.

If a rule fails, the result is reported as a failure. These cases then count as seen, and a further revision needs new held-out cases.
