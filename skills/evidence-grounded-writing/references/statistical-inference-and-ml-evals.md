Load when: a text reports a p-value, interval, significance, effect size, subgroup, many comparisons, error bars, or a machine-learning or LLM result (seeds, baselines, benchmarks, test sets).

# Statistical inference and ML evaluation

How a result is inferred decides how it may be worded. Each table row gives the failure, how to spot it, and the smallest honest rewording. Arithmetic, rounding and consistency are in [numbers-and-statistics.md](numbers-and-statistics.md); claim levels in [claim-strength.md](claim-strength.md).

Tiers: **official** = statement, guideline or venue checklist; **measured** = audit or experiment on published work; **opinion** = single-author argument. A rewording that rests only on opinion is a recommendation to the author, not a correction.

## Contents

- 1. P-values and significance wording
- 2. Effect size, intervals and power
- 3. Comparing groups and subgroups
- 4. Multiple comparisons and selective reporting
- 5. Units of analysis, error bars and description
- 6. Reporting standards by study design
- 7. ML results: variance, seeds and significance
- 8. ML results: test sets, leakage and contamination
- 9. ML results: baselines and tuning budgets
- 10. LLM and NLP evaluation details
- 11. Minimum a result statement should carry

## 1. P-values and significance wording

A p-value is the probability of data at least this extreme if the null model and every other assumption were true. It is not the chance the hypothesis is true, the chance of a fluke, or a measure of effect size (statement of a professional statistics society, 2016; 2019 editorial advised dropping the "statistically significant" bright line; two catalogues list 12 and 25 common misreadings).

| Failure | Spot it by | Smallest honest rewording |
| --- | --- | --- |
| p read as chance the result is a fluke, or the hypothesis false | "3% chance this is due to chance"; "probably true" | "If there were no effect, data this extreme would occur about 3% of the time under the model's assumptions" |
| 1 - p read as chance of replication | "95% likely to replicate" | State the interval; a replication needs its own power |
| Not significant read as no effect | "no effect", "had no impact", "did not differ" with a wide interval | "No difference was detected (estimate 1.2, 95% CI -0.8 to 3.2)" |
| Large p read as proof of the null | "confirms there is no difference" | Equivalence needs a margin and an equivalence test (section 2) |
| Significant read as important | "significant improvement" with a tiny estimate in a huge sample | Give the estimate with its interval in the unit the reader cares about |
| Bright-line wording | "marginally significant", "approached significance", "trend", "tended to", "highly significant" | "p = 0.07; estimate X (CI)". Report the p-value and the estimate; skip adjectives |
| p = .000 | Rounding to zero | "p < 0.001" |
| "Proves", "confirms", "demonstrates" the hypothesis | Verb choice on a p-value | "is consistent with", "supports" |
| Post-hoc (observed) power as the explanation | "the study was underpowered" computed from the observed effect | Observed power only restates p (argued in a 2001 statistics paper). Use the interval, or power for a pre-set meaningful effect |
| One-tailed test chosen after seeing the data | One-sided p; no pre-specified direction | Two-sided, or state the direction was fixed beforehand |
| p-value without the estimate | Abstract gives only p | Add effect size, interval and n |
| Reporting threshold only | "p < 0.05" with no exact value | Give the exact p (two or three decimals) |

"Significant" in prose means a test result; use "large", "marked" or a figure for size.

## 2. Effect size, intervals and power

