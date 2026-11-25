Load when: a text contains percentages, rates, averages, changes over time, rounded values, ranges, tables or charts of numbers, when the same number appears in several places, or when result files are supplied to check the text against.

# Numbers and statistics

A number is only as useful as its context. Check the arithmetic, then check what the number is a number of. Significance, intervals, multiple comparisons and machine-learning evaluation are in [statistical-inference-and-ml-evals.md](statistical-inference-and-ml-evals.md).

## Contents

- 1. The context a number needs
- 2. Arithmetic checks
- 3. Absolute risk, base rates and natural frequencies
- 4. Rounding, precision and units
- 5. Consistency across the document
- 6. Plausibility and recomputation checks
- 7. Tables, figures and captions
- 8. Turning a number into a sentence
- 9. When the data cannot support an estimate
- 10. Category swaps to catch
- 11. Derived and external figures
- 12. Auditing numbers against raw results

## 1. The context a number needs

For each important figure, the reader can answer:

| Question | Example of a missing answer | Fix |
| --- | --- | --- |
| What is it measured in? | "latency improved by 120" | "120 ms" |
| Out of what? (denominator) | "40% failed" | "40% (48 of 120 requests) failed" |
| Over what period or population? | "sales grew 15%" | "sales grew 15% from Q1 to Q2 2024" |
| Compared to what? | "30% faster" | "30% faster than version 2.1 on the same machine" |
| How was it computed? | "average score 7.2" | "mean of 5 ratings per item, scale 1-10" |
| How sure are we? | "effect of 2.3 points" | "2.3 points (95% interval 0.4 to 4.2, 80 participants)" |
| How many were analysed of how many started? | "retention 90%" | "90% (72 of 80 analysed; 20 enrolled, 8 lost)" |

Not every number needs every item. Version labels, dates, port numbers and plain counts of things listed in the text do not need denominators or intervals. Measured or inferred results do.

If the author has not supplied a unit, denominator or period, do not guess it: leave the figure out of the reader's text, or give it only as far as the notes do, and ask in the reply (`[ASK AUTHOR: denominator for the 40%]`).

## 2. Arithmetic checks

Do them yourself, in the open, before keeping a number.

- **Percent change** = (new - old) / old x 100. A drop from 210 ms to 168 ms is -20%. "Reduced by 96%" would mean the new value is 4% of the old.
- **Percent versus percentage points.** 10% to 12% is +2 percentage points, +20% relative. "Up 2%" for that rise is wrong.
- **Relative versus absolute.** "Cut the error rate by 50%" may mean 0.02% to 0.01%. Give both when the base is small or the gain looks big (see section 3).
- **Combining separate improvements.** Relative gains multiply: a 20% cut and a 10% cut leave 0.8 x 0.9 = 72%, a 28% cut, not 30%. A figure computed this way is a projection assuming independence; only a run with all changes together is a measured combined effect.
- **Reverse changes are not symmetric.** A 50% fall needs a 100% rise to recover.
- **Reading "times".** "3x faster" is ambiguous (three times the speed, or a third of the time). State the pair of values.
- **Sum checks.** Parts add to the whole (allow rounding). Percentages in an exclusive set add to about 100%; if not, say why (multiple answers, missing category).
- **Rates.** Per what: per 1,000 users, per year, per request. Compare rates only over the same unit and period.
- **Averages.** Name the average and match it to the question: the mean when the reader needs a total (total = n x mean); the median or a percentile for a typical experience under skewed values. Give the spread. An average of averages is not the overall average unless the groups are equal in size.
- **Sample size.** State how many units the number rests on and what a unit is (people, sessions, seeds). Many measurements on a few units are not many independent results.
- **Total versus evaluable counts.** Say how many were excluded, lost or unmeasurable before quoting percentages of the rest. A rate that needs a follow-up window (resolved within 30 days, retained after 90) has a denominator of only the cases whose window has closed; cases still inside the window are pending, neither failures nor successes.
- **Odds are not risks.** An odds ratio overstates the relative risk when the outcome is common (roughly above 10%); writing "twice as likely" for an odds ratio of 2 is wrong. Say "odds" or convert with the baseline risk.
- **Ratios and shares from small counts.** 3 of 4 is 75%, but the interval is huge; give counts when n is small.

## 3. Absolute risk, base rates and natural frequencies

A relative figure alone cannot be judged. Always give the absolute figures beside it, and put frequencies in natural form.

