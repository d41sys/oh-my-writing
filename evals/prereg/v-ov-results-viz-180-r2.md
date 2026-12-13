# Pre-registration: v-ov-results-viz-180-r2

Written before the r2 run. The rules below decide whether `results-visualization` `1.8.0` (r2) ships or reverts; they do not change after the results are known.

## Why r2 exists (empirical findings from r1 `v-ov-results-viz-180`)

In r1 (`claude-sonnet-5-5`, 72 runs, 100% skill load rate), `1.8.0` beat `1.7.0` (`variant-pre`) **`9–4` (`+5`)** on the blind visual judge (sweeping the multi-panel line-chart cases **`3–0`**) and improved `skill:baseline` from `6–15 (-9)` to `7–13 (-6)`, with mechanical pass rate `54.2%` vs `50.0%` `variant-pre` and `0.000` slop. However, `gate.py` failed (`rc=1`) because 2 of 21 reader-facing runs (`grouped-and-stacked-bars-unit-trap` r2 & r3) appended a `Notes:` block containing `[ASK AUTHOR: ...]` inside the saved `out/caption.md` file. Qualitative inspection of `skill:baseline` losses on the line-chart cases also surfaced two concrete gaps: the `mark_gaps` vertical dotted line lacked a compact in-plot `"NA"` label, and some captions noted only `"different y-scales"` without stating the exact y-axis limits of each panel.

## Targeted r2 changes (`1.8.0` r1 -> `1.8.0` r2)

1. **Strict reader-facing file marker isolation (`SKILL.md`, `references/tables-and-captions.md`, `eval.md`):** Explicitly rule that saved reader-facing deliverables (caption files, figure titles, legends, captions) must hold zero `[ASK AUTHOR: …]`, `[VERIFY: …]`, or `[UNTESTED]` markers and no appended hand-over or process `Notes:` block; all open questions and hand-over notes belong strictly in the chat reply.
2. **Compact in-plot `"NA"` label on missing-value cues (`scripts/plotstyle.py`, `references/house-style.md`, `references/spec-format.md`):** When `mark_gaps=True` draws the vertical dotted cue at a `NaN` gap in `method_lines`, place a small `"NA"` annotation strictly inside the top of the axes (with subtle translucent white background and edge-safe alignment) without interpolating the broken curve.
3. **Exact per-panel y-axis range disclosure (`SKILL.md`, `references/tables-and-captions.md`, `references/uncertainty-and-axes.md`, `eval.md`):** When panels use different y-scales or a narrow y-band, state the exact y-axis limits of each panel in the caption once rather than only writing that scales differ.

## What is tested

Same 8-case `results-visualization/*` suite (4 core + 2 existing held-out + 2 fresh `heldout-ov2-*`), 3 repetitions per condition (`skill` `1.8.0` r2, `variant-pre` `1.7.0` at `feat/ov-results-visualization-bench`, and `baseline`), 72 runs total, with blind pairwise visual judging on `--judge-pairs skill:variant-pre,skill:baseline,variant-pre:baseline`.

## Falsifiable SHIP / REVERT decision rules

`1.8.0` (r2) **SHIPS** if and only if ALL four criteria hold:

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
