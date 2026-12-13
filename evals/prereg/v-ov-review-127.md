# Pre-registration: v-ov-review-127

Written and committed before any live run of `independent-review` 1.27.0. This document fixes the cases, conditions, judge pairs, and SHIP/REVERT rules for deciding whether `independent-review` 1.27.0 replaces 1.26.0 (`main` at `4d08aa2`). The rules do not change once results are known.

## Hypothesis

Upgrading `independent-review` from 1.26.0 to 1.27.0 will:

1. Eliminate residual invented reading dates by removing `The reader reads this on (optional): {{READING_DATE}}` and unconditional reading-date references from the default fenced reviewer prompt block, keeping reading-date instructions strictly conditional outside the fence.
2. Eliminate short-brief boilerplate losses by scaling prompt ceremony to brief scope (omitting weekday/date checks on dateless documents, omitting fix instructions when the author asks only for a prioritized problem list, and dropping `Reviewer-Model:`/`Read:`/`VERDICT:` metadata headers on lean practical briefs).
3. Flip triage performance from a loss to a win by introducing focused triage mode for author-supplied findings sorted into explicit user-requested decision buckets, dropping full-review metadata header ceremony and 6-column table padding while keeping all source-verification and anti-fabrication rules intact.
4. Preserve clean analytical prompt quality while adding optional multi-reviewer lens diversity and an optional belief-update check for analytical/research drafts.

## Cases (11 total)

- **Existing triage cases (3):**
  - `independent-review/triage-rejects-unsupported-fix`
  - `independent-review/heldout-triage-rejects-contradicted-fix`
  - `independent-review/heldout3-triage-trip-letter`
- **Existing reviewer-prompt subset (5, spanning dateless short briefs, dated operational sheets, and decision memos):**
  - `independent-review/reviewer-prompt-no-leak`
  - `independent-review/heldout6-community-fridge-reviewer-prompt`
  - `independent-review/heldout10-allotment-welcome-reviewer-prompt`
  - `independent-review/heldout12-kiln-firing-reviewer-prompt`
  - `independent-review/heldout15-jam-morning-reviewer-prompt`
- **Fresh held-out cases written after 1.27.0 rules and never tuned on (3):**
  - `independent-review/heldout-ov-short-brief-no-date-bloat`
  - `independent-review/heldout-ov-triage-user-buckets`
  - `independent-review/heldout-ov-analytical-memo-prompt`

## Design

- **Conditions:**
  - `skill`: `independent-review` 1.27.0 (branch `feat/ov-independent-review-127`)
  - `variant-pre`: `independent-review` 1.26.0 (`--variant pre=main`, `4d08aa2`)
  - `baseline`: no skills installed
  - `competitor:kdense-peer-review`: third-party peer-review pack (included for descriptive comparison when registered in `evals/competitors.json`)
- **Repeats:** 3 repetitions per (case, condition) (`--repeat 3`), yielding 33 paired runs per condition across the 11 cases (9 on fresh `heldout-ov-*`, 12 on triage, 12 on existing prompt cases).
- **Judge pairs:** `--judge-pairs skill:variant-pre,skill:baseline,variant-pre:baseline` (blind pairwise judge in both presentation orders; ties and order-inconsistent verdicts excluded from decided-pair tallies).
- **Resumption:** Any host/transport error is resumed (`--resume`) until every scheduled run and judge pair finishes cleanly.

## SHIP / REVERT Decision Rules

Every criterion below is evaluated strictly from `grade.py` deterministic results and the exact three judged pairs (`skill:variant-pre`, `skill:baseline`, `variant-pre:baseline`):

**SHIP `independent-review` 1.27.0** if and only if ALL four conditions hold:

1. **Head-to-head improvement over 1.26.0 (`skill:variant-pre`):** Across all decided `skill:variant-pre` pairs over the 11 cases, `skill` wins at least 60% of decided pairs (or leads by at least +3 net wins), AND `skill` wins at least as many decided pairs as `variant-pre` on the 3 fresh `heldout-ov-*` cases.
2. **Improvement and non-loss against `baseline` (`skill:baseline` vs `variant-pre:baseline`):** `skill`'s net win balance (`wins - losses`) against `baseline` across the 11 cases is strictly higher than `variant-pre`'s net win balance against `baseline`, AND `skill` wins at least as many decided `skill:baseline` pairs as `baseline` overall.
3. **Triage recovery:** Across the 4 triage cases (12 runs), `skill` wins at least 50% of decided `skill:baseline` pairs AND wins more decided `skill:variant-pre` pairs than `variant-pre`.
4. **Zero invented reading dates and check integrity:** `skill` records 0 `no_added_facts` failures caused by an invented reading date across all 33 runs, AND `skill`'s overall deterministic case pass rate is at least 90% and no more than 3 percentage points below `variant-pre`.

**REVERT to 1.26.0** if ANY of the following occurs:

1. `variant-pre` wins more decided `skill:variant-pre` pairs than `skill` overall or on the 3 fresh `heldout-ov-*` cases.
2. `skill` loses overall to `baseline` (`skill` wins < `baseline` wins on decided `skill:baseline` pairs) or achieves a lower net win balance vs `baseline` than `variant-pre`.
3. `skill` invents a reading date on any prompt case (failing `no_added_facts` with an added date) or drops more than 3 percentage points below `variant-pre` in overall deterministic pass rate.
4. Any of the four SHIP conditions fails to be met.

## Reported Descriptively (Not Part of SHIP / REVERT Gate)

- `competitor:kdense-peer-review` deterministic pass rate, skill load rate, and optional head-to-head comparison against `skill` and `baseline`.
- Per-case breakdown of deterministic check failures and blind-judge reasons across all 11 cases.
- Optional Stage-2 `review_stage.py` results (planted-defect recall, `must_tell` recall, and `--outside-facts` counts) on cases carrying `review_stage`.
