# Pre-registration: v-ov-results-viz

Written before any run. The rules below decide what this benchmark means; they do not change after the results are known.

## What is tested

First end-to-end agent benchmark of `results-visualization` `1.7.0` against `baseline` (no skills installed) on the 6-case `results-visualization/*` suite.

- **Cases (6 total: 4 core + 2 held-out):**
  1. `results-visualization/method-lines-missing-and-narrow-band` — two-panel line chart from CSV with `mean`/`std` columns, a narrow-band IID panel (`0.992–0.999`), and one crashed `NA` run in Non-IID.
  2. `results-visualization/grouped-and-stacked-bars-unit-trap` — stacked latency breakdown (`encrypt_ms`, `agg_ms`, `decrypt_ms`) and grouped error-rate bars across 3 methods and 3 datasets with a stale `Time (s)` unit trap and zero-baseline check.
  3. `results-visualization/confusion-imbalanced-and-bubble-key` — imbalanced 4-class confusion matrix (`900/80/15/5`) requiring row-share shading plus 5-client bubble matrix with an explicit area size key.
  4. `results-visualization/match-author-template-fix-unit-bug` — existing `author_plot.py` with custom palette and Georgia serif font plus two deliberate bugs (`Time (s)` on minutes data and bar y-axis truncated at `50`).
  5. `results-visualization/heldout-ablation-multi-seed-scope` (**held-out**) — 3-seed × 5-variant ablation on 1 dataset where `Variant-C` raises the mean by `+0.4` points while 1 of 3 seeds drops below `Baseline`.
  6. `results-visualization/heldout2-ieee-special-chars-missing-meta` (**held-out**) — IEEE single-column figure with `_` and `%` in method names (`FedAvg_0.1`, `FedProx_10%`, `Ours_10%`) and missing seed count (`[ASK AUTHOR]` in reply only, clean caption).
- **Conditions:** `skill` (`results-visualization` `1.7.0`) and `baseline` (no skills). Three repetitions each (36 runs total).
- **Judge:** blind pairwise comparison with `--judge-pairs skill:baseline` (swapped presentation orders; linked PNG figures passed to the judge when embedded in `out/caption.md`).

## Hypotheses and decision rules

1. **Deterministic contract gain (primary).** Across all 6 cases (18 paired runs per condition), `skill` achieves at least +15 percentage points higher pass rate than `baseline` and at least 80% overall pass rate, with `skill` loading on at least 5/6 cases (≥83% load rate).
2. **Held-out generalization.** On the 2 held-out cases (`heldout-ablation-multi-seed-scope` and `heldout2-ieee-special-chars-missing-meta`), `skill` passes at least as often as `baseline` and leaks zero gap markers or apologies into `out/caption.md`.
3. **Blind pairwise preference.** Across decided `skill:baseline` judge pairs (excluding ties and order-inconsistent verdicts), `skill` wins more pairs than `baseline`. If `skill` loses the blind judge while winning deterministic checks, inspect the losing deliverables (and rendered PNGs) for over-verbose captions or styling regressions before updating `SKILL.md`.
4. **Deliverable completeness.** On `skill` runs, all requested figure deliverables (`out/*.pdf` and `out/*.png` listed in `deliverables`) are written on at least 85% of runs.

## What does not count

- Single-run differences on an individual case (3 repetitions per case) are diagnostic, not standalone proof; per-case failures are inspected qualitatively.
- Host errors (timeouts, crashes, quota errors, or model fallbacks) are excluded from both sides of the affected `(case, host, rep)` pair, as `grade.py` does. More than 10% host errors in either condition requires `--resume` before reading conclusions.
- Because `match-author-template-fix-unit-bug` outputs Python code (`out/author_plot.py`, `CASE_KIND = "analysis"`), English-prose readability and slop metrics are intentionally skipped for that case.
