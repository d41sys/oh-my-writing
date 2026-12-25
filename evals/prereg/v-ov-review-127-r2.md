# Pre-registration: v-ov-review-127-r2

Written and committed before running round 2 of `independent-review` `1.27.0` (r2). Decides whether `1.27.0` (r2) ships over `1.26.0` (`main` at `4d08aa2`). Decision rules do not change after results are observed.

## Background

In round 1 (`v-ov-review-127`, `claude-sonnet-5-5`, 11 cases × 3 reps), `independent-review` `1.27.0` passed `evals/gate.py check` (`rc=0`), improved deterministic pass rate by `+18.1 pts` (`84.8%` vs `66.7%`, with `9/9` vs `4/9` on fresh `heldout-ov-*` and `0` invented reading dates), beat `1.26.0` **`12–4`** (`75%`, `+8` net; `3–2` on `heldout-ov-*`) on blind judge, and swung **`+10`** against `baseline` (`5–19` → `9–13`). However, it missed strict pre-reg baseline parity (`9–13`) because `SKILL.md` Step 2 did not explicitly remind agents to copy short text artifacts verbatim between `BEGIN DOCUMENT` / `END DOCUMENT` lines (causing 0–3 losses on `heldout-ov-short-brief-no-date-bloat` where `skill` wrote `"Read the attached document, draft.md"`), and focused triage omitted `##` bucket headings and used fragile paragraph counts (`numbers:3` on `triage-rejects-unsupported-fix`).

Round 2 adds both explicit reminders to `SKILL.md` Step 2, Variant, and Output.

## Design

- **Cases (11 total):** Exact same 11 `independent-review/*` cases as `v-ov-review-127` (4 triage, 4 existing prompt, 3 `heldout-ov-*`).
- **Conditions:** `skill` (`1.27.0` r2), `variant-pre` (`1.26.0` at `main`), `baseline` (no skills).
- **Repeats:** 3 per `(case, condition)` (33 paired runs per condition).
- **Judge pairs:** `--judge-pairs skill:variant-pre,skill:baseline,variant-pre:baseline` (blind pairwise in both presentation orders).
- **Resumption:** Any host/judge error is resumed via `--resume` until 0 errors remain.

## SHIP / REVERT Decision Rules

**SHIP `independent-review` `1.27.0` (r2)** if and only if ALL four hold:

1. **Regression gate passes:** `evals/gate.py check <run-dir> --reference-condition variant-pre` exits `0`.
2. **Head-to-head upgrade win (`skill:variant-pre`):** Across all 11 cases, `skill` wins at least 60% of decided pairs (or leads by ≥ +3 net wins), AND `skill` wins at least as many decided pairs as `variant-pre` on the 3 `heldout-ov-*` cases.
3. **Baseline recovery (`skill:baseline` vs `variant-pre:baseline`):** `skill`'s net win balance (`wins - losses`) against `baseline` is strictly higher than `variant-pre`'s net win balance against `baseline`, AND `skill` achieves at least parity (`wins >= losses`) on triage (`4` triage cases) and improves over `1.26.0` on prompts.
4. **Zero invented reading dates & deterministic gain:** `0` invented reading-date failures across all 33 `skill` runs, `skill` pass rate strictly exceeds `variant-pre` (and ≥ 85% overall), and `skill` passes at least 8/9 on `heldout-ov-*`.

**REVERT** to `1.26.0` if any of Rules 1–4 fails.
