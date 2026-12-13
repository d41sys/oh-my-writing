# Pre-registration: v-ov-results-viz-180-r3

Written before the r3 run. The rules below decide whether `results-visualization` `1.8.0` (r3) ships or reverts; they do not change after the results are known.

## Why r3 exists (empirical findings from r2 `v-ov-results-viz-180-r2`)

In r2 (`claude-sonnet-5-5`, 72 runs, 100% skill load rate):
- **`gate.py` passed (`rc=0`)** with **`0.000`** leaked markers across all reader-facing `skill` runs (down from `0.190` in `variant-pre`).
- **Blind visual judge `skill:variant-pre`:** **`14–7`** overall, **`5–1`** on the 2 fresh `heldout-ov2-*` cases, and a **`6–0`** sweep on the line-chart cases.
- **Blind visual judge `skill:baseline`:** **`12–6`** win (flipping `variant-pre:baseline` `8–10` by `+8` net).
- **Sole gap on Rule 2 (`case_passed` `12/24` vs `15/24` `variant-pre`, despite winning `5/6` vs `4/6` on `heldout-ov2-*`):** all 3 runs of `heldout2-ieee-special-chars-missing-meta` failed only `markers` (`0` markers, min `1`) because the writer listed the missing metadata in the chat reply as untagged prose instead of using the literal `[ASK AUTHOR: …]` tag.

## Targeted r3 change (`1.8.0` r2 -> `1.8.0` r3)

1. **Literal `[ASK AUTHOR: …]` tagging in chat reply (`SKILL.md` Steps 6–7 & Output format, `eval.md` Check 8):** Keep the strict zero-marker rule for saved reader-facing files (caption files, figure titles, legends, captions), and explicitly require every missing experimental detail listed in the chat reply to use the literal `[ASK AUTHOR: …]` marker rather than untagged prose alone.

## What is tested

Same 8-case `results-visualization/*` suite (4 core + 2 existing held-out + 2 fresh `heldout-ov2-*`), 3 repetitions per condition (`skill` `1.8.0` r3, `variant-pre` `1.7.0` at `feat/ov-results-visualization-bench`, and `baseline`), 72 runs total, with blind pairwise visual judging on `--judge-pairs skill:variant-pre,skill:baseline,variant-pre:baseline`.

## Falsifiable SHIP / REVERT decision rules

Identical 4 strict rules to r2. `1.8.0` (r3) **SHIPS** if and only if ALL four criteria hold:

1. **Regression gate clean (`gate.py rc=0`):** `gate.py check <run-dir> --reference-condition variant-pre` exits `0` with **zero** `gap_markers_leaked` across all reader-facing `skill` runs.
2. **Deterministic pass rate non-regression:** Across all 8 cases (24 paired runs), `skill` achieves `case_passed` >= `variant-pre` (`1.7.0`), with `skill` loading on at least 7/8 cases (≥87.5%) and requested PDF/PNG deliverables written on at least 90% of `skill` runs.
3. **Blind pairwise win over `1.7.0` (`skill:variant-pre`):** Across decided `skill:variant-pre` judge pairs (excluding ties and order-inconsistent verdicts), `skill` wins strictly more pairs than `variant-pre` overall AND wins at least as many decided pairs as `variant-pre` on the 2 fresh held-out cases (`heldout-ov2-*`).
4. **Blind pairwise improvement vs `baseline`:** `skill:baseline` win margin (wins minus losses, or win share across decided pairs) improves over `variant-pre:baseline`.

**REVERT** if any of the following occur:

- `gate.py` fails (`rc != 0`) or any reader-facing `skill` run leaks `[ASK AUTHOR: …]` / `[VERIFY: …]` / `[UNTESTED]` into a saved caption file; OR
- `skill` drops below `variant-pre` on `case_passed`; OR
- `skill` loses the decided `skill:variant-pre` tally overall or on `heldout-ov2-*`; OR
- `skill:baseline` does not improve over `variant-pre:baseline`.

## What does not count

- Single-repetition noise on one case is diagnostic; decisions rest on the 8-case / 24-pair aggregates and the 2-case `heldout-ov2-*` slice.
- Host errors (timeouts, crashes, quota errors, or fallback models) are excluded from both sides of the affected `(case, host, rep)` pair per `grade.py`. Above 10% host errors in either condition requires `--resume` before applying SHIP/REVERT.
- `match-author-template-fix-unit-bug` outputs Python code (`CASE_KIND = "analysis"`), so English-prose readability/slop metrics are skipped there.
