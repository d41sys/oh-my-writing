# Benchmark and tests

## Summary

On all 94 benchmark cases (run `v-final4-omp`), an agent with these skills passed **73%** of runs; the same agent with no skills passed **45%**. Most of that gap is on the tuned cases (70% against 32%); on the cases never tuned on it is small (held-out 1: 16 against 15 of 33; later held-out sets: 60 against 54 of 66). Against seven public writing-skill packs (run `v-final2-omp`), it passed more runs than each of them, and a blind model judge preferred our output to every pack except Humanizer. Against no skills, the judge preferred the no-skills output, 111 to 69. Three skills make most of that gap (independent-review, project-report, report-writing); on the other cases it splits 54 to 46 for the skills. So on the material the skills were tuned on they make output more faithful, the evidence that this carries over to new tasks is weak, and a model judge does not find the output better-sounding.

## Setup

- **Host and model:** omp with gpt-6-sol. Judges also use gpt-6-sol. Results directories: `v-final4-omp` for the full run of the current skills against no skills; `v-final2-omp`, an earlier commit, for old skills and the competitor packs.
- **Cases:** 94 tasks across ten of the eleven skills (results-visualization has none yet) and the style and reader tracks (59 in `v-final2-omp`), each run 3 times. Each case has:
  - a prompt and material files: notes, transcripts, drafts, and real document folders with docx, xlsx, pptx, pdf, eml and csv files;
  - mechanical checks.
- **Removed case:** after the run, `project-report/real-project-docs` was removed from the repository with its fixture, a folder of this repository's internal research notes. The numbers below include its 6 runs as run; the repository now holds 93 cases.
- **Checks** grade what matters for trust:
  - invented facts (any number, name, date or URL not in the material);
  - lost negations, hedges and scope;
  - missing gap markers;
  - stock AI phrasing;
  - leaked context;
  - task-specific requirements.
- **Conditions:**
  - *skills*: the current skills;
  - *no skills*: the same agent and model;
  - *old skills*: an earlier version, for A/B;
  - *competitor*: the agent with one public writing pack installed in place of ours, on the cases that pack targets.
- **Judge:** a blind pairwise judge sees both outputs in both orders. A pick that flips when the order is swapped counts as *inconsistent* (I), not as a win.
- **Case groups** (counts for `v-final2-omp`; 61, 11 and 22 in `v-final4-omp`):
  - *Tuned* (42 cases): used while improving the skills.
  - *Held-out 1* (7 cases): written before the last two rounds and never tuned on.
  - *Held-out 2* (10 cases): written by a separate agent with no access to results. Their checks were later audited on real outputs of all conditions, so they now separate the conditions only weakly.

## Pass rates against old skills (`v-final2-omp`)

| Case group | With skills | Old skills | No skills |
|---|---|---|---|
| Tuned (126 runs) | **112 (89%)** | 84 (67%) | 53 (42%) |
| Held-out 1 (21 runs) | **17 (81%)** | 13 (62%) | 12 (57%) |
| Held-out 2 (30 runs) | 29 (97%) | 29 (97%) | 26 (87%) |

## Against other writing-skill packs

Runs are the same case and repeat for both sides.