- "Reduces risk by 25%" can mean 4 events per 1,000 falling to 3. Write "from 4 in 1,000 to 3 in 1,000 (25% relative, 1 in 1,000 absolute)". Journal guidance asks for absolute numbers alongside percentages (official).
- Natural frequencies ("9 of 98 flagged people have the condition") are understood better than conditional probabilities or percentages of percentages (measured in studies of clinicians and patients).
- **Base rate.** A positive test is not the same as the condition. A test that finds 90% of true cases and wrongly flags 9% of healthy people, in a group where 1% have the condition, gives about 9 true among 98 flagged: roughly 9%. "90% accurate, so a positive means 90%" is wrong by a factor of ten. Always state the group's prevalence.
- **Screening survival.** A higher five-year survival after screening can come from finding disease earlier (lead time) or from finding harmless cases (overdiagnosis). Only a lower death rate in the whole screened and unscreened groups shows benefit.
- **Number needed to treat** = 1 / absolute risk reduction; it needs a time frame.
- "Most X are Y" is not "most Y are X". A group-level association does not give any one person's outcome. A large relative risk on a tiny base is still a tiny absolute risk. Results drawn only from the successes say nothing about failure rates (survivorship).

## 4. Rounding, precision and units

- Round only at the end; keep full precision in the working.
- No more digits than the measurement supports: 12.3456 ms from a timer with 1 ms resolution is false precision. With fewer than about 100 units, whole-number percentages with the count are enough (reporting-guideline advice).
- Round so the meaning survives: 99.6% is not "100%" if the point is that failures exist; 0.4% is not "0%".
- Round the uncertainty first (one or two significant digits), then the estimate to the same place: 12.346 +/- 0.023 mm.
- Say what the plus-minus is: standard deviation, standard error or a 95% interval.
- Zero is not "missing", "not measured", "below detection" or "not applicable". Write which.
- If an interval is wider than the estimate, say so.
- Quantities that cannot be negative but measured so are reported as measured and discussed, not cut to zero.
- One decimal count per column; consistent units (do not switch between ms and s mid-paragraph); a space between number and unit, and the unit symbol unchanged in plural.
- P-values are reported to two or three decimals, or as "p < 0.001"; never "p = 0.000" (reporting standards).
- Constants and conversion factors come from an authoritative table, not memory.
- Check the order of magnitude against a known scale: a result can be correct arithmetic and impossible (a tenfold speedup of a step that is 3% of runtime).
- Words used in a technical sense keep it: "significant" means statistically significant, "random" means by a chance mechanism you can name, "normal" means a distribution, "correlation" means a coefficient, "sample" means a defined selection (official journal guidance). Use "large", "typical", "chosen", "association", "group" for the loose senses.

## 5. Consistency across the document

1. List every number that appears more than once (summary, body, tables, figure captions, conclusions).
2. Confirm each occurrence agrees in value, unit, denominator, population and label.
3. A legitimate difference (different subset, different time) is named in the text.
4. Check table and figure values against the prose, and totals against rows.
5. After any edit that touches a number, re-run the list for that number.
6. Terms stay stable: not "accuracy", "success rate" and "hit rate" for one measure.
7. A figure's caption and the table beside it describe the same run, the same split and the same metric (a frequent mismatch when tables and captions were written at different times).

## 6. Plausibility and recomputation checks

Numbers can be internally impossible. Recompute before trusting.

| Check | How | Measured relevance |
| --- | --- | --- |
| Mean of integer data | A mean of n integer scores must equal an integer divided by n; test whether any integer total gives the reported mean (the GRIM test) | One audit found at least one inconsistent mean in 36 of 71 testable articles |
| p-value from test statistic | Recompute p from t, F or chi-square and the degrees of freedom; compare with the reported p | About half of psychology papers with null-hypothesis tests had at least one inconsistent p-value, about 1 in 8 grossly so |
| Percentages and counts | A percentage times n must be a whole number (allow rounding) | |
| Degrees of freedom and n | df must match the sample and design | |
| Interval and estimate | A symmetric interval is centred on the estimate; a ratio interval is symmetric on the log scale; the estimate lies inside it; a significant result's interval excludes the null | |
| Range and spread | A mean lies within its range; the SD cannot exceed the range | |
| Sums and subtotals | Rows add to totals; shares add to about 100% | |
| Direction | "Increase" matches the sign; "lower is better" metrics aren't described as gains when they rise | |
| Units | Magnitude fits physical sense (human reaction times, bandwidth, doses) | |

Report a failed check as a finding at its location; do not repair the number from memory. An inconsistency is a reason to ask for the source, not evidence of misconduct (a typo, a different rounding step or a different subset is far commoner).

## 7. Tables, figures and captions

- Axes start at zero for bars and areas; truncating a bar axis makes a small difference look large (measured in studies of chart reading). Line charts may use any range if it is stated. Do not rescale panels that are meant to be compared.
- Dual axes, 3-D effects and area or size encodings that grow by radius rather than area exaggerate. Use the simplest chart that shows the comparison.
- A caption names the measure, the unit, the n, the period, the comparison, and what any error bar or shaded band is (standard deviation, standard error, 95% interval, range). Unlabelled bars are a defect (see the inference file).
- Show the data points when n is small. A mean bar alone hides spread.
- Mark estimated, projected and illustrative values in the table itself.
- Tables give the same precision down a column; the text quotes the table, not a rounded cousin.
- Missing cells state why (not measured, not applicable, zero).
- A chart supports only the claim in its caption; prose claims about it follow the audit in section 12.