| Failure | Spot it by | Smallest honest rewording |
| --- | --- | --- |
| Interval read as "95% chance the true value is inside" | That phrase, or a posterior-probability reading of a frequentist interval | "Values from about -0.8 to 3.2 are compatible with the data" |
| Estimate without interval | Point values in headline | Add the interval or say none was computed |
| Interval hidden when wider than the estimate | Interval dropped from abstract | Keep it; say the result is imprecise |
| Standardised effect size with no real-unit meaning | "d = 0.3" only | Also give the raw difference in units |
| Variance explained read as importance | "explains 4% of variance" read as negligible or large without context | Say what the units and the practical stakes are |
| Small-sample significant result reported at face value | Few units, a large significant estimate | In low-power studies, significant estimates tend to be inflated (the winner's curse) and can have the wrong sign. Say "likely overestimated" and give the interval (measured) |
| No sample-size justification | No power calculation | "No sample-size calculation was done" (in one audit, 89% of diagnostic studies had none) |
| "No difference" with no margin | Equivalence or non-inferiority asserted from p > 0.05 | Pre-set a margin; use equivalence testing (two one-sided tests) and report it; otherwise "not shown to differ" |
| Absence of evidence read as evidence of absence | "found no association" in a small study | "Too few cases to detect an association smaller than X" (long-standing 1995 note) |
| Practical significance skipped | Effect smaller than the smallest change that matters | Compare with the stated threshold of importance |

## 3. Comparing groups and subgroups

| Failure | Spot it by | Smallest honest rewording |
| --- | --- | --- |
| Difference between "significant" and "not significant" read as a difference | "A worked (p = 0.01) but B did not (p = 0.2), so A beats B" | Test the difference directly and report it (a 2006 paper's point; in a neuroscience audit of 513 articles, 79 made the error and 78 did the right test) |
| Within-group change as treatment effect | "Improved from 40 to 55 in the treated group" with no control | Between-group difference with interval |
| Subgroup effect with no interaction test | "worked in women but not men" | "Exploratory subgroup; interaction p = ...", or drop it |
| Baseline significance tests used to prove randomisation | p-values for baseline differences in a trial | Describe baseline balance with sizes, not tests |
| Overlapping error bars read as "no difference" | Eyeballed error bars | Compute the difference and its interval |
| Covariate coefficients read as effects | A table of every model term, all described causally | Only the exposure estimate is the target; label others as adjustment terms |
| Odds ratio presented as relative risk | "twice as likely" | Use odds, or convert with the baseline risk (see the numbers file) |
| Change scores ignoring regression to the mean | Extreme baseline group, "improved" | Compare with a control group or adjust for baseline |

## 4. Multiple comparisons and selective reporting

With k independent tests at the 5% level, P(at least one false positive) = 1 - 0.95^k (about 64% at k = 20). Flexible analysis multiplies the effective k without being counted.

| Failure | Spot it by | Smallest honest rewording |
| --- | --- | --- |
| Many tests, hits reported alone | One significant result from a long list of outcomes, subgroups or models | State the number run and the adjustment; "1 of 14 tests reached p < 0.05; adjusted p = 0.19" |
| Unplanned analysis written as confirmatory | "we hypothesised" in a paper with no registration | "Exploratory"; give the order in which analyses were done |
| HARKing | Hypothesis in the introduction fits the result too neatly | Present as a hypothesis generated by these data (measured source: 1998 review) |
| Analytic flexibility | Stopping when p < 0.05, optional covariates, outlier removal after looking, several dependent variables | Disclose the rule for stopping data collection, all variables and conditions collected, every exclusion with results with and without, and analyses with and without covariates (the disclosure list from a 2011 simulation study of undisclosed flexibility) |
| Outcome switching | Outcome in results differs from registration or methods | Say which outcome was pre-specified and give its result |
| Only significant outcomes reported | Methods list outcomes absent from results | Give all pre-specified outcomes |
| File-drawer / selective figures | Only positive panels shown | Say what was not shown |
| Correction not named | "adjusted for multiple comparisons" | Name the method and whether it controls the family-wise error or the false discovery rate |
| Forking paths | Same data analysed several ways until one agrees | Pre-register or report all specifications |

At the 5% level, about 5 of 100 tests on true nulls come out significant; a list of significant findings drawn from an uncounted pile is a hypothesis list.

## 5. Units of analysis, error bars and description

| Failure | Spot it by | Smallest honest rewording |
| --- | --- | --- |
| Pseudoreplication | Many measures from the same animal, patient, plate, school or seed counted as independent n (found in 27% of 176 ecology experiments in one survey) | "n = 6 animals (40 measurements)"; analyse by the unit that was assigned |
| Technical replicates reported as biological | "n = 3" that is the same sample run three times | Say what a replicate is |
| Error bars with no label | Bars on a chart with no statement | State SD, SE, 95% CI or range in the caption (measured: many readers misjudge them) |
| SE used to describe spread | "mean +/- SE" describing data | SD for spread, interval for the estimate (reporting guideline, 2015) |
| Symmetric bars that go out of range | Accuracy above 100%, a negative count | Interval on a suitable scale (logit, log), or bootstrap |
| Mean of skewed data | Latency, cost, income quoted as a mean alone | Median and a percentile, or the mean with the distribution |
| Correlation as effect size | "r = 0.4" with no plot | Plot; check outliers, curvature, restricted range; r squared is not importance |
| Averaged-away structure | Mean across clusters or time | Show per-cluster or over-time results where they differ |

## 6. Reporting standards by study design

A missing item is a reporting gap; it becomes a flaw only when the text depends on it. Keep three states apart: not reported, reported and flawed, reported and inconsistent.

| Design | Guideline | Typical items to check (as of November 2026) |
| --- | --- | --- |
| Randomised trial | CONSORT 2025 (adds an open-science section: registration, data and protocol access, patient involvement) | Flow of participants, primary outcome, harms, registration, analysis population |
| Trial protocol | SPIRIT 2025 | Pre-specified outcomes and analysis |
| Systematic review | PRISMA 2020 | Search, selection, risk of bias, number of included studies |
| Observational | STROBE | Design, confounders, missing data |
| Diagnostic accuracy | STARD (and STARD-AI) | Reference standard, spectrum, sample-size |
| Prediction model | TRIPOD+AI | Development versus validation, calibration |
| Animal studies | ARRIVE 2.0 | Randomisation, blinding, sample size |
| Statistics in general | SAMPL | SD vs SE, exact p, intervals, number analysed |
| ML-based science | REFORMS (32 questions in a consensus checklist) | Leakage, split, baselines, uncertainty |

## 7. ML results: variance, seeds and significance

| Failure | Spot it by | Smallest honest rewording |
| --- | --- | --- |
| Single run or best seed as the headline | One number, "best of N" unstated | Mean, spread and n runs; say whether the figure is best, mean or median |
| Mean with no spread or n | Table of means | Add standard deviation or an interval across runs and the run count |
| Few seeds, strong claim | 3 to 5 seeds; "robustly" | Interval estimates, or a larger run count; with few runs, point estimates mislead (measured in reinforcement-learning evaluation, which recommends interval estimates, an outlier-robust mean and performance profiles) |
| Variance source unstated | "std over seeds" | Say what varied: data split, data order, initialisation, hyperparameter choice, hardware non-determinism (all contribute; measured) |
| Gain smaller than run-to-run spread | Difference below the seed standard deviation | "No clear difference between methods" |
| No significance test or interval for a small gain | BLEU or accuracy gain of a few tenths | Paired test or bootstrap with the right unit; in one survey of 769 MT papers, differences were mostly claimed without a test or a human check (measured) |
| Test choice mismatched to the metric | t-test on a non-normal metric, test on pooled items | Choose a test that fits the metric and sampling (NLP guidance); report power where the gain is small |
| Folds or reruns treated as independent | A standard t-test over cross-validation folds, or over reruns scored on one fixed test set | Folds share training data and reruns share test items, so the naive test is too confident; use a corrected resampled test, a paired test on the shared items, or report the spread without a p-value |
| Spread missing with no reason given | One run per method, nothing said about reruns | State the run count and why there were no reruns (for example, a compute limit); keep the claim to that single run |
| Seeds as independent samples of the world | Claims about "the method" from one dataset's seeds | The interval covers seed variation on this data only |
| Performance reported without a tuning budget | Conclusion flips as the budget grows | Report validation score against the number of tuning trials or compute (measured) |

## 8. ML results: test sets, leakage and contamination

| Failure | Spot it by | Smallest honest rewording |
| --- | --- | --- |
| Test set used for selection | Choice of checkpoint, hyperparameters, prompt or threshold on test data | Select on validation; say the test set was used once |
| Repeated benchmark reuse | Years of tuning on one test set | "On the standard test set"; a fresh replica test set dropped accuracy by 3-15% (CIFAR-10) and 11-14% (ImageNet) with ranks mostly unchanged (measured) |
| Leakage | Preprocessing or feature selection fitted on all data; duplicates across splits; the same patient or document in train and test; features that encode the target; a test set from another period or population | Name the split; report the leakage checks run. A survey found leakage in 329 papers across 17 fields (measured); its eight types: no test set, preprocessing on all data, feature selection on all data, duplicates, illegitimate features, temporal leakage, non-independent splits, sampling bias in the test set |
| Contamination | Benchmark items likely in pretraining data | "No contamination check was run", or report results on a fresh equivalent set (a fresh-set study measured drops up to 8 points for some model families) |
| Proxy ground truth | Labels produced by a model | "Agreement with model X", not "accuracy" |
| Score normalised by the model's own best | Scores near 100% from self-normalisation | Raw and normalised side by side |

## 9. ML results: baselines and tuning budgets

Repeated measured finding: gains over weak or less-tuned baselines disappear when the baseline gets equal effort (retrieval, 2009; generative models, 2018; language models, 2018; metric learning, 2020; recommenders, 2019, where 7 of 18 neural methods were reproducible and 6 of those lost to simple tuned baselines).

| Failure | Spot it by | Smallest honest rewording |
| --- | --- | --- |
| Weak or untuned baseline | Defaults for the baseline, tuned values for the proposal | Same tuning budget for every method, with the budget stated |
| Outdated baseline | Latest strong method missing | Name the strongest one tried, or "stronger baselines were not run" |
| Baseline numbers copied | Different split, preprocessing, metric or version | Reproduce under identical settings, or label "numbers as reported in X" |
| Different training data, model size or compute | One side pretrained on more | Matched or stated, with compute |
| Gain from several changes credited to one | No ablation | "The combined change improves...", or add the ablation |
| Claim of general superiority | Two datasets, a few baselines | "Better on A and B; ties on C; not tested on D" |
| Wins reported, losses buried | Only winning datasets or metrics | Report all pre-chosen datasets and metrics |
| Narrative without test | An explanation of why it works, offered as a finding | "We hypothesise"; keep speculation apart (opinion: 2018 critique of ML scholarship) |

## 10. LLM and NLP evaluation details

- **Prompt and format sensitivity.** Small, meaning-preserving format changes moved accuracy by up to 76 points in one study (measured). Report the prompt template, the number of variants tried and the spread; do not state a single prompt result as the model's ability.
- **Model version and date.** API models change. State model name, version or date, temperature, number of samples, answer extraction rule.
- **Error bars for model evaluations.** Per-question uncertainty, clustered questions and paired model comparisons need their own standard errors (measured and recommended in a 2024 paper); a leaderboard gap smaller than the interval is a tie.
- **Judge models and humans.** Give the judge model, its prompt, agreement with humans on a sample; for human ratings, the number of raters, instructions and an agreement statistic.
- **Decomposed factuality.** To check a long output, split it into atomic claims and check each against a source (the approach behind two factuality benchmarks); a whole-output yes/no hides the failures.
- **Selected sample.** Say how the evaluation items were chosen; a hand-picked set measures the picker.
- **Venue requirements (as of November 2026, read 25 Nov 2026).** A major ML conference's 2026 paper checklist asks that the claims in the abstract and introduction match the results and their generalisation, that limitations are described, and, for any statistical-significance statement, that the source of variability (split, initialisation, run), the method (formula, library, bootstrap) and whether bars are SD or SE are given, and that symmetric bars do not run out of valid range; answering "no" with a justification is accepted. The checklist is required: papers without one are desk-rejected. A major NLP review programme's responsible-research checklist asks authors to describe limitations and reflect on the scope of claims, for example when only a few datasets or runs were used.

## 11. Minimum a result statement should carry

One sentence or short line per result, in this order. Anything not available is stated as not available.

1. The comparison: what against what, in what setting, with which baseline.
2. The estimate with unit, with the interval or spread and its kind (SD, SE, 95% interval, range).
3. The count: units analysed out of units started, and runs or seeds.
4. What varied to create the spread (split, initialisation, resampling) and the test or method if one was used.
5. How many things were tried (tests, models, prompts, tuning trials) and whether the analysis was planned.
6. The limit that matters for this claim (scope, dataset, contamination check, follow-up length).
