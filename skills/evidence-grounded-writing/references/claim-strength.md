Load when: rewriting a partial claim, judging causal, comparative or certainty wording, choosing hedge or booster words, deciding how far a result generalises, or placing uncertainty.

# Claim strength

A claim has two parts: what it says happens, and how widely. Evidence supports a certain width. Writing too wide is overclaiming; writing narrower than the evidence is sandbagging. Both mislead.

Evidence tiers used below: **measured** (corpus study, audit of published papers), **official** (reporting guideline, venue or standards-body document), **opinion** (single author or expert survey). Measured and official items set rules; opinion items set priorities. Abstract, title, conclusion and press-release wording is covered in [spin-and-overclaiming.md](spin-and-overclaiming.md); statistics wording in [statistical-inference-and-ml-evals.md](statistical-inference-and-ml-evals.md).

## Contents

- 1. The four levels
- 2. Claim types and the verbs that fit
- 3. Causal versus correlational wording
- 4. Generalising beyond the sample
- 5. Hedge and booster vocabulary
- 6. Comparison validity
- 7. Placing uncertainty
- 8. Editing without upgrading
- 9. High-stakes domains
- 10. Quick rewrite recipes

## 1. The four levels

Ordered by how much generalisation the sentence asserts.

| Level | What the sentence asserts | Evidence that earns it | Typical wording |
| --- | --- | --- | --- |
| Existence | It happened or is possible, at least once | One verified case, a working demo, one reproduced observation | "We observed...", "In one run...", "It is possible to..." |
| Narrow scope | It holds under stated conditions | A result in a named setting (data, version, population, period, configuration) | "On dataset X with setting Y...", "In the 2023 cohort..." |
| Systematic | It tends to hold across a range of conditions | Repeated across varied settings, with spread reported; not one lucky setting | "Across five datasets...", "On average...", "In most of the 40 cases..." |
| Guarantee | It always holds, for all inputs or everyone | A proof, an exhaustive check, or a mechanism that rules out exceptions | "For every input of type T...", "cannot exceed..." |

How to choose:

1. Write down what the evidence covers: how many cases, which conditions, which period, how much variation.
2. Choose the highest level the evidence covers. One setting is narrow scope, even if the author believes it is general.
3. State the scope in the sentence itself (the setting, the count), not in a vague hedge.
4. If the author wants a higher level, name the missing evidence ("a second dataset", "a longer period") instead of softening with "may".

Hedges versus levels:

| Hedge version | Level version |
| --- | --- |
| "This may possibly improve speed in some cases." | "Median latency fell 20% on the read-heavy benchmark; write-heavy loads were not tested." |
| "Results suggest the method might generalise." | "The method beat the baseline on all three tested datasets; no other datasets were tried." |
| "It could be argued that users prefer X." | "14 of 20 interviewed users chose X." |

A hedge is right when the uncertainty is real and about the effect itself (an interval that spans zero, a preclinical result). It is wrong when it hides that the author does not know what the evidence covers. Stacked hedges collapse to one ("may possibly be able to reduce" becomes "may reduce"); never collapse to none when the evidence is that weak.

Guarantee words ("always", "never", "all", "guarantees", "proven") ask for a proof or exhaustive check. A benchmark, however large, is a systematic claim. If no proof exists, downgrade the wording and keep the number. A proof covers only its own assumptions: name them next to the guarantee, and check that the experiments run under them; where they do not hold, the guarantee does not carry over to the measured setting.

## 2. Claim types and the verbs that fit

Classify before choosing verbs.

| Type | Says | Safe verbs | Needs |
| --- | --- | --- | --- |
| Descriptive | What was observed | observed, measured, recorded, counted | A defined sample and a stated source |
| Associational | Two things move together | is associated with, co-occurs with, is higher among | Both measured; the direction and size stated |
| Predictive | One thing forecasts another | predicts, forecasts (with error) | Out-of-sample test, not only fit on known data |
| Causal | One thing produces another | causes, leads to, reduces, drives | A design that isolates the cause (section 3) |
| Mechanistic | How it works inside | works by, through, via | Direct process evidence, not only an effect |