## 8. Turning a number into a sentence

- Put the number with its meaning: "95% of requests finish within 120 ms; the slowest 5% take longer", not "p95 latency is 120 ms".
- Concrete anchors beat adjectives: "cut build time from 14 minutes to 6", not "much faster builds". Use only anchors present in the evidence.
- One strong verified number beats five loosely sourced ones.
- Replace metricless words ("high throughput", "low overhead", "scalable") with the measured dimension, or cut them.
- Label examples as illustrative if not real results; never present an illustrative figure as data.
- Cut-offs and thresholds are heuristics unless proven; state the rule so readers can disagree.

## 9. When the data cannot support an estimate

Say so. "The data do not allow an estimate of X" is a valid result and belongs in the text. Do not fill the gap with a typical value, a plausible range from memory, or a number from a similar case. Offer the next step: the measurement that would settle it, as `[ASK AUTHOR: ...]` or `[VERIFY: ...]` in the reply, not in the reader's text.

## 10. Category swaps to catch

- Counts of items presented as counts of people or cases.
- A trend in a descriptive series presented as a cause or a rate of spread.
- Predicted values presented as measured values.
- An association in a group presented as a prognosis for an individual.
- A subset result (one site, one month) presented as the whole.
- A correlation among group averages (countries, schools, months) presented as a link within individuals (ecological error); a pooled trend that reverses within every subgroup (Simpson's paradox).
- A share of a changing total presented as a change in the part.
- A survey answer presented as behaviour, or a stated intention presented as an outcome.
- A model score presented as a real-world rate.

## 11. Derived and external figures

- **Growth rates (CAGR):** show start, end and number of periods; undefined from a zero or negative start; hides volatility and breaks.
- **Nominal and real values** never share a total or growth rate; name the deflator. Record every currency or unit conversion as a calculation (rate, date, source, order of conversion and deflation).
- **Shares and concentration:** one scope, metric, denominator and period; show the unknown or residual share rather than forcing 100%.
- **Surveys:** for an opt-in or other non-probability sample write "among respondents"; no margin of sampling error; no "representative" for a large sample; show the unweighted base of small subgroups; a one-time survey does not support cause. AI-generated or simulated answers are not a survey and are never counted as participants.
- **Unknown is not no, and neither is zero.** Keep `unknown`, `not applicable`, `not measured` and `0` apart in tables.
- **Illustrative figures are labelled as illustrative**; fixture dates, smoke-test output and placeholder values are not evidence.

## 12. Auditing numbers against raw results

Use when result files, tables or logs come with the draft.

1. **Extract** every number, percentage, comparison and scope statement with its location (section, table, caption, inline).
2. **Trace** each to the raw file and the exact value. Compare the whole tuple: metric, value, unit, subject, condition (p50 versus p99, train versus test), locator. A correct number attached to the wrong system or condition is an error.
3. **Classify** each: exact match; rounding acceptable; ambiguous mapping; missing evidence; configuration mismatch; aggregation mismatch; number mismatch; scope overclaim. Rounding is acceptable only to the displayed precision: 84.7 may appear as 84.7 or 85, never as 85.3.
4. **Failure modes to look for:**
   - number inflation (text 85.3, file 84.7);
   - a best-run headline while the mean is lower (say whether the figure is average, best or median);
   - "average over 5 seeds" when the files hold 3 runs (count the runs);
   - a wrong delta: 85.3 against a base of 73.1 is +16.7%, not +15%;
   - compared items run with different settings, splits, data, prompts or tuning effort;
   - a caption that describes something other than what the figure or table shows;
   - "consistently outperforms" after two datasets;
   - a score divided by the system's own maximum, or a reference built from the system's output;
   - results in the text for runs, columns or metrics that no file contains (phantom results);
   - a metric computed on the training or tuning split reported as held-out;
   - cherry-picked checkpoint, seed, prompt or subset with the rest unreported;
   - a metric that is defined in code but never changes (dead metric) reported as a result.
5. **Fix the number from the file**, then fix the wording. Softening a sentence does not repair a wrong figure.
6. **Report** one row per finding: location, quoted text, text value, file value, correction. Overall: no numeric claims, not applicable; numbers but no raw files, blocked (say so, do not call the text fine); all reconcile, pass; rounding drift only, warning; any material mismatch, fail.
7. **State the limits.** The audit checks that the text reports the data faithfully, not whether the experiment was sound or the data justify the claim (claim-strength question). Re-run it when the text or the results change. If you wrote or edited the text yourself, say the audit is not independent and suggest a fresh reader (`independent-review`).