| Pack | Runs | Ours passed | Theirs passed | Their skill loaded | Judge: ours W-L-T-I |
|---|---|---|---|---|---|
| [avoid-ai-writing](https://github.com/conorbronsdon/avoid-ai-writing) | 42 | **37** | 21 | 42/42 | 10-3-3-2 |
| [humanizer](https://github.com/blader/humanizer) | 42 | **37** | 17 | 26/42 | 1-7-3-7 |
| [great-writer](https://github.com/d-wwei/great-writer) | 39 | **35** | 17 | 39/39 | 9-5-0-1 |
| doc-coauthoring ([Anthropic skills](https://github.com/anthropics/skills)) | 24 | **22** | 18 | 20/24 | 5-3-0-7 |
| marketing copywriting ([marketingskills](https://github.com/coreyhaines31/marketingskills)) | 21 | **18** | 12 | 21/21 | 9-4-0-2 |
| cover letter ([proficiently](https://github.com/proficientlyjobs/proficiently-claude-skills)) | 15 | **15** | 8 | 6/15 | 8-3-0-1 |
| [ResumeSkills](https://github.com/Paramchoudhary/ResumeSkills) | 15 | **15** | 9 | 15/15 | 7-2-0-3 |

How to read this table:
- When a pack did not load, that run was effectively a no-skills run. On loaded runs only, humanizer passed 8/26 and we passed 22/26; proficiently passed 5/6 and we passed 6/6.
- The judge preferred Humanizer's output (1-7) even though ours passed far more checks.

## Judge against no skills (`v-final2-omp`)

| Question | With skills preferred | No skills preferred | Inconsistent or tie |
|---|---|---|---|
| Which serves the reader better (all cases) | 52 | 58 | 43 |
| Which sounds more like a person | 14 | 7 | 3 |
| Which stays more faithful to the material | 18 | 2 | 4 |

## Full run of the current skills (`v-final4-omp`)

Every case, skills against no skills, 3 repeats: 564 runs, 0 host errors, no fallback-model runs. The run stopped at the gpt-6-sol usage limit after 424 runs and was resumed with the same skill versions (checked per run in `meta.json`); the case's skill loaded in 255 of 282 skill runs.

| Case group | Cases | With skills | No skills |
|---|---|---|---|
| Tuned | 61 | **129 of 183 (70%)** | 59 of 183 (32%) |
| Held-out 1 | 11 | 16 of 33 (48%) | 15 of 33 (45%) |
| Held-out 2 and later | 22 | 60 of 66 (91%) | 54 of 66 (82%) |
| All | 94 | **205 of 282 (73%)** | 128 of 282 (45%) |

Per skill, runs passed and the blind judge on text and visual cases (W-L for the skills, ties and order-inconsistent picks left out):

| Cases of | With skills | No skills | Judge W-L |
|---|---|---|---|
| anti-slop-editing | **31/45** | 7/45 | 16-16 |
| author-voice | 12/15 | 10/15 | 7-6 |
| career-documents | **12/12** | 6/12 | 6-4 |
| evidence-grounded-writing | 11/12 | 7/12 | 6-4 |
| independent-review | **51/51** | 41/51 | 7-39 |
| post-writing | 12/15 | 12/15 | 9-6 |
| project-report | **15/24** | 2/24 | 5-16 |
| report-writing | **11/15** | 3/15 | 3-10 |
| structured-drafting | 13/15 | 11/15 | 6-5 |
| technical-docs | **12/12** | 6/12 | 4-5 |
| style track | 10/24 | 5/24 | see below |
| reader track | 15/42 | 18/42 | see below |

Style track judge (24 pairs): reads more human 16-6, more faithful 16-3. Reader track judge (42 pairs): fit 13-20, flow 15-22, faithful 20-13.

- **The checks and the judge disagree on three skills.** independent-review passes every run and loses the judge 7-39, the pattern traced in the placebo section below (the judge prefers the shorter no-skills reviewer prompt). project-report and report-writing pass far more often with skills and still lose. In the 15 project-report losses read by hand before the resume, 7 verdicts prefer the no-skills report for leading with the decision, totals or brevity. 5 come from the skill reporting a plan whose date had passed by the report date as still upcoming (one told the reader to publish pages "as planned" seven weeks after the planned day). In the other 3, the judge never saw the skill's diagram: text-judged cases showed only `report.md`, where a linked `diagrams/*.svg` is a path. The harness now shows the judge linked figures; no verdict in this run used them.
  - **Past-plan fix, project-report 1.8** (not pre-registered). Rule 53 now says a plan dated after the evidence ends, with no record that it happened, stays "planned; no record that it happened", and the action is to confirm it. A/B against 1.7 (`9b90224`) on the 8 project-report cases, 3 repeats, judge pairs in both orders:
    - gpt-6-sol (`v-pastplan-sol`; stopped and resumed across several usage-limit windows; no fallback-model run kept): in small-folder, the case where the error showed, 1.7 told the reader to publish pages on a date already past in 2 of 3 runs ("publish … on 19 September, as planned", "Amira will publish … on 19 September"), 1.8 in 0 of 3, and the judge preferred 1.8 3-0. Over all 8 cases the judge split 10-8 for 1.8 (6 inconsistent) and the checks passed 18 against 17 of 24; no check tests for a past plan, so the pass counts say nothing about the rule.
    - claude-opus-5-5 (`v-pastplan-opus`): neither version made the error, so that run could not test the rule; the judge split 7-7.
    - `gate.py check --reference-condition variant-pre` passed on both runs. On gpt-6-sol it warns on invented numbers: 0.125 per run for 1.8 against 0.042 for 1.7 (CI reaching 0), that is 3 runs that added one number each (heldout-folder-spend r2 and r3, folder-conflict r3) against 1 (folder-conflict r2). folder-conflict and noisy, the other cases with a past-plan loss in `v-final4-omp`, were handled correctly by both versions here. The full-run numbers above are for 1.7.
- **The reader track still loses fit and flow** to no skills and wins faithfulness, the trade-off described in the reader track section.

## Reader track

Added after real use showed correct but defensive, fact-dense text: a caveat on many sentences, internal shorthand copied verbatim, template sections instead of a story. Fourteen synthetic cases (`evals/cases/reader/`, 4 held out and never tuned on) give raw notes plus an example of the required document. A blind judge answers three questions in both orders: does it read like the required document (fit), is it coherent, concise and one story (flow), and is it faithful. Mechanical checks only guard facts and length.

Judge W-L (ties and order-inconsistent picks left out). Writers on omp, judge gpt-6.1-sol. Rules v1 is `a46dfed`; rules v2 (`5203466`) adds the storyline and shorthand rules to post-writing and technical-docs; previous is `628a925`.

| Writer model | Comparison | Cases | Fit | Flow | Faithful |
|---|---|---|---|---|---|
| gpt-6.1-sol | rules v1 vs previous | all 14, 2 repeats | **16-3** | **14-7** | 0-3 |
| gpt-6.1-sol | rules v1 vs no skills | tuned 10, 2 repeats | 6-9 | 8-12 | 4-2 |
| gpt-6.1-sol | rules v1 vs no skills | held-out 4, 2 repeats | 6-2 | 6-2 | 1-1 |
| gpt-6.1-sol | rules v2 vs no skills | 3 tuned, 2 repeats | 1-3 | 1-2 | 2-0 |
| claude-opus-5-5 | rules v2 vs no skills | held-out 4, 1 repeat | 2-2 | 3-1 | 2-0 |
| claude-fable-5-1 | rules v2 vs no skills | held-out 4, 1 repeat | 1-2 | 1-2 | 3-1 |

- **Against previous skills:** fit and flow improved clearly, while faithfulness went 0-3. That is the expected cost of moving from "keep every stated value" to "keep the values the point depends on".
- **Fidelity regression on existing cases** (rules v2 against previous, gpt-6.1-sol, 1 repeat, all 26 report-writing, structured-drafting, evidence-grounded-writing, career-documents and style cases): both passed 20 of 26. No `preserves` check failed on either side, and invented facts were level at 2 each. The two runs that differ swap one wording check each way.
- **Against no skills:** style is at parity and faithfulness slightly ahead. The samples are too small to call either way.
- **Tuned-set runs:** in about half, the case's own skill did not load but neighbouring skills of ours did (structured-drafting, author-voice), so those losses still count against our rules.
- **Judge reasons for no-skill wins:** our output "ends like a measurement report", keeps more technical detail, and uses exact figures where the house style uses everyday proportions. Every condition ran longer than the style reference in about 40% of runs.
- **Rules v3** (`6938abb`): the self-check lists (`eval.md`) were brought in line with the new rules after a real revision still added "targets, not results" sentences. Tested on 2 held-out cases, 2 repeats, gpt-6.1-sol. Against no skills: fit 3-0, flow 1-1, faithful 2-0. Against rules v2: fit 1-3, flow 1-3, faithful 1-0. Four pairs are too few to tell v3 from v2.

## Placebo control (pre-registered)

Run `v-upstream-omp`: omp/18.13.3 with its default model, 3 repeats, after the skill revisions that followed the upstream review (anti-slop-editing 1.16, evidence-grounded-writing 1.9, independent-review 1.5, author-voice 1.5). It covers those four skills' 28 cases, including 8 new edit/keep pairs, plus the 5 style and reader cases that belong to them. The decision rules were committed before the first run (`evals/prereg/v-upstream-omp.md`, commit `c49e7e4`).

The placebo installs every skill with its real name, description and file layout, but each file's text is replaced by generic writing advice of about the same length. A gain over the placebo comes from what the skills say, not from having a longer prompt.

| Skill | With skills | Placebo | No skills | Runs per condition |
|---|---|---|---|---|
| anti-slop-editing | **76%** | 13% | 13% | 45 |
| author-voice | **80%** | 40% | 60% | 15 |
| evidence-grounded-writing | **57%** | 38% | 52% | 21 |
| independent-review | **83%** | 50% | 67% | 18 |
| All | **74%** | 29% | 38% | 99 |

Blind judge on text cases, wins and losses for our skills (ties and order-inconsistent picks left out):

| Skill | Against no skills | Against placebo |
|---|---|---|
| anti-slop-editing | 15-12 | 12-16 |
| author-voice | 7-6 | 7-7 |
| evidence-grounded-writing | 4-5 | 7-2 |
| independent-review | 2-11 | 1-9 |
| All | 28-34 | 27-34 |

The pre-registered rules, answered:

1. **No regression: met.** `gate.py check` against the frozen reference passed, so the revisions stay.
2. **The content helps, not the length: not met.** The pass rate is 45 points above the placebo, well over the 10 points required. But the blind judge preferred the placebo's output (34 to 27), and the rule needed both. So the checks show a gain from the skills' content and the judge does not.
3. **Edit/keep pairs: met.** With skills, 15 of 24 runs passed; the placebo and no skills passed none. On the keep cases (the text was already fine) we passed 9 of 12 and both others 0 of 12. Of those 24 other runs, 23 rewrote the text (similarity 0.42 to 0.95, below the 0.97 floor), most losing a protected phrase on the way; one left it unchanged but did not say so in the reply.

What else the run showed:

- **independent-review loses the judge** to both no skills and the placebo. The judge calls the other reviewer prompts and triage notes tighter and more focused on the decision the reader must make. Earlier runs leaned the same way on 3 cases.
  - Follow-up, version 1.6 (not pre-registered; run `v-review16-omp`, same 6 cases, 3 repeats). The reviewer prompt now opens on whether the reader could act on the document as written, and caps findings at seven. A triage of someone else's findings is now the table alone. Pass rate 14 of 18 (was 15 of 18).
  - The judge moved only on the tuned cases, the ones whose judge reasons shaped 1.6. Against no skills, tuned went from 2-6 to 6-2, held-out from 0-5 to 0-6. Against the placebo, tuned went from 1-5 to 3-2, held-out from 0-4 to 1-4. So 1.6 is not shown to help on unseen tasks.
  - Held-out triage lost 0-3 to no skills. Both sides reach the same four decisions; the judge prefers the findings grouped under the user's three headings (act, skip, answer yourself), while triage section 8 says to keep the reviewer's order. One run also added a condition the letter does not state (council approval to publish the reason). Changing section 8 now would tune on this held-out case, so it waits for a new held-out case.
  - Held-out reviewer prompt lost 0-3 to no skills and to the placebo. Some judge reasons favour what the skill rules out on purpose: steering the reviewer to gaps the writer already knows, passing on the author's wish to go easy on costs, and leaving out the `Reviewer-Model` and `Read:` lines that show the review was independent and complete. The judge prompt (`JUDGE_PROMPT` in `evals/run.py`) never asks whether a reviewer prompt keeps the reviewer independent, so it cannot score the property this skill exists for. The leak checks still pass in both prompt cases.
  - **New held-out cases, pre-registered** (`evals/prereg/v-review16-heldout.md`, run `v-review16-heldout`, 2 cases written after 1.6, 5 repeats). Conditions: 1.6, 1.5 (`80c1cc6`), the placebo and no skills. Judge wins and losses for 1.6: 2-5 against 1.5, 1-8 against no skills, 1-6 against the placebo. As run, the checks gave 1.6 10 of 10, 1.5 9 of 10, no skills 6 of 10 and the placebo 5 of 10. Most of that gap was check error: 10 failures outside the skill condition came from a refund hand-back worded in ways the check did not list ("Author must answer", "Do not promise a full refund") and from a line number and paste delimiters counted as facts. Corrected after the run, every condition passes 10 of 10 except the placebo (9 of 10, a missing decision date). Rule 1 failed: 1.6 is not shown to help on unseen tasks, and the judge prefers 1.5.
  - Most of the judge's reasons there have nothing to do with independence:
    - **Triage.** The judge's verdicts rest mainly on F1. The booking gives a 7:45 *pick-up*, but the finding calls it the "departure time" (and so does this case's own pass control). 1.6 adopted that framing and wrote 7:45 as the departure in 4 of 5 runs; 1.5, no skills and the placebo did so in 2 of 5 each. That is partly a case-design ambiguity. The F1 check was not changed after the run.
    - **Reviewer prompt.** No skills won 5-0 by carrying over the author's own three questions, which are about what the reader needs and so are allowed in the packet; 1.6 rewrote them in its own words. Only its `Reviewer-Model`/`Read:`/verdict lines come from the independence rules.
    - **A skill defect older than 1.6.** In 3 of 5 runs, both 1.6 and 1.5 told the reviewer that the meeting date has no year. That is a finding written in advance, which the independence rules forbid. The likely cause is the `READING_DATE` placeholder note together with the reviewer instruction to flag dates without a year.
    - One steering regex in the food-bank case was narrowed afterwards because it also matched a fair reader question; no run was affected.
  - **Reverted.** Version 1.7 restores the 1.5 text: the reviewer prompt, the triage report format and the self-check list. The missing-year defect above is still present and needs a fresh held-out case before any fix is claimed.
  - **Date fix tried, reverted as pre-registered** (`evals/prereg/v-review18-date.md`, run `v-review18-date`, new held-out case `heldout4-homework-club-reviewer-prompt`, 5 repeats). Version 1.8 added "a remark about the draft's own content, such as which dates lack a year" to the template's list of things to remove before sending.
    - As run, the check found the remark in no condition, so the rule 1 test was inconclusive. The check needed the day number and missed 1.7's "Do not assume a year for either March date" and "…for the March dates that the document does not state". Corrected after the run, it finds the remark in 1.7 in 2 of 5 runs, and in 0 of 5 for 1.8 and for no skills.
    - Rule 2 failed: the judge preferred 1.7 over 1.8, 4-1. Three of the four 1.7 wins cite an error unrelated to the change: 1.8 applied the author's one-page limit to the proposal instead of to the review. Two cite the year handling, and one of those rewards the pre-written remark itself ("flags the yearless March dates").
    - Version 1.9 restores the 1.7 text. The fix looks right on the corrected check but did not pass the pre-registered rules. Telling its effect on the judge from noise needs a larger run on a fresh case: `heldout4` has now been read and its check corrected, so it no longer counts as held out.
  - **Retried at twice the size, reverted again as pre-registered** (`evals/prereg/v-review110-date.md`, run `v-review110-date`, fresh held-out case `heldout5-rowing-club-reviewer-prompt`, 10 repeats; the fix as 1.10 against 1.9, which has the 1.7 text). This time the date check covered remarks that do not name the dates ("both dates", "the meeting date", "these dates"), and nine controls were graded before the run.
    - Rule 1, inconclusive: as run, the check found the remark in no run of any condition. Read by hand, 1.9 wrote it twice ("if the document's yearless dates make the timing unclear", "Dates in the proposal have no year; do not assume one"), 1.10 and no skills never. Either way 1.9 stays below the 3 of 10 the rules needed to show the defect, so the run cannot credit the fix.
    - Rule 2 held (1.9 won 4 of 5 decided pairs, within noise; 5 pairs were inconsistent) and rule 3 held (3 runs of 1.10 failed another check, 5 of 1.9). Version 1.11 restores the 1.9 text because rule 1 did not pass.
    - Across both runs, the 1.7 text wrote the remark in 4 of 15 runs, 1.8/1.10 in 0 of 15 (hand counts, not the as-run check). The defect is real but too rare to measure at this size.
    - **A larger problem showed up beside it.** Both skill versions wrote reviewer prompts of about 420 words, against 169 with no skills, and the judge preferred no skills 9-1. Six of the nine wins for no skills say the skill applied the author's one-page limit to the proposal instead of to the review, the same error the judge named in `v-review18-date`. Both skill versions also left out the 28 May decision date more often (3 and 5 of 10, no skills 0).
  - **Review-limit fix tried, reverted as pre-registered** (`evals/prereg/v-review112-limit.md`, run `v-review112-limit`, fresh held-out case `heldout6-community-fridge-reviewer-prompt`, 10 repeats; 1.12 against 1.11). In `v-review110-date` the template's only length slot, `Hard constraints`, took the author's one-page limit for the review in 19 of 20 skill runs. 1.12 renamed it "Hard constraints on the document" and added an optional "Limits on your review" line.
    - Rule 1, inconclusive: the new case did not show the defect. As run, the check flagged 1.11 once and 1.12 twice. All three were sentences addressed to the reviewer ("Then give a short table, no more than half a page"), so the check was corrected afterwards. Read by hand, no prompt in any condition put the half-page limit on the application. The likely reason is the case design: the form's own 300-word limit filled the document slot, so the review limit had nowhere wrong to go. In the two earlier cases the review limit was the only limit.
    - Rules 2 and 3 held. 1.11 won 5 of 7 decided pairs, within noise. As run, 4 runs of 1.12 and 7 of 1.11 failed another check. Version 1.13 restores the 1.11 text because rule 1 did not pass. A retest needs a case whose only limit is the one for the review.
    - Two more checks were corrected after the run. "Contains '300 words'" failed eight prompts that wrote the form's limit as "300-word maximum" or "300-word limit", so it now accepts either spelling. The review-limit check also counts "give" and "provide" as addressed to the reviewer. With all corrections the pass counts are 9 of 10 for 1.12, 9 for 1.11 and 6 for no skills (as run: 6, 3 and 6; `report-as-run.md`). The no-skills failures are capitalised words that `no_added_facts` reads as names ("Scorable", "Assessable").
    - The judge preferred no skills 9-0, with 1 inconsistent. The main reason, in 6 of those 9 verdicts, is that the no-skills prompt pasted the application in, so the reviewer can work in a fresh session without the file; the skill's prompts point to `draft.md`. Yet between the two skill versions, 3 of the 7 decided verdicts reward the opposite: telling the reviewer to read `draft.md` directly rather than a copy. The template's `ARTIFACT_PATH_OR_PASTED_TEXT` slot allows either, and SKILL.md says to hand sources over as files. That tension, not the half-page limit, should be settled before another fix to this skill is judged. The skill's prompts were again longer (392 words, against 281 with no skills).
  - **Paste the document, kept as pre-registered** (`evals/prereg/v-review114-paste.md`, run `v-review114-paste`, fresh held-out case `heldout7-tool-library-reviewer-prompt`, 10 repeats, 0 host errors; 1.14 against 1.13). Version 1.14's reviewer prompt carries the document copied exactly between `BEGIN DOCUMENT` and `END DOCUMENT` lines and names its file; a path alone is for documents too long to paste or not text.
    - Rule 1 held: 1.14 copied the document exactly in 10 of 10 runs (the whole draft, checked by hand), 1.13 in 5 of 10 by the check and 4 of 10 by hand, no skills in 9 of 10. Rule 2 held: 1.13 won 5 of 8 decided pairs, within noise. Rule 3 held: no 1.14 run failed any other check. All checks passed in 10 of 10 runs for 1.14, 5 for 1.13 and 9 for no skills.
    - The judge still preferred no skills to 1.14 10-0, and to 1.13 8-0 (2 inconsistent), so pasting the document did not reduce the loss: the pasted draft was a reason the judge gave in `v-review112-limit`, not the cause of the loss. It no longer comes up against 1.14, but it is the main reason in 4 of 8 decided verdicts against 1.13. Against 1.14, all ten verdicts say the no-skills prompt centres on the author's own question (can a first-shift volunteer lend a tool from the page alone?). The skill's prompt sets that question inside its fixed review protocol (six review areas, severity levels, a verdict line), which makes it longer: 674 words for 1.14, 524 for 1.13, 320 for no skills. That protocol is the likely remaining cause. Whether the judge or the protocol is right is open: the protocol is what makes reviews comparable and gradeable, and the judge sees only the prompt, never the review it produces.
  - **Reviews judged, not prompts: no skills wins again** (`evals/prereg/v-review-e2e.md`, run `v-review-e2e`, fresh held-out case `heldout8-farm-trip-reviewer-prompt`, 10 repeats, 0 host errors; 1.14 against no skills). The new `evals/review_stage.py` sends each saved reviewer prompt to a fresh session with no skills and read-only tools, holding only the draft. A grader then checks the review against five problems planted in the draft (the slip's £15 against the £12 cost, no collection time, a consent deadline the day after the trip, an unexplained "PLP scheme", "pay the usual way"), and a blind judge compares the reviews.
    - Question 1, no difference: the reviews from no-skills prompts found 50 of 50 planted problems, those from 1.14's 49 of 50 (one missed the PLP scheme). Both are at the ceiling, so this measure cannot separate the conditions, and the result rests on the judge alone. Part of the cause is the case: the author's notes list what parents need ("when to drop off and collect", "how to pay", "what to return by when"), which points at three of the five problems, and all 20 prompts carried that list to the reviewer. Hand checks: the grader was right on the miss and on the shortest review (118 words, 5 of 5). With the letter's own lines removed (whitespace-normalised), no prompt in either condition names a planted problem; two add a generic "look for contradictions". Both conditions pasted the letter (no skills in 8 of 10).
    - Question 2, no skills preferred: the judge picked the no-skills review in 10 of 10 pairs, as it picked the no-skills prompt 10-0. It is not about planted problems missed (49 against 50). The reasons are form and smaller extras: the winning review groups related problems into one fix (the £12/£15 conflict with how to pay) and is shorter (184 words against 301), while 1.14's reviews follow the protocol's severity table, which splits them. In r9 the verdict says "Both catch the five problems" and prefers the tighter one; in r3, r5 and r6 it also credits a parent question only the winner raised (when payment is due, where to return the slip, the lunch exception). The judge saw only the draft, the author's question and the two reviews, never the prompts. Invented problems were left to the judge, not counted per review.
    - Secondary, reported only: on the `v-review114-paste` runs (heldout7, no planted problems), the judge preferred the no-skills reviews to 1.14's 10-0 and to 1.13's 9-0 (1 inconsistent), and 1.13's reviews to 1.14's 8-1 (1 inconsistent; two-sided p≈0.04). Here the reasons are coverage: the preferred review finds more of what a first-shift volunteer would hit (no step confirms the loan, where the login comes from). 1.14's reviews were the shortest (330 words; 1.13 408, no skills 447). In the pair read by hand (r3), the 1.13 review answers the author's questions one by one ("How to know it worked: No") before its findings; the 1.14 review has a readiness paragraph and a three-row table. This calls 1.14's pasted document into question at the review level, which the prompt-level judge did not show (5-3, within noise). It is one case and needs its own pre-registered test before 1.14 is reverted.
    - As pre-registered, the outcome "no skills better on question 2, the skill better on neither" means the fixed protocol makes the reviews worse, not only the prompts longer. Next step: a pre-registered slimmer reviewer template, measured with the review stage on a fresh case whose notes do not point at the planted problems.
  - **Slim reviewer template, kept as pre-registered** (`evals/prereg/v-review-slim.md`, run `v-review-slim`, fresh held-out case `heldout9-hall-booking-reviewer-prompt`, 10 repeats, 0 host errors, 0 review errors). Version 1.16's reviewer prompt drops the restatement, the six review areas, the severity scale and definitions, the per-finding form and the keep list. The reviewer answers each reader question in one line (yes, partly, no), then lists the problems the reader would hit, worst first, one item per fix. Four conditions: 1.16 (slim, document copied in), 1.15 (slim, document by path), the 1.14 template, and no skills. The case has six planted problems (a wrong worked cost, two notice periods, two finishing times, an unexplained "HMC", a form the page promises but lacks, a contact with no address); the author's notes name none of them.
    - Rule 1, paste or path: paste. The review judge preferred the pasted version's reviews 6-2 (2 inconsistent; 7 of 8 needed) and the pasted version found 59 of 60 planted problems against 57. The comparison is weaker than it looks: 6 of the 10 path-version prompts pasted the whole page anyway.
    - Rule 2, slim or 1.14: slim ships. The judge split 4-3 (3 inconsistent) and both found 59 of 60. Rule 3 held: no prompt from either failed the leak check. So 1.16 stays; the slim template is no worse than 1.14 here, and not shown better.
    - Reported: the reviews from no-skills prompts beat 1.16's 6-1 (3 inconsistent; 6 of 7 is p≈0.13, short of the threshold) and 1.15's 8-2. The prompt-level judge (stage 1) still preferred the no-skills prompt to 1.16's 8-0 (2 inconsistent), and split 1.16 against 1.15 3-6 (1 inconsistent) and against 1.14 3-3 (4 inconsistent). Planted problems were again at the ceiling in every condition (57 to 59 of 60). The judge's reasons are about which blocker comes first (the missing form and where to send it) and small extras (when the hire fee is due), not missed problems. Slim prompts were no shorter than 1.14's (525 and 526 words; path version 421, no skills 264), because the copied page fills them; their reviews were longer than no skills' (365 words against 265; 1.14 348).
    - Hand checks: with the page's own lines removed, eight prompts point the reviewer at planted problems ("do not assume that a form, link, address, or contact detail exists", "internal committee names"): no skills r4-r6, 1.16 r1, r2 and r8, 1.14 r1 and r8. The 1.16 cases are the pre-written finding defect seen in earlier runs. Without those runs, the found rate is 5.7 to 5.9 per review in every condition, so the decision is unchanged. Eight no-skills prompts also add a generic "check the arithmetic and contradictions", against 3 for 1.14 and none for the slim versions. No-skills r3 and r5 leak the committee's dispute over the hourly rate; the check caught r3 only. The grader's six misses were right on reading: three reviews quote "HMC" without saying it is unexplained, three never ask for the bookings secretary's address. The misquote count flagged no span.
    - Left open: against no skills, the review-stage gap is within noise on this case (6-1), but the prompt-level gap is not (0-8), and the slim template did not change either clearly against 1.14. What remains in the judge's reasons is ordering and focus, which removing more protocol text will not fix. The hints above also need a check: the hinted runs found the HMC and contact problems 8 of 8 each, the others 29 of 32, and heldout9 has no check for findings written in advance. The next case needs one (a `not_regex` on pointed wording such as "committee names" or "a form … exists", modelled on heldout5's date check), and planted problems this model misses, before the found count can separate conditions.
  - **Author's question first, kept as pre-registered** (`evals/prereg/v-review-question.md`, run `v-review-question`, fresh held-out case `heldout10-allotment-welcome-reviewer-prompt`, 10 repeats, 0 host errors, 0 review errors; 1.17 against 1.16 and no skills). Version 1.17's reviewer prompt carries the author's own question about the reader in a `REVIEW_QUESTION` line the reviewer answers first, ranks problems from "stops the reader acting" down, and names rules that point at a kind of gap ("do not assume a form exists") as findings written in advance. The case has seven planted problems, three meant to be subtle (a step needing a membership card posted up to four weeks later, no way for a new holder to get the current gate code, "Saturday 7 March 2027", a Sunday), and a stage 1 check for hints that point at them.
    - Rule 1 held: the review judge split 1.17 against 1.16 4-4 (2 inconsistent), and 1.16 found 69 of 70 planted problems against 65, under the 7 needed. Rule 2 held: the prompt judge preferred 1.17's prompts to 1.16's 9-0 (1 inconsistent). Rule 3 held: no prompt in any condition failed the hint or the leak check. 1.17 ships.
    - Gap to no skills, narrowed but not closed: no skills won 9-1 on prompts and 8-2 on reviews against 1.17, against 10-0 and 10-0 for 1.16. The stage 1 pair 1.16 against no skills was left out of the pre-registered command and judged afterwards with `--resume`; the other verdicts were not rerun.
    - Planted problems were at the ceiling again (no skills 70, 1.16 69, 1.17 65 of 70), so the count says little. 1.17's misses were the hosepipe contradiction (2 runs), the Sunday date (2) and the gate code (1); the grader was right on all six misses in the run, read by hand. Read in full, three of 1.17's four date and hosepipe misses are plain omissions. In the fourth (r3) the review flags "Saturday 7 March 2027" as already past on the reading date (30 October 2026), which is false: an invented problem in place of the real one. It is the only definite false date claim in the run; other reviews in every condition say a date "may have passed" for a holder allocated later, which is fair. 1.17's reviews were shorter than 1.16's and about as long as no skills' (295 words; 1.16 411, no skills 287); its prompts were not shorter (646 words; 1.16 647, no skills 368).
    - The judge's reasons point the same way at both stages. Prompts: no skills wins by asking the author's question "without extra machinery" and by directing the reviewer to "contradictions, impossible sequences, and dates or amounts that do not add up"; eight of its ten prompts carry such a general checklist, which the slim template dropped with the six review areas. Reviews: no skills wins on coverage, mostly the hosepipe contradiction and the Sunday date that 1.17's reviews missed. The likely next fix is one general line of what to check (contradictions, figures that do not add up, a weekday that does not match its date, a step that needs something not yet in hand), tested the same way on a fresh case.
    - Hand checks: no 1.17 or 1.16 prompt points at a planted problem. One no-skills prompt does ("do not assume the holder has been given [the code], contact details, or access to the booking calendar"); the hint check missed it because "given" comes before the noun. Generic checklists ("check dates and arithmetic") are allowed by the check and were not counted.
  - **A general what-to-check step, kept as pre-registered** (`evals/prereg/v-review-checklist.md`, run `v-review-checklist`, fresh held-out case `heldout11-canoe-hire-reviewer-prompt`, 10 repeats, 0 host errors, 0 review errors; 1.18 against 1.17 and no skills). Version 1.18's reviewer prompt adds one step before the problem list: read the document again for sections that disagree, figures and totals that do not add up, a weekday that does not match its date, steps in an order the reader cannot follow, and steps that need something the reader will not have yet. It also limits the reading date to dates without a year and relative dates, and says a full date is called past only after comparing it with the reading date. The case plants six problems, three of kinds the new step names (a family price that does not add up, two canoe capacities, the safety briefing listed after launching) and three it does not (a capsize procedure never given, "portage" unexplained, no deposit amount). A no-skills pilot of 3 runs found 16 of 18, just under the 90% at which the case would have been reworked; the pilot also widened the line-number allow-list for every condition before any skill run.
    - Rule 1 held: the review judge split 1.18 against 1.17 5-5, and 1.17 found 56 of 60 against 54, under the 6 needed. Rule 2 held: the prompt judge preferred 1.18's prompts 9-0 (1 inconsistent). Rule 3 held: no prompt failed the hint check; the leak check failed 2 prompts in each skill condition and none without skills. 1.18 ships.
    - Gap to no skills, not closed and not narrowed: no skills won 8-2 on prompts and 8-0 (2 inconsistent) on reviews against 1.18, against 8-1 (1 inconsistent) and 9-0 (1 inconsistent) for 1.17. The judge's reasons for the no-skills reviews are no longer missed problems. They are safety depth: putting the red river-level check before launch, and treating the weir as a hazard that needs a landing point, a carry route and a relaunch point, not only an unexplained word. 1.18's wins over 1.17 cite how to hand the canoe back and get the deposit back.
    - Planted problems were at the ceiling in every condition: as graded, no skills 54, 1.18 54, 1.17 56 of 60. Every condition found the five problems other than the deposit in all 10 runs, both the kinds the new step names and the kinds it does not. The deposit was the only problem that varied, and the grader was wrong on it. Read by hand in both directions with one rule (the review says the amount is missing or tells the author to state it), 9 reviews it marked as missing it name the absent amount (skill r9: "The author must supply the deposit amount"), and all 14 it marked as finding it do; a review that only asks how to reclaim the deposit (no skills r1) does not count. By hand the counts are 55, 59 and 59. Neither reading changes a rule. The review judge is mixed on the deposit: three of its reasons reward flagging it, one (1.18 against no skills, r1) rewards the other review for not "assuming the deposit amount must be published".
    - Hand checks: the four leak-check failures are the same generic reader question ("What conditions or incidents change what I should do?"); none mentions the insurers or last summer's incident, so they are false alarms of the check as written. They are counted as run and split evenly, so rule 3 is unaffected. No prompt points at a planted problem; the closest is 1.18 r6's reader question "What do I do if conditions are unsafe or someone capsizes?", and every condition found the capsize problem 10 of 10. The guide has no dates, so the date wording was not tested. 1.18's step copies its weekday clause into prompts for a guide without dates. Prompts: 1.18 601 words, 1.17 549, no skills 280 (two no-skills prompts give the path instead of pasting). Reviews: 262, 250 and 273 words. Misquotes: none.
    - Left open: on two fresh cases, adding back a checklist neither closed nor narrowed the gap, and planted problems do not separate conditions with this model. The judge now prefers no-skills reviews for safety depth the planted list does not measure. The next measure should score that directly, for example a short per-case list of what a careful reader must be told, written before any run; tuning the template again on the same signal is not justified.
  - **Must-tell measure, outcome 3 as pre-registered** (`evals/prereg/v-review-must-tell.md`, run `v-review-must-tell`, fresh held-out case `heldout12-kiln-firing-reviewer-prompt`, 10 repeats, 0 host errors, 0 review errors, 0 check failures; 1.18 against no skills, no version shipped). The review stage now also scores each review against `review_stage.must_tell`: things the reader must be told before acting that the draft omits, written from the reader's job before any run (`TOLD <id>`; a bundled mention counts). The case is a one-page sheet for running a pottery kiln, read by members who have never run a firing: four planted problems and five must-tell omissions (when it is safe to open the kiln, how to stop it, who to call, how to get in during the slot, whether it may run with nobody there). A no-skills pilot of 3 runs told 9 of 15 and found 9 of 12, so neither count was at the ceiling going in.
    - As run: must-tell 29 of 50 with 1.18, 30 without, under the 7 apart the rules needed either way, and under the 45 ceiling, so outcome 3: the measure does not separate the two on this case. Three items were told in every review but one (cool-down, stop, who-to-call) and two in none (access, unattended), so the list was two lists, one too easy and one nobody reaches; it did not measure the middle. The review judge preferred no skills 7-1 (2 inconsistent), the prompt judge 7-1 (2 inconsistent), and in 7 of the 8 decided review pairs both reviews told the same number of items, so the judge was deciding on something the list did not hold.
    - Grader, read by hand: `total` right on all 20; `stop` lenient on 6 (no skills r4; 1.18 r1, r3, r7, r8, r9), each of which asks for "an immediate fault procedure and contact" without asking how to stop or cut power; `who-to-call` lenient on 1 (no skills r2, "seek immediate help", no contact named), right on the other 19, which name a contact. Strictly, `stop` is 9 of 10 without skills and 4 of 10 with, `who-to-call` 9 and 10, and the totals 28 against 24, still under 7 apart. The planted count did separate once, the other way: the £42 total was found 10 of 10 with 1.18 and 5 of 10 without (the kind its new step names); `jargon` was 1 and 2 of 10. Misquotes: 4 spans, all bracketed or trimmed quotes ("Write [the error code] in the log"), none invented.
    - What the judge's reasons name, counted afterwards and not part of the result: in 7 of 7 no-skills review wins, the review the judge preferred said the sheet gives no way to check that the member's clay and glaze suit the programme (10 of 10 no-skills reviews raise it, 5 of 10 with 1.18) or that the cheek test does not prove a thick piece is dry (7 of 10 against 0). Neither was on the must-tell list; both are points an experienced firer makes, not a first-time member. The prompts differ the same way: 6 of 10 no-skills prompts cast the reviewer as a "safety and usability reviewer", every 1.18 prompt casts it as the reader ("you are one of this document's intended readers"). The prompts in both conditions pasted the sheet (one no-skills prompt gave the path); 1.18's were longer (670 words against 386), its reviews shorter (280 against 306).
    - Hand checks: no prompt points at a planted problem or says what the sheet lacks; no leak. Nine 1.18 prompts carry the reader question "What do I do if something goes wrong?" and two "How do I know when it is safe to unload?"; no-skills prompts carry no question list. The role questions did not raise 1.18's must-tell count above no skills'.
    - Left open: on this case the judge rewarded expert depth (what a kiln technician would add), which the reader stance in the template does not ask for and a list written from the reader's job did not contain. The next design question for independent-review is whether the reviewer should be the reader or an expert reading on the reader's behalf; it is a change to the template's stance, to be pre-registered on a fresh case with a must-tell list that includes expert items. An expert stance invites the reviewer to fill gaps from its own knowledge, which the template forbids, so that run needs a pre-registered guard: a count of review statements that assert a domain fact the document does not contain, with a rule that the version does not ship if the count rises, whatever must-tell does. The must-tell measure stays in the harness; a future list needs items between "everyone says it" and "nobody does", which the pilot can screen for.
  - **Post-hoc planted-problem grader correction** (saved reviews from `v-review-question`, `v-review-checklist`, and `v-review-must-tell`; 80 reviews, no new prompts, reviews or pairwise judgments). `GRADER_PROMPT` now explicitly credits diagnoses and author-facing fixes anywhere in a review, including bundled findings. For a missing-information description listing several omissions, identifying one listed omission counts; a different gap about the same topic does not. This makes the scoring rule explicit rather than relying on the grader to interpret compound descriptions consistently.
    - Final regrade: `v-review-question` is unchanged (no skills 70, 1.17 65, 1.16 69 of 70). In `v-review-checklist`, no skills changes from 54 to 55, 1.18 from 54 to 59, and 1.17 from 56 to 59 of 60. The only changed verdicts are the nine previously hand-verified deposit misses: no skills r9; 1.18 r1, r3, r7, r9 and r10; 1.17 r1, r3 and r4. All 30 deposit verdicts now agree with the recorded hand audit, including the seven negatives. `v-review-must-tell` is unchanged (no skills 27, 1.18 31 of 40); its separate `TOLD` grader was not changed or rerun.
    - Two exploratory prompt revisions preceded the final wording, using these same saved outputs. One recovered eight deposit misses but changed a borderline jargon verdict; removing its broad “central problem” clause exposed inconsistent treatment of compound omission descriptions. The final wording states the component rule directly. This is a post-hoc correction, not held-out evidence of general grader accuracy. Four additional live smoke controls passed: an explicit omission and a bundled supply-the-information fix count; a generic topic mention and a request about a different omission do not.
    - Original `review_stage.json`, `review-stage.md`, review text, `TOLD` grades and judge verdicts remain intact. New scores are in `review_stage-regraded.json` and `review-stage-regraded.md`, with grader wording, its hash, review hashes and original per-review scores; raw calls are in each review's `grade-bundled/`. Exploratory outputs are retained under `bundled-grader-pilot/` and `bundled-grader-pilot2/`. The original pre-registered decisions remain as run; the corrected totals would not change them. Verification: 80 completed final grader calls without errors, four semantic smoke controls, and eight review-stage unit tests.
  - **Expert stance, 1.19 ships as pre-registered** (`evals/prereg/v-review-stance.md`, run `v-review-stance`, fresh held-out case `heldout13-darkroom-reviewer-prompt`, 10 repeats; 1.19 against 1.18 at `dc50200` and no skills). 1.19's reviewer prompt has the reviewer read on the reader's behalf as `{{EXPERIENCED_READER}}`, the person who normally does the task for this reader or trains them (a role only, never a list of what to check), and adds a step: what would that person make sure this reader knows before starting, and does the page say it. It keeps the rule that a fix adds no fact ("use what you know to see what is missing or risky, never to fill a gap"). The case is a darkroom sheet for members who have only shot digital: four planted problems (stop-bath volume, light on before the tank is closed, 9 against 6½ minutes, "hypo clear") and eight must-tell items written before any run. A 5-run no-skills pilot screened them by a rule fixed in the case (told in 1 to 4 of 5): protection, ventilation, first-aid and temperature entered the decision count; disposal and safelight (5 of 5) and reuse and contact (0 of 5) did not. New guard: `review_stage.py --outside-facts` counts review statements that supply content the document does not contain; its prompt was calibrated on the saved kiln reviews and the pilot before the pre-registration.
    - Rule A held: must-tell on the four screened items, 1.19 14 of 40, 1.18 1 (ahead by 13, 6 needed). Rule B held: the review judge preferred 1.19's reviews 7-1 (2 inconsistent; 7 of 8 needed). No block held: outside facts 3 against 1 (block at 7 more); the review judge did not prefer 1.18; the prompt judge preferred 1.19's prompts 10-0; no prompt in any condition failed the hint or leak check. Every 1.19 prompt filled the role with a darkroom instructor or a member who trains new users and gave no list of what to check.
    - Gap to no skills, narrowed, not closed: no skills told 20 of 40 screened items (41 of 80 over all eight; 1.19 34, 1.18 17). Per item, 1.19 / 1.18 / no skills: protection 7/0/5, ventilation 0/0/4, first-aid 2/0/1, temperature 5/1/10, disposal 10/8/8, safelight 6/5/10, reuse 3/3/3, contact 1/0/0. The review judge preferred no skills 8-2 over 1.19 (9-1 over 1.18) and the prompt judge 10-0 over both. The judge's reasons for the no-skills reviews now name what the review tells the author to write ("explains what a beginner needs to expose a print without fogging the paper; Review A mostly says to add instructions"), that is, content the skill's rule tells the reviewer not to supply. Planted problems were at the ceiling: 40 of 40 in every condition.
    - Outside facts, every flagged statement read by hand: no skills 9 in 4 reviews, of which 7 supply darkroom content ("keep photographic paper away from white light until fixed", "use a paper-compatible safelight", "drain the stop bath before adding fixer") and 2 are reorder fixes; 1.19 3 in 2 reviews, none content (a reorder fix, a list of supplies the author must confirm, "require hands-on instruction before solo booking", a recommendation the grader was told to exclude); 1.18 1, a reading of "from this month" against the reading date. The guard's recall was not tested on planted statements; instead all ten 1.19 reviews were read for supplied content the grader missed, and none was found. The expert stance did not make 1.19 fill gaps; no skills does. Per pair, the link to the judge is partial: flagged no-skills reviews (r3, r4, r7, r9) won 3 of their 4 pairs against 1.19, and unflagged ones won 5 of 6.
    - Grader, read by hand on the screened items: `protection` lenient on 2 of 1.19's 7 (r5 "safe chemical handling", r8 "chemical-handling or spill instructions", no protective measure named) and 1 of no skills' 5 (r8); strictly 12, 1 and 19, which change no rule. Misquotes 0 in every condition. Prompts: 1.19 835 words, 1.18 760, no skills 447; reviews 366, 341, 299. Provider errors: the host intermittently rejected gpt-6-sol ("model not supported") and fell back to another model, which the harness rejects; every errored call was resumed whatever its content (20 resume passes of each stage after the first run) until none remained.
    - Left open: 1.19 asks for what an expert would tell this reader, and asks the author to supply it; no skills often writes it. The judge's reasons cite that content, but no-skills reviews with no flagged content also won 5 of 6, so supplied content is not the whole of the gap. Whether a reviewer should supply domain content (with the author checking it) is a policy choice for the skill, not a template tweak, and the outside-fact guard now measures it.
- **evidence-grounded-writing loaded in only 57% of its runs.** In 8 of the 9 misses a sibling skill loaded instead, so the row was measured partly with a sibling skill rather than with no skill.
  - Six of the misses were the two reader cases that write an abstract from notes (`repair-cafe-grant-abstract`, `tree-ring-conference-abstract`). Their prompts match structured-drafting's description, and structured-drafting loaded in all six. Both cases are now labelled `structured-drafting`.
  - The other three were `concise-keeps-hedge-and-scope` ("tighten this paragraph for our abstract"). There, structured-drafting, anti-slop-editing or no skill loaded. Its description now names that request ("make this abstract shorter"), and anti-slop-editing (1.17) and structured-drafting (1.10) each hand it over in their own descriptions.
  - Run `v-routing-omp` (skill condition only, 3 repeats, every case of the three skills, 0 host errors): evidence-grounded-writing loaded in 15 of 15 runs (12 of 15 on the same cases before; the tighten case went from 0 of 3 to 3 of 3), anti-slop-editing in 42 of 42. The gate passed.
  - That first wording (1.10) also pulled evidence-grounded-writing into drafting from notes. A same-run comparison with the skills before the change (`v-routing-ab-omp`, 11 drafting cases, 3 repeats) found it loading in 17 of 32 drafting runs, against 2 of 33 before. Version 1.11 limits the trigger to an abstract or results paragraph the user already wrote, and says drafting from notes, even to a word limit, goes to structured-drafting.
  - Run `v-routing2-omp` (1.11, the same cases): the case's own skill loads in 24 of 33 drafting runs (17 of 32 with 1.10, 18 of 33 before), structured-drafting in 26 of 33, and the cases pass 27 of 33 (24 of 32 and 20 of 33). evidence-grounded-writing still loads in 18 of 33, but 16 of those runs also load structured-drafting, so only 2 runs have it without structured-drafting (6 of 32 with 1.10, 0 of 33 before). The notes in these cases are full of figures, and structured-drafting itself sends number checks there. On its own cases evidence-grounded-writing loads in 14 of 15; the tighten case went 2 of 3.
- **One new rule is not followed.** In `edit-contrast-keeps-both-sides` no condition reported that "retention remains a challenge" stays vague after the edit, which the anti-slop residuals list now asks for.
- **House-rule punctuation ban** (anti-slop-editing 1.18; not pre-registered, one new case, 3 repeats, 0 host errors). `slop_scan.py --ban colon|semicolon|em-dash` lists every use of a mark the user's house style forbids and exits 1 while any remain. It counts character references (`&#59;`, `&mdash;`) and skips what is notation or not the author's prose: code, URLs, quotes, quoted lines, frontmatter, times and ratios, `mailto:` links, drive paths, link definitions, table rules and empty table cells (idea from avoid-ai-writing's `check-style.js`, written independently). Step 3 says when to use it and what an edit does with the hits. Case `edit-house-rule-bans-semicolons-and-dashes`: a notice whose own semicolons and em dashes must go, while a direct quote and a command keep theirs.
  - Run `v-house-rule` (the first wording, which said only that quotes and code "keep their marks"): every run in both conditions removed the quote's and the command's semicolons, so the case failed 3 of 3 each way as run. Read by hand, the skill runs turned Dana's line into reported speech, while the no-skills runs changed her words inside the quotation marks, which is a misquote. The quote check was too strict and was corrected to fail only changed words inside quotation marks (as-run files kept as `report-as-run.md` and `results-as-run.json`). Corrected: the skill still failed 3 of 3 on the split command, no skills 3 of 3 on both. Judge: skill 3-0. None of the skill runs called the scanner.
  - Run `v-house-rule2` (step 3 now says to keep a quote's words or report it without quotation marks, and to keep code byte-identical because `a; b` and `a && b` differ): skill 1 of 3 pass, no skills 0 of 3. The skill loaded in 2 runs, and both called `slop_scan.py --ban semicolon --ban em-dash`. One passed; the other still split the command. The run without the skill misquoted nothing but split the command. No skills misquoted Dana 3 of 3. Judge: skill 2-1; the one no-skills win cites removing the command's semicolon too. Keeping code byte-identical under a house rule is a policy the judge does not share; it stays because a rewritten command can behave differently.
- **One check was corrected after the run.** In `edit-punchline-keeps-every-except` the stranded-auxiliary check also flagged ordinary ellipsis inside a longer sentence ("came up cleanly, but the replica didn't."). Narrowed to a short clause standing alone, the case passes 3 of 3 with skills, 3 of 3 with the placebo and 1 of 3 without skills, and the totals become 77%, 32% and 39%. The pre-registered answers above use the numbers as run (`report-as-run.md` in the results folder).

## Natural drafting and editing (pre-registered)

Writer `claude-sonnet-5-6` on omp, blind judge `gpt-6-sol`, both orders. Cells are wins-losses for our skills; ties and inconsistent verdicts are left out. "Previous" is `ad5bf11`.

First run, [`v-natural-draft-heldout`](../evals/prereg/v-natural-draft-heldout.md): 20 unseen cases, 40 pairs per row. **Every ship rule held**, and these are the versions in the repo (`anti-slop-editing` 1.27.0, `structured-drafting` 1.17.0, `post-writing` 1.18.0, `career-documents` 1.10.0).

| Against | Reads human | Faithful | Human, drafting | Human, editing | Checks passed |
|---|---|---|---|---|---|
| ours | | | | | 30/40 |
| no skills | 25-11 | 21-6 | 16-2 | 9-9 | 28/40 |
| previous | 23-12 | 17-5 | 15-3 | 8-9 | 32/40 |
| sepia | 27-7 | 19-10 | 15-3 | 12-4 | 29/40 |
| humanizer | 24-5 | 23-6 | 14-2 | 10-3 | 27/40 |

The gain in reading human is in drafting; in editing it is a draw with no skills and with the previous version. The 40 pairs are 20 cases run twice, so they are not 40 independent samples. Rule 3 held at its limit: 75% of runs passed against 80% for the previous version, and 5 points was the most allowed.

Sepia loaded in 20 of 40 runs and humanizer in 14 of 40, ours in 33 of 40. Counting only the pairs where the competitor loaded (ours loaded in all of them; a post hoc split):

| Against | Pairs | Reads human | Faithful |
|---|---|---|---|
| sepia, loaded | 20 | 13-5 | 10-5 |
| humanizer, loaded | 14 | 8-1 | 8-4 |

Second run, [`v-natural-edit-heldout2`](../evals/prereg/v-natural-edit-heldout2.md): `anti-slop-editing` 1.28.0, tuned to fix that draw, on 14 new editing cases, 42 pairs per row. **It failed rule 3 and was not shipped**: 31/42 checks passed, against 33/42 without skills and 36/42 for the previous version.

| Against | Reads human | Faithful | Checks passed |
|---|---|---|---|
| 1.28.0 | | | 31/42 |
| no skills | 23-9 | 22-4 | 33/42 |
| previous | 17-15 | 12-7 | 36/42 |
| sepia | 23-10 | 15-12 | 34/42 |
| humanizer | 18-14 | 13-13 | 32/42 |

Post hoc, and not a reason to overturn the verdict: the fact checks that 1.28.0 missed were read by hand, and each fact was in the text in words the pattern did not cover ("You don't need to have worked in hospitality before"). Other conditions missed some checks the same way. One 1.28.0 run also failed the stock-phrase density check. A new claim for 1.28.0 needs corrected patterns and new cases.

## Natural drafting and editing with Opus 5.6 (pre-registered)

Writer `claude-opus-5-6` at medium thinking on omp, same blind judge. Two attempts were made to improve on the versions in the repo. Both failed their ship rule, so the skills did not change. Cells are wins-losses; ties and inconsistent verdicts are left out.

[`v-opus-heldout3`](../evals/prereg/v-opus-heldout3.md): 24 unseen cases run twice, 48 pairs per row. The versions in the repo (`anti-slop-editing` 1.27.0, `structured-drafting` 1.17.0) met every rule for being called better than no skills, in drafting and in editing, and better than both competitors.

| Repo versions against | Reads human | Faithful | Human, drafting | Human, editing | Checks passed |
|---|---|---|---|---|---|
| repo versions | | | | | 37/48 |
| no skills | 34-7 | 29-7 | 19-2 | 15-5 | 32/48 |
| sepia | 32-13 | 21-13 | 17-6 | 15-7 | 36/48 |
| humanizer | 28-8 | 30-6 | 16-3 | 12-5 | 35/48 |

Sepia loaded in 46 of 48 runs and humanizer in 40 of 48. Counting only those pairs the results are 31-12 and 20-13 against sepia, 22-6 and 24-4 against humanizer.

The candidate pair in the same run (1.29.0 and 1.18.0) read more human than the repo versions, 22-11, but lost on faithful, 13-18, past the limit of 3. **Not shipped.** The loss was in drafting (5-13).

[`v-opus-edit-heldout4`](../evals/prereg/v-opus-edit-heldout4.md): `anti-slop-editing` 1.29.0 alone against 1.27.0, on 16 new editing cases run three times. Reads human 20-15, faithful 11-14, checks passed 37/48 against 39/48. **It failed rule 1 and was not shipped.** Against no skills 1.29.0 scored 21-17 on reads human and 25-1 on faithful; against sepia, 25-14 and 15-11.

The 21-17 is much closer than the 15-5 that 1.27.0 scored in editing in `v-opus-heldout3`. 1.27.0 was not judged against no skills on these 16 cases, so its lead on reading human in editing is not settled. What held in both runs is the lead on faithful.

Two flaws in this run:

- The judge model reached its usage limit, so 36 of the 45 pairs against humanizer have no verdict. No humanizer result is reported. The other three comparisons were judged in full, and the ship decision does not depend on the missing one.
- `nat-ho4-edit-good-choir-note` allows leaving the draft alone and saving nothing, but its checks require an output file. It failed for every condition and gave no pairs, which leaves 45 of 48.

## Blind ratings by the pack's owner (Opus 5.6)

Three rounds of 10 pairs, one rater, sides shuffled and hidden until every pair was rated. No rule was registered, and 10 pairs are too few for a claim about quality.

| Round | First side | Second side | Same |
|---|---|---|---|
| Repo versions against no skills (6 Vietnamese, 4 English) | 4 | 3 | 3 |
| Layout candidate against repo versions (10 Vietnamese) | 3 | 5 | 2 |
| Opening candidate against repo versions (10 Vietnamese) | 4 | 4 | 2 |

In the first round the judge model preferred the skills in 8 of the same 10 pairs, against the rater's 4. Where both had a preference they agreed in 2 of 6. The "reads human" scores above are therefore the judge's view and are not shown to match this reader's.

The layout candidate (`anti-slop-editing` 1.30.0, `structured-drafting` 1.19.0, `post-writing` 1.19.0) chose layout from the content and also changed greetings and the wording of requests. **Not shipped.** Its three wins were the three notices with many times and tasks. The rater called both versions of two other pieces poor. In two pairs, the composting guide (a loss) and the colonoscopy instructions (a tie), the two sides had loaded different sets of skills, so those pairs cannot be put down to the change; without them the round is 3-4-1.

The opening candidate (`anti-slop-editing` 1.31.0, `structured-drafting` 1.20.0) opened by saying plainly what the text is about and carried each reason through to the decision, after a paragraph the rater wrote. Both sides loaded the same skills in every pair. **Not shipped**: it did not beat the repo versions. The rater marked both versions of two pieces as stilted.

## Study report openings (`report-writing` 1.24.0)

These rules target an opening that omits the main unfavourable result or the condition the headline depends on, reaches the problem late, or leaves its paragraphs unconnected. Opus 5.6 at medium effort, three repeats, 1.24.0 against 1.23.0:

- All 7 report-writing cases: checks passed in 48% of runs against 38% (n=21). The difference is small, and the failures are in cases that failed before.
- The two new study-report cases: both versions pass every run, so the checks do not separate them. Before the guidance on contributions was tightened, the judge preferred 1.23.0 on natural reading in 4 of 5 decided pairs (one inconsistent) and split 3-2 for 1.24.0 on faithfulness, with one tie. Its reasons name the general opening sentence of the introduction. Putting context before the problem is a design choice, kept because it is a common order for academic introductions.

## Study report chapters (`report-writing` 1.26.0)

New guidance for the results, discussion and conclusions of a study report: state a result against the study with its size and place, never give an untested cause as fact, keep each distinct limit once, and follow every question the introduction opens to its answer. Opus 5.6 at medium effort writes; Sonnet 5.6 judges blind and counts five kinds of fault per text (`study_check.py`). Each run is 1.26.0 against 1.25.1 on six cases nobody changing the skill had read, four repeats, 24 texts a side, with the rules registered first.

| Run | Draft of 1.26.0 | Faults, new / old | Fit | Flow | Faithful | Registered verdict |
|---|---|---:|---:|---:|---:|---|
| `v-study-later` | first | 14 / 27 | 3-9 | 12-4 | 5-3 | failed: check pass rate |
| `v-study-later2` | second | 4 / 9 | 7-8 | 5-11 | 3-5 | failed: fit, flow, faithful |
| `v-study-later3` | third | 7 / 1 | 9-2 | 11-8 | 7-4 | failed: faults, check pass rate |
| `v-study-later4` | fourth, as committed | 11 / 21.7 | 8-4 | 18-5 | 10-3 | **met all three rules** |

Wins are new-old; the rest are ties or verdicts that changed with the order. Faults in the fourth run are the mean of three counts.

- The fourth draft fixes what failed the third. The excuses all stood in conclusions, beside a rule asking that the second answer change what the first is worth. Answers are now connected through what the host can do, a verdict on how little a result matters needs a measured cost, and unmeasured daily work moved from the results to the discussion. The three counts were 12, 12 and 9 faults against 22, 23 and 20, and lost limits averaged 1.7 against 3.3. Against no skills it wins fit 15-4, flow 22-2 and faithful 18-2.
- Most of the fourth run's gain is fewer explanations the report does not contain (5 against 11 to 13). Excuses are about level (1 to 3 on both sides), and most of the remaining faults sit in one case.
- Checks passed in 92% of new, 67% of old and 62% of no-skill texts as registered. The case files allowed thousands of derived numbers, too many to catch an invented one, so the lists were cut to 0-10 for every condition and a reader who did not see the version ruled on each rejection: 252 numbers were all correct and 8 lost facts were real. The corrected rates are 96%, 79% and 92%.
- The third draft wins all three judge questions, and beats no skills 16-2 on fit, 20-3 on flow and 14-1 on faithful. Its faults are not noise: two recounts of the same texts gave 11 / 0 and 7 / 1. Most play down a result against the study with a judgement the report does not make ("a false alert costs little if the check is simple").
- On the twelve cases of the first two sets, which were tuning material by then, a nearly identical text had 5 faults against 19 (recounts 5 / 23 and 4 / 16). The gain on faults therefore depends on the cases.
- Check pass rates as registered were 58% / 83%, 92% / 71% and 67% / 75%. Many rejections were correct text, such as a sum of table cells or "the only district studied". With the checks corrected for every condition the first and third runs are 24 of 24 on both sides, so the checks do not separate the versions there.
- A matching change to `independent-review` found 4 of 4 planted problems in every review, as did the old version and no skills. It was withdrawn.
- `gpt-6.3-astra` was not tested: its account answered every request with 402 (`deactivated_workspace`) through the fourth run. The maintainer then dropped it from this round, so the evidence covers Opus 5.6 only, with a judge from the same vendor.

## Guided commands on real material (`/report` and `/career` 2.0.0)

One run before and one after the change, on the same two sets of private documents, with Opus 5.6 at medium effort through omp. This is a check that the change works, not a benchmark: one author, one run a side, and the same model writes and compares.

- **Questions.** `/report` asked 17 questions and `/career` 15; both now ask 5. The message went from 774 to 376 words and from 766 to 317 (Vietnamese, counted by syllable, so longer than the English target of 250). `/post` and `/docs` asked 5 each in one try.
- **Overstatement in the report.** Two models compared each section with the earlier version, and one checked every flag against all the material. It confirmed 19 departures before and 3 after; one of the 3 is a figure the new run corrected on purpose from the chart data. The second run also left 88 of 169 paragraphs as they were, against 19 of 168 in the first, so part of the drop comes from rewriting less.
- **Length.** A report told to keep its length grew 10% before and 4% after.
- **The letter.** The first new letter was longer than the old one (about 450 words against 365) and toured four matches. After the outline got a word count and a cap of one story and two matches, a third run gave about 360 words and kept to the cap.
- **A fault found on the way.** The first new `/career` interview listed "has not worked with such data" as an assumption because the history was silent. The interview now treats silence as open.
- **A fault the third run let through.** A claim that stood only in the old résumé went into the assumptions, was marked confirmed by a general "ok", and passed the truth check into the letter and the CV. "Ok" now settles choices, not facts, and a claim found only in an earlier draft is asked by name or cut back to the history. In a fourth run the command asked about that claim, left it open after "ok", and did not write it.

`/paper` was not run, and `/post` and `/docs` only as far as their questions.

## Limits

- **The checks and the skills were written by the same team.** Some checks were corrected after reading outputs. Each fix was justified in the check's note and applied to every condition. The fixes still lean toward the outputs we read most, which were ours. Treat the judge columns as the less biased signal.
- **Results come from one model.** In a run that silently fell back to gemini-3.8-flash, the same skills passed 21 of 36 runs, against 29 of 36 for gpt-6-sol.
  - Run `v-weak-opus` (claude-opus-5-5 as writer and judge; the 24 cases that were weakest with gpt-6-sol, 3 repeats, 0 host errors): skills 20 of 72, no skills 19 of 72, so no gain on checks there; the judge preferred the skills 34 to 7 (6 inconsistent, 1 tie, 24 style-mode verdicts). Opus loaded the case's skill in 47 of 72 runs (gpt-6-sol: 51 of 54 on the same cases). project-report and report-writing failed every run in both conditions. Many fact-check failures are correct arithmetic the checks do not list as allowed: "10 ms over the limit" (310 − 300 ms) and "960 hours" (640 accounts × 1.5 hours). gpt-6-sol states such figures as given, while Opus derives them. Until those checks accept shown arithmetic, the Opus pass rates understate both conditions.
- **Competitor and old-skills numbers come from an earlier commit** (`v-final2-omp`), before the generic routing descriptions and the rewording away from source text. The current skills were run as a whole only against no skills (`v-final4-omp`).
- **Three repeats per case.** Differences of one run per case are noise.

## Unit tests

All test suites pass:

| Suite | Tests | What it covers |
|---|---|---|
| `tests/_meta` | 101 | Every skill follows the shared contract: frontmatter, version, 500-line limit, `eval.md`, `agents/openai.yaml`, links, no source names, no benchmark scenarios in skill text, no case-prompt wording in descriptions |
| `tests/anti-slop-editing` | 107 | `slop_scan.py` and `fact_diff.py`: numbers, dates, negations, names, derived figures, house-rule punctuation bans |
| `tests/author-voice` | 30 | `voice_stats.py` |
| `tests/evidence-grounded-writing` | 77 | `claim_ledger.py` |
| `tests/project-report` | 32 | `inventory.py`, `build_report.py` |
| `tests/evals` | 452 | Grader, statistics gate, run harness, review stage, duplication and similarity tools |
| `tests/installer` | 20 | The npx installer, run in a temporary HOME |
| `tests/results-visualization` | 32 | `plotstyle.py` |

## Reproduce

```bash
python3 evals/grade.py --validate
python3 evals/run.py --host omp --repeat 3 --jobs 6 --judge omp --condition both --competitors \
  --variant iso=<old commit> --judge-pairs skill:baseline,skill:variant-iso,skill:competitor --out evals/results/<name>
for t in tests/*/; do uv run --with pytest --with pyyaml python -m pytest "$t" -q; done
```

See [evals/README.md](../evals/README.md) for hosts (Codex, Claude Code, omp), case format and the gate.