Rules of thumb:

- Pick the verb for the type the evidence supports, not the type the author hopes for.
- A good prediction score does not show a cause. An effect after an intervention does not show the proposed pathway. A plausible mechanism says how an effect could happen, not that it does; use one only if the source describes it, and never invent one to make a sentence sound explained.
- A proposal or hypothesis is labeled as such; it is not written in the grammar of a finding.
- Match evidence to claim: causal needs a design that isolates the part (ablation, randomisation, comparison group); generalisation needs varied settings; improvement needs a fair baseline; descriptive needs a defined sample; scoping needs stated bounds. One experiment rarely covers two.
- Keep the statement class (measured fact, estimate, calculation from stated inputs, forecast under assumptions, opinion, recommendation) when rewording: "estimated" stays in, a scenario keeps its condition, a point raised in interviews is not reported as a rate, advice is not presented as a result.
- The kind of evaluation sets a ceiling: real ground truth allows the full claim; a synthetic proxy allows claims about proxy consistency only; a simulation needs "in simulation"; human judgments need an agreement statistic. Scores divided by the model's own maximum, or references built from model output, are not ground truth; show raw and normalised scores side by side.
- Observation first, interpretation after: what was seen, in what population, over what period, then what it might mean.

## 3. Causal versus correlational wording

Ask in order; each "no" lowers the wording one step.

1. Was the supposed cause varied (by the author or an experiment) while other things were held steady or balanced?
2. Did the cause come before the effect?
3. Are the main alternatives ruled out or addressed (concurrent changes, who chose to take part, natural recovery or drift, regression to the mean, measurement change)?
4. Does the effect follow when the cause is removed or the dose changes?
5. If several things changed together (a bundle), were they separated?

Wording ladder, strongest to weakest:

- "X causes Y" / "X reduced Y": controlled design, alternatives handled.
- "X appears to reduce Y; we could not rule out Z": decent design with a named gap.
- "Y was lower after X": before and after, no control.
- "Y is lower among people who do X": cross-section, selection unaddressed.
- "X and Y moved together": co-movement only.

Screen for causal-implying words (a screen, not a verdict: in a 2022 audit of 1,170 abstracts, three reviewers disagreed often on how causal a sentence read, so judge the whole sentence and its surroundings):

| Reading | Words that carry it |
| --- | --- |
| Strongly causal | cause, prevent, lead to, result in, produce, drive, effect of X on Y, due to, because |
| Often read as causal | reduce, increase, improve, impact, affect, influence, protect, promote, contribute to, benefit, harm |
| Associational | associated with, linked to, related to, correlated with, higher or lower among, predicts, risk marker |

Measured facts that change how to use the screen:

- "Associate" is by far the commonest linking word in health abstracts (about 46%); "cause" is rare (under 1%). The weak wording is usually already there; the slip is elsewhere.
- Where the slip sits: a recommendation after an association. About a third of abstracts carried an action recommendation, and in 44.5% of those the advice implied more causality than the sentence it followed. Advice inherits the strength of the causal claim it needs. If the design is associational, the advice becomes "worth testing", not "should".
- A disclaimer does not cancel a causal sentence next to it. "Causal inference is not possible" followed by "so X should be reduced" still claims.
- Avoiding the word "cause" is not the fix by itself (opinion, 2018, widely cited): when the aim is causal, say so, name the estimand and the assumptions the design needs, and report what would break them. Euphemisms ("is linked to") that carry a causal aim hide the assumptions without removing them.
- Causal verbs in a non-randomised study are the commonest spin in observational research (measured: 53% of 128 abstracts in one review; 31% of 525 obesity and nutrition papers in another, and more often when the primary result was not significant).

Special cases:

- Technology and product changes: when two improvements shipped in one release, claim the release. To credit one part, show the part removed or switched off.
- Experiments are not automatic proof: heavy dropout, non-comparable groups or a bundled treatment mean softening.
- Observational work can support causal wording when the design and assumptions are stated and checked. Say which design and what would break it.
- Covariate coefficients from a model built to estimate one exposure effect are not effects of those covariates (the "Table 2 fallacy"). Describe them as adjustment terms or leave them out.
- Not significant is not "no effect": write "no difference was detected (interval X to Y)" and say whether the study could detect an effect of the size that matters. Equivalence needs its own test and margin (details in the statistics file).
- Post-hoc patterns are exploratory; label them.
- Inference traps, each with the fix in brackets:
  - the outcome may drive the exposure [say the design cannot tell the direction];
  - improvement after an intervention may be recovery, drift or regression to the mean [name the rival, or add a comparison group];
  - hardware, load or release changed together [credit the bundle];
  - a group-level pattern is not a statement about one person [keep it at group level];
  - a handful of cases or one anecdote is not a rate [report the count; one safety signal is still worth reporting as a signal];
  - "no harm found" is not "safe" unless the search could have found it [say what could be detected];
  - many comparisons make chance hits likely: with k independent tests at the 5% level, P(at least one false positive) = 1 - 0.95^k, about 64% for k = 20 [say how many were run, label unplanned ones exploratory];
  - only successful runs, a truncated axis or a favourable subset are shown [report the rest or say what was left out];
  - a surrogate or proxy outcome stands in for the real one [name the proxy; see section 4];
  - silence in the record is treated as falsity [keep "not on record" and "false" as separate states; never assert a first-person negative from silence—ask the author];
  - a narrow textbook or formal-template definition is used to rule out real work [keep definitions of domain terms at definition level; do not disqualify experience the author performed].

## 4. Generalising beyond the sample

The finding holds for what was sampled. Each row below is a way to widen it silently; the fix names the sampled thing.

| Widening | Spot it by | Smallest honest rewording |
| --- | --- | --- |
| Animal, cell or simulation to people | "in mice" or "in vitro" dropped; "humans" or "patients" appears with no human data | Keep the species or system in the sentence: "reduced tumour size in mice" |
| Surrogate or proxy to the real outcome | Biomarker, page views, benchmark score, proxy metric written as health, understanding, capability | "raised the biomarker"; "page views doubled"; "scored higher on benchmark B" |
| Sample to population | "users", "people", "the market" from a convenience, volunteer or opt-in sample | "among the 120 respondents"; keep the sampling route |
| Subgroup or setting to everyone | One site, one age band, one language, one country, one hardware setup | Name the site, band, language or setup |
| One intervention to its class | A named drug, model, prompt or tool result written as the whole category | Name the exact item and version |
| One dataset or benchmark to a general ability | "generally", "robustly", "in the real world" after one or two datasets | "On datasets A and B..."; name what was not tried |
| Short follow-up to long-run effect | Weeks of data, "sustained", "long-term" | State the follow-up length |
| Present to future | "will", "going to" from a trend | A trend label with its window, or a scenario with its assumptions |
| Average to the individual | "you", "patients" from a mean difference | "On average, the group..." |
| Main result to an unpowered subgroup | Subgroup finding with no interaction test | Label it exploratory with the count |
| Extreme case to typical | "up to 40%" quoted as 40%; best seed or best run | Give typical and best, or the median |
| Fit on seen data to prediction | Training or in-sample accuracy written as predictive power | Report the held-out figure, or say it was not held out |

The first six rows match the "inappropriate extrapolation" group of a 39-type taxonomy built from systematic-review audits (see the spin file); the rest come from corpus studies and single-author catalogues listed in the inventory.

## 5. Hedge and booster vocabulary

Hedges lower commitment; boosters raise it. The lists come from a 2.2-million-word corpus of research articles spanning 1965 to 2015 and from annotation of 2,167 findings.

