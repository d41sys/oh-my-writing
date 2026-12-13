# Pre-registration: v-ov-report-124

Written and committed before any live benchmark run on the 1.24.0 revision or the three new held-out cases below. These rules decide whether `report-writing` `1.24.0` ships over `1.23.0` (`main`) and do not change after results are known.

## What is tested

`report-writing` `1.24.0` adds four targeted upgrades to `1.23.0` (`main`):

1. **Open-decision process-step framing:** keeps `"the decision remains open"` intact while cleanly separating (a) the unsettled final choice (no option recommended, no self-contradictory lean when deciding facts are missing, never `"we/I recommend/propose/advise"`) from (b) a concrete decision-unblocking process step from the notes, marked as subject to the decision-maker's sign-off.
2. **Mathematically guaranteed one-sided directional bounds:** allows stating the guaranteed lower or upper bound alongside the non-comparability warning when a definition change strictly lowers (or strictly raises) counts yet the newer period still moves the opposite way, without inventing a restated count.
3. **Labelled common-horizon / annualized equivalents for recurring costs:** allows clearly labelled scaled equivalents (`rate x 365` or `rate x 12` assuming the quoted rate holds) when comparing recurring daily or monthly quotes over a stated term or mismatched billing windows, while continuing to forbid unlabelled extrapolation of short pilot windows or unasked multi-year projections.
4. **Executive & post-mortem hygiene:** headline/subject and opening sentence build on each other without verbatim echo; blameless post-mortems explicitly separate **Trigger** from **Systemic causes**, reject `"human error"` as a root cause, and use concrete `Action | Type | Owner | Tracking` follow-up rows.

## Design

- **Cases (8 total — all `report-writing/*`):**
  - Existing 5 cases: `exec-summary-no-stated-recommendation`, `heldout-fleet-option-no-recommendation`, `heldout2-food-bank-definition-change`, `postmortem-blameless-from-blame-notes`, `vendor-comparison-mismatched-windows`.
  - 3 fresh held-out cases (authored after the general skill rules and never tuned on): `heldout-ov-open-decision-process-step`, `heldout-ov-definition-change-bound`, `heldout-ov-postmortem-trigger-vs-cause`.
- **Primary A/B run conditions:**
  - `skill`: `report-writing` `1.24.0` (working tree / branch commit holding this file).
  - `variant-pre`: `report-writing` `1.23.0` (`--variant pre=main`).
  - `baseline`: no skills installed.
- **Competitor pass (reported separately, after primary A/B):**
  - `--condition competitor:surendranb-business-reports` on the same 8 cases, judged blind on `skill:competitor-surendranb-business-reports` (when the competitor pack is registered in `evals/competitors.json`).
- **Repetitions:** 3 repetitions per `(case, condition)` = 24 paired runs per judge pair (9 paired runs on the 3 fresh `heldout-ov-*` cases, 15 paired runs on the 5 existing cases).
- **Primary judge pairs:** `--judge-pairs skill:variant-pre,skill:baseline,variant-pre:baseline`.
- **Error policy:** Every host/API error is resumed (`--resume`) before reading results; more than 5% unrecovered host errors in any condition renders the run inconclusive until resolved.

## Decision rules (SHIP vs REVERT)

All SHIP/REVERT conditions below are computed strictly from the primary run's deterministic grades, `gate.py check --reference-condition variant-pre`, and the three pre-registered judge pairs (`skill:variant-pre`, `skill:baseline`, `variant-pre:baseline`). Ties and inconsistent judge verdicts are excluded from decided-pair counts.

**`report-writing` `1.24.0` SHIPS if and only if ALL four criteria hold:**

1. **Deterministic quality & no regression:**
   - Overall case pass rate of `skill` (1.24.0) across all 8 cases is **>= `variant-pre` (1.23.0)** (no net regression in case pass rate, and at least as high as `baseline`).
   - Across the 5 existing `report-writing/*` cases, `skill` drops by **at most 1 passed run out of 15** relative to `variant-pre`, with **0** new `no_added_facts` or `not_regex` (invented recommendation / blame / invented owner) failures relative to `variant-pre`.
   - `evals/gate.py check <run-dir> --reference-condition variant-pre` records **0 gated FAIL** metrics on `report-writing`.
2. **Direct blind-judge win or parity over `1.23.0` (`skill:variant-pre`):**
   - Across all 8 cases, `skill` wins **strictly more decided pairs** than `variant-pre` (`skill_wins > variant_pre_wins`) on `skill:variant-pre`, **OR** ties on `skill:variant-pre` while beating `variant-pre` on the 3 fresh `heldout-ov-*` cases (`heldout_skill_wins > heldout_variant_pre_wins`) AND achieving a higher overall case pass rate than `variant-pre`.
3. **Blind-judge improvement over `baseline` (`skill:baseline` vs `variant-pre:baseline`):**
   - On `skill:baseline` across all 8 cases, `skill` wins **strictly more decided pairs than `baseline`** (`skill_wins > baseline_wins`).
   - Net blind-judge margin over `baseline` (`skill_wins - baseline_wins` on `skill:baseline`) is **>=** `variant-pre`'s net margin over `baseline` (`variant_pre_wins - baseline_wins` on `variant-pre:baseline`).
4. **Fresh held-out generalization (`heldout-ov-*`, 3 cases × 3 reps = 9 pairs):**
   - On the 3 fresh held-out cases, `skill` passes at least **7 of 9 runs** (and >= `variant-pre`), and does not lose on `skill:variant-pre` (`heldout_skill_wins >= heldout_variant_pre_wins`).

**REVERT rule:** If any of criteria 1–4 fails, revert `skills/report-writing/` to `1.23.0` (`main`) while keeping the 3 fresh `heldout-ov-*` cases and this pre-registration file on record.

## Reported, not gating

- Per-case deterministic check pass rates and `skill:variant-pre`, `skill:baseline`, `variant-pre:baseline` splits for all 8 cases (highlighting `heldout-fleet-option-no-recommendation`, `vendor-comparison-mismatched-windows`, and `heldout2-food-bank-definition-change`).
- Competitor pass results (`competitor:surendranb-business-reports` vs `skill` and `baseline` on pass rate, `no_added_facts`, and blind preference).
- Key `stats.py` deltas (`invented_facts`, `slop_per_1000w`, `repeated_sentences`, `repeated_caveats`, `sentence_length_cv`).
