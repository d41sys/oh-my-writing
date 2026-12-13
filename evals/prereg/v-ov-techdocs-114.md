# Pre-registration: v-ov-techdocs-114

Written and committed before any live run on the fresh held-out cases below. The decision rules determine whether `technical-docs` `1.14.0` ships over `1.13.1` (`main`) and do not change after results are known.

## Background

In `v-fix2-opus`, `technical-docs` (`1.13.1`) regressed from 8–2 (`v-final5-opus`) to 2–6 against unassisted baseline (`skill:baseline`). Inspection of paired outputs identified two concrete failure modes:

1. **Changelog retention drops**: `1.13.1` dropped issue references (`Closes #...`), planned-support qualifiers (`"yet"`), platform test-coverage gaps (`"not tested on <OS>"`, misclassified as internal notes), and user-relevant `chore`/`docs` commits.
2. **Missing CLI/script code edge-case audit**: in READMEs built from source code, `1.13.1` lacked an explicit checklist to inspect for destructive or silent edge cases (same-path input/output truncation, silent overwrite defaults, encoding/BOM and line-ending assumptions, unguarded I/O failures).

Version `1.14.0` adds an explicit Changelog Retention Checklist, a CLI/script code edge-case audit step for READMEs and reference docs, reinforced single-mode structure, and clear sentence-level syntax rules for global technical readers.

## Design

- **Cases** (all 7 `technical-docs/*` cases):
  - Existing (4):
    - `technical-docs/heldout2-changelog-breaking-default`
    - `technical-docs/mixed-tutorial-and-reference-request`
    - `technical-docs/pr-body-no-invented-results`
    - `technical-docs/readme-from-cli-script`
  - Fresh held-out (3, written after the general skill rules and never tuned on):
    - `technical-docs/heldout-ov-changelog-retains-platform-gap`
    - `technical-docs/heldout-ov-cli-readme-destructive-edge-case`
    - `technical-docs/heldout-ov-pr-briefing-concise`
- **Primary conditions**:
  - `skill` (`technical-docs` `1.14.0`, this branch)
  - `variant-pre` (`--variant pre=main`, `technical-docs` `1.13.1`)
  - `baseline` (no skills)
- **Competitor pass** (separate reporting pass, `--resume` onto the same results directory):
  - `competitor:surendranb-tech-docs`
  - `competitor:plain-writing`
- **Repetitions**: 3 repeats per `(case, condition)` (21 runs per primary condition; 9 runs per condition on the 3 fresh `heldout-ov-*` cases).
- **Primary blind judge pairs**: `--judge-pairs skill:variant-pre,skill:baseline,variant-pre:baseline` (both presentation orders; ties and inconsistent verdicts excluded from decided pairs).
- **Competitor blind judge pairs** (competitor pass only): `--judge-pairs skill:competitor`.
- **Host errors**: any errored writer or judge call is retried via `--resume` until 0 host errors remain.

## Decision rules (SHIP / REVERT)

All rules below are computed directly from deterministic `grade.py` checks and the three primary `--judge-pairs` (`skill:variant-pre`, `skill:baseline`, `variant-pre:baseline`):

1. **Direct upgrade win (`skill:variant-pre`)**:
   - Across all 7 cases (21 pairs), `skill` wins strictly more decided pairs than `variant-pre`, with `skill` win share >= 60% and net wins (`skill_wins - variant_pre_wins`) >= +3 (if fewer than 10 pairs are decided overall, net wins >= +2 suffices).
   - On the 3 fresh `heldout-ov-*` cases (9 pairs), `skill` does not trail `variant-pre` (`skill_wins >= variant_pre_wins`).
2. **Reversal of baseline regression (`skill:baseline` vs `variant-pre:baseline`)**:
   - Across all 7 cases, `skill` achieves at least parity against baseline (`skill_wins >= baseline_wins` on `skill:baseline`).
   - `skill` strictly improves net wins over baseline compared with `1.13.1`: `(skill_wins - baseline_wins) > (variant_pre_wins - baseline_wins)` across `skill:baseline` vs `variant-pre:baseline`.
3. **Deterministic check floor and no regressions**:
   - `skill` passes at least 19 of 21 runs (>= 90%) across all 7 cases, and at least 8 of 9 runs on the 3 fresh `heldout-ov-*` cases.
   - `skill` passes at least as many total runs as `variant-pre` (`skill_passed >= variant_pre_passed`).
   - Zero `no_added_facts` or leaked-marker failures for `skill` across all 9 runs of the 3 fresh `heldout-ov-*` cases.

**SHIP** `technical-docs` `1.14.0` if and only if rules 1, 2, and 3 all hold.
**REVERT** `skills/technical-docs/` to `1.13.1` if any of rules 1–3 fails; keep the 3 fresh `heldout-ov-*` cases and this pre-registration file in the repository.

## Reported, not decided

- Per-case breakdown of `skill:variant-pre`, `skill:baseline`, and `variant-pre:baseline` (especially the 3 fresh `heldout-ov-*` cases vs the 4 existing cases).
- Competitor pass results (`competitor:surendranb-tech-docs` and `competitor:plain-writing`) on deterministic checks, load rates, and `skill:competitor` blind judge pairs.
- `stats.py` deterministic prose metrics (invented facts, lost required facts, slop density, length deviation, repeated caveats) for `skill` vs `variant-pre` and `baseline`.