| Class | Words | Notes |
| --- | --- | --- |
| Modal hedges | may, might, could, would, should | "May" is the most frequent hedge and is ambiguous (permission or possibility). Prefer "can" for ability and a stated probability or "probably" for likelihood |
| Hedging verbs | suggest, indicate, appear, seem, tend, propose, imply | Weaker than "show"; the pair "suggest ... may" stacks two hedges |
| Hedging adverbs and adjectives | probably, perhaps, possibly, likely, possible, relatively, somewhat, largely | Say how large or how likely if the evidence tells you |
| Approximators | about, roughly, around, approximately, generally, typically, often, usually | Give the number or the proportion |
| Boosters | show, demonstrate, prove, establish, confirm, clearly, obviously, definitely, certainly, undoubtedly, must, always, never, in fact | Keep only when the level (section 1) is earned; "clearly" and "obviously" tell the reader how to feel, not why |
| Cognitive verbs | think, believe, know, find | Act as either; "we believe" marks opinion and "we find" marks evidence, so match them to what follows |
| Scalar intensifiers | dramatic, substantial, remarkable, huge, large, major, significant (non-statistical) | Replace with the figure; "significant" means statistically significant in a research text (see the statistics file) |

Reporting-verb ladder, strongest to weakest, for a result the author did not produce: prove > demonstrate, establish > show, find, report, observe > indicate, suggest > appear, seem > may, might > speculate. A source that "suggests" is not upgraded to "shows"; this is one of the commonest silent upgrades in citing (see the citations file).

Measured limits on word lists:

- Hedges alone only partly explain how certain a finding reads: certainty has a level and aspects such as the quantity, the generality and the source. Count nothing as a quality metric; judge the sentence.
- Hedge and booster rates differ by field and decade (hedges rose in some engineering and biology text, fell in several soft sciences), so a norm from one field does not transfer. These lexical lists are English only.
- A booster in the abstract with a hedge of the same finding in the results is a mismatch; the abstract may not be stronger than the body (see the spin file).

Certainty scales that fix wording to evidence (official, use when the text reports a rating):

| GRADE certainty | Wording that fits |
| --- | --- |
| High | plain verb: "reduces", "increases" |
| Moderate | "probably reduces", "likely increases" |
| Low | "may reduce", "the evidence suggests" |
| Very low | "the evidence is very uncertain about the effect" |
| No clinically important effect | "little to no difference" |

| IPCC likelihood term | Probability |
| --- | --- |
| Virtually certain | 99-100% |
| Very likely | 90-100% |
| Likely | 66-100% |
| About as likely as not | 33-66% |
| Unlikely | 0-33% |
| Very unlikely | 0-10% |
| Exceptionally unlikely | 0-1% |

Use likelihood words only where a probability was assessed; confidence (how good the evidence and how much agreement) is a separate axis and is never read as a probability. Do not borrow these labels for an author's own guess.

## 6. Comparison validity

"Better", "faster", "cheaper", "beats", "outperforms" are comparisons. Check five things:

1. **Same baseline.** Is the thing compared against current and fairly set up? A weak, untuned or outdated baseline makes any result look good (ML detail: statistics-and-ML file).
2. **Same metric.** Same definition, unit and direction. If the author's metric differs from the source's, say so.
3. **Same conditions.** Same data, hardware, time window, population, tuning effort, budget. Matching everything is often impossible and is not required; hiding the gap is.
4. **Same time.** Prices, versions, rankings and benchmarks age. Give the date or version of both sides.
5. **Same amount of evidence.** One run against a ten-run average is not fair. Report spread or number of runs where the gap is small.

Also:

- Report where the thing does worse, ties, or was not tested, in proportion to the reader's decision. Promotion may stress strengths; it must not hide a failure that affects the choice.
- Where the gain is small, show raw numbers next to the relative change.
- Each metric shows one property; say which property the claim is about.
- Baseline numbers say where they came from: reproduced by the author, or taken from a paper.
- Ties and parity are results. When a metric has raw and adjusted forms, give both.
- Do not blend figures with different definitions, windows, currencies or price bases into one number without converting and saying so. Do not average two conflicting measurements into a made-up midpoint.

## 7. Placing uncertainty

