# Pre-registration: v-study-later4

Written and committed before any run on `report-writing/heldout4-study-later-1` to `-6` (3 and 6 in Vietnamese). Nobody changing the skill has read them.

## Why this run

`v-study-later3` won fit 9-2, flow 11-8 and faithful 7-4 but failed as registered: 7 faults against 1, and checks passed in 67% against 75% of runs. All three excuses stood in conclusions, next to a rule asking that the second answer change what the first one is worth, which invited the writer to weigh a bad result away ("a false alert costs little if the check is simple").

Changes since then: answers are connected through what the host can do, not weighed against each other; a verdict on how little a result matters needs a measured cost; "depends on" counts as a cause; unmeasured daily work goes in the discussion instead of the results; limits include what was not counted, asked or tried.

On the 18 seen cases (`v-study-dev6`, 36 texts a side) three counts gave 3, 5 and 9 faults against 16, 16 and 17; fit 11-7, flow 19-10, faithful 5-3. The run before it, `v-study-dev5`, had fit 8-15 and led to the change about daily work.

## Design

- `report-writing` as committed with this file (skill) against 1.25.1 (`356e4b1`, variant-old) and no skills (baseline). Four repetitions, 24 texts a side, thinking medium, omp.
- Writers `claude-opus-5-6` and `gpt-6.3-astra`, reported separately. At the time of writing the Astra account still answers 402 `deactivated_workspace`; its run follows the same rules whenever it answers.
- Judge and fault counter `claude-sonnet-5-6`. Faults are counted three times and the mean is used, because single counts of the same texts have differed by several faults.

"Net" is wins minus losses; ties and inconsistent verdicts count for neither side.

## Per writer, 1.26.0 ships only if all hold against 1.25.1

1. Mean faults are lower, and mean lost limits are not higher.
2. Flow net >= 0, faithful net >= 0 and fit net >= -2.
3. Check pass rate no more than 5 points lower, using checks corrected as follows. A reader who sees the report and the rejected sentence, but not which version wrote it, decides whether the rejection is right. Wrong rejections are corrected for every condition. The rate before correction is reported too.

One run per writer; no skill edit between this file and the verdict. If a rule fails, the result is reported as failed and the decision goes to the maintainer. Six independent cases support a decision to ship and do not prove a general effect.
