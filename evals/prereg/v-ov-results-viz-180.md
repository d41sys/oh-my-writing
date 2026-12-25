# Pre-registration: v-ov-results-viz-180

Written before any run. The rules below decide whether `results-visualization` `1.8.0` ships or reverts; they do not change after the results are known.

## What is tested

Controlled A/B evaluation of `results-visualization` `1.8.0` (`skill`, working tree on `feat/ov-r1-results-viz-180`) against `results-visualization` `1.7.0` (`variant-pre`, commit on `feat/ov-results-visualization-bench`) and `baseline` (no skills installed) across all 8 cases in `evals/cases/results-visualization/`.

- **Core cases (4):**
  1. `results-visualization/method-lines-missing-and-narrow-band` — two-panel learning curves with a narrow IID band (`0.992–0.999`), `±1 SD` over 5 seeds, and one crashed `NA` run (the `0-2` blind-judge loss case in `v-ov-results-viz`).
  2. `results-visualization/grouped-and-stacked-bars-unit-trap` — stacked latency breakdown and grouped error bars with stale seconds-vs-milliseconds trap and greyscale readability.
  3. `results-visualization/confusion-imbalanced-and-bubble-key` — imbalanced 4-class confusion matrix (`900/80/15/5`) plus 5-client bubble matrix with size key.
  4. `results-visualization/match-author-template-fix-unit-bug` — preserve author Georgia serif template while fixing only the unit label (`Time (s)` on minutes) and truncated y-axis (`50`).
- **Existing held-out cases (2):**
  5. `results-visualization/heldout-ablation-multi-seed-scope` — 3-seed × 5-variant ablation on 1 dataset where seed 3 reverses the mean gain.
  6. `results-visualization/heldout2-ieee-special-chars-missing-meta` — IEEE single-column figure with `_`/`%` method names and missing seed count (`[ASK AUTHOR]` in reply only).
- **Fresh held-out cases introduced for this revision (2):**
  7. `results-visualization/heldout-ov2-learning-curve-gap-and-bands` — two-panel coastal acoustic macro-F1 curves (`KelpSound-8`), narrow `Calm-Sea` band (`0.942–0.968`), `±1 SD` over 6 seeds, crashed `SpecTrim` epoch-80 gap, explicit path handover.
  8. `results-visualization/heldout-ov2-imbalanced-triage-confusion` — imbalanced 4-class triage confusion matrix (`ScanTriage-4`, `520/56/16/8`) plus per-clinic grouped bars (`4`-fold `±1 SD`), testing rare-class denominator reporting (`3/8`), dominant off-diagonal confusion (`Critical` -> `Urgent`), and explicit script/figure handover.
- **Conditions:** `skill` (`1.8.0`), `variant-pre` (`1.7.0` at `feat/ov-results-visualization-bench`), and `baseline` (no skills). Three repetitions each (72 runs total).
- **Judge:** blind pairwise comparison with `--judge-pairs skill:variant-pre,skill:baseline,variant-pre:baseline` (both presentation orders; linked PNG figures passed to the judge when embedded in `out/caption.md`).

## Changes under test (`1.7.0` -> `1.8.0`)

1. **`plotstyle.py` visual hierarchy (`series_styles`):** `highlight` switches from dashed `"--"` to solid `"-"` with bolder `linewidth: 2.0` (`zorder: 5`); baselines use non-solid linestyles first (`"--"`, `"-."`, `":"`, `"-"`) at quieter `linewidth: 1.4` (`zorder: 3`).
2. **`plotstyle.py` multi-panel shared top legend & gap cue (`method_lines`):** multi-panel line figures default to one wrapped shared top legend (`legend="top"`) clearing panel titles and keeping legends off curves; missing values keep lines broken (never interpolated) and draw an unobtrusive vertical dotted cue (`mark_gaps=True` default) while preserving the `check:` warning.
3. **General craft rules (`SKILL.md`, `references/house-style.md`, `references/tables-and-captions.md`, `references/spec-format.md`, `eval.md`):** rare-class denominator and dominant off-diagonal confusion reporting on imbalanced diagnostics, explicit saved figure and script/spec paths in handover, and clear visual + caption treatment of missing runs.

## Falsifiable SHIP / REVERT decision rules

`1.8.0` **SHIPS** if and only if ALL four criteria hold:

1. **No deterministic regression vs `1.7.0` (`variant-pre`) and strong beat vs `baseline`:**
   - Across all 8 cases (24 paired runs), `skill` (`1.8.0`) achieves overall deterministic pass rate >= `variant-pre` (`1.7.0`) (at most 1 paired run worse is tolerated only if due to non-systematic host variance, never a repeatable failure), AND at least 85% overall pass rate, AND at least +15 percentage points above `baseline`.
   - On the 2 fresh held-out cases (`heldout-ov2-*`, 6 paired runs), `skill` passes at least 5/6 runs (≥83%) and leaks zero gap markers into `out/caption.md`.
   - Skill load rate on `skill` is at least 7/8 cases (≥87.5%).
2. **Blind pairwise upgrade over `1.7.0` (`skill:variant-pre`):**
   - Across decided `skill:variant-pre` judge pairs (excluding ties and order-inconsistent verdicts), `skill` wins strictly more pairs than `variant-pre` (win share > 50%), AND on the two multi-panel learning-curve gap cases (`method-lines-missing-and-narrow-band` + `heldout-ov2-learning-curve-gap-and-bands`), `skill` wins at least as many decided pairs as `variant-pre` (reversing the `0-2` visual-hierarchy loss).
3. **Blind pairwise win over `baseline` (`skill:baseline`):**
   - Across decided `skill:baseline` judge pairs across all 8 cases, `skill` wins more pairs than `baseline` and does not drop below `variant-pre:baseline` win share by more than 5 percentage points.
4. **Deliverable completeness:**
   - All requested figure deliverables (`out/*.pdf` and `out/*.png` in `deliverables`) are written on at least 90% of `skill` runs.

**REVERT** if any of the following occur:

- `skill` drops below `variant-pre` by more than 4 percentage points on deterministic pass rate across the 8 cases; OR
- `skill` loses the decided `skill:variant-pre` blind judge tally (wins < losses) across the 8 cases; OR
- `skill` loses the decided `skill:baseline` blind judge tally; OR
- Any repeatable visual regression (clipped top legend, missing curve, broken PDF/PNG) appears in `skill` outputs.

## What does not count

- Single-repetition fluctuations on one case are diagnostic; decisions rest on the 8-case / 24-pair aggregates and the 2-case learning-curve slice.
- Host errors (timeouts, crashes, quota errors, or fallback models) are excluded from both sides of the affected `(case, host, rep)` pair per `grade.py`. Above 10% host errors in any condition requires `--resume` before applying SHIP/REVERT.
- `match-author-template-fix-unit-bug` outputs Python code (`CASE_KIND = "analysis"`), so English-prose readability/slop metrics are skipped there.