- State a limit where it changes what the reader should do or believe, directly beside the claim it limits.
- State it once. A limit that applies to the whole result goes in one clear place, not on every line.
- Make it specific: what is unknown, why, and which way it could move the result. "Results may vary" says nothing; "we tested one dataset, so the gain on noisier data is unknown" does.
- Keep real uncertainty (an interval, a disagreement between sources) in the text.
- Do not apologise for a solid result.
- Null, unexpected and inconclusive findings stay in with the prominence they deserve. If two credible sources disagree, report both and the likely reason.
- A limit followed by a sweeping superlative ("systems differ, but ours is the best overall") cancels the limit. Keep the claim inside the tested boundary and name where the method degrades or was not tried.
- Do not close with a blanket "more research is needed". Name the missing evidence or say nothing.
- Venues now ask for this explicitly: a major ML conference's 2026 checklist asks that the abstract and introduction claims match what the results support, including how far they generalise, and a limitations item (as of November 2026).

## 8. Editing without upgrading

When revising any text, never raise strength unless new evidence is in the ledger. Frequent silent upgrades:

| Source says | Bad edit | Why |
| --- | --- | --- |
| "in 2 of 5 trials" | "in trials" or "often" | count and scope lost |
| "may reduce" | "reduces" | qualifier dropped |
| "no significant difference" | "no difference" | detection limit dropped |
| "associated with" | "leads to" | type changed |
| "associated with ... so consider X" | "X lowers risk" | advice turned into an effect claim |
| "we observed" (one run) | "the method achieves" | existence raised to systematic |
| "up to 40%" | "40%" | best case presented as typical |
| "among 120 respondents" | "users say" | sample presented as population |
| "not tested on X" | (sentence removed) | limit erased |
| "in mice" / "in vitro" / "in adults over 65" | "in animals" / "in cells" / "in people", or scope dropped | population widened |
| "the cohort showed" | "you should" / "people can" | group result turned into advice |
| "no harm was observed in 40 patients" | "safe" | absence of detection written as safety |
| "under these assumptions" / "forecast" | "will" | scenario written as prediction |
| "page views doubled" | "readers understood the guide" | stand-in measure written as outcome |
| "no match in the two archives we searched" | "it was never published" | empty search written as absence everywhere |
| "the authors suggest" | "research shows" | reporting verb raised and source blurred |
| "improved 12% (one seed)" | "improves by 12%" | run count and spread dropped |
| "a trend toward" | "improved" or "no effect" | a nonsignificant result decided either way |
| (record is silent on X) | "I have not done X" | silence treated as a confirmed negative ("not on record" is not "false") |
| performed X in practice without a formal template | "has not done X" | narrow textbook definition used to rule out real experience |

If tightening for length, shorten words, not scope. When shorter and accurate conflict, accuracy wins.

Concision trap: collapse stacked hedges to one and cut filler ("it is important to note that"), but keep scope words (species, population, setting, period), numbers and the hedge that carries real uncertainty. "may reduce X in mice" stays so. Removing an unsupported claim is an honest edit, but list it in the change list; do not reword so the problem merely stops being visible.

## 9. High-stakes domains

For health, legal, financial, safety or security statements:

- Report what the supplied source says and cite it; add no dosage, legal conclusion, tax or investment guidance, or safety assurance from memory.
- Do not turn group-level findings into individual advice.
- Log `[VERIFY: qualified source for <statement>]` in the ledger and reply when the author wants to publish something that could change someone's health, rights or money; in the reader's text the statement stays attributed to the supplied source and carries no marker.
- Keep jurisdiction and date: laws, guidelines and prices differ by place and expire.
- Required disclaimers stay as written.
- Health claims: a recommendation needs the evidence behind it. A trial's secondary or subgroup result is not a basis for practice advice; the severity ranking in the spin file puts unsupported recommendations first.

## 10. Quick rewrite recipes

1. Find the level the evidence earns (section 1).
2. Put scope words in: how many, which condition, which period, which species or population.
3. Replace the verb with the one that fits the type (sections 2, 3, 5).
4. Check each widening in section 4 against the sampled thing.
5. Add the one limit the reader needs, beside the claim.
6. If the result still reads too weak to publish, the answer is more evidence, not stronger words: say in the text what the evidence does not show, and list the missing evidence as `[ASK AUTHOR: ...]` in the reply.
