Load when: the report compares options, vendors, competitors, or periods; scores or ranks anything; weighs costs against benefits or risks; or ends in options and a recommendation.

# Comparisons, options, and recommendations

A comparison exists to inform a choice. It is valid only if the candidates are measured the same way, the criteria were chosen before the results were known, and the reader can see which parts are proven and which are only claimed. Evidence status, the number ledger, and confidence wording are in [evidence and uncertainty](evidence-and-uncertainty.md).

## Contents

- 1. Fix the decision context first
- 2. Scope the set and say why
- 3. The measurement contract
- 4. Criteria, rubrics, weights, tension poles
- 5. Weighted scoring and its pitfalls
- 6. Options, including doing nothing
- 7. Cost, benefit, and value
- 8. Risks and risk registers
- 9. The recommendation
- 10. Quick checks

## 1. Fix the decision context first

Before scoring anything, write down in a few lines:

- The decision, the decision-maker, and the date.
- What matters most to this client or team (the differentiator or the requirement that dominates).
- Hard requirements: things any option must meet regardless of score (security level, legal requirement, budget ceiling, integration need).
- Tensions the decision turns on, as pairs (for example speed against consistency, or ease of use against configurability). Both poles are kept; see section 4.
- What must not be traded away (a positioning, a principle, a promise to customers).

Without this, criteria drift toward whatever data was easy to find, and recommendations may quietly erode what the client is.

If any piece is missing and cannot be derived from the material, ask once, or log it as a question for the author (`[ASK AUTHOR: ...]` in the reply). The memo states the gap plainly or leaves it out. Never invent the client's positioning.

## 2. Scope the set and say why

- Sort candidates into tiers: direct (same use, same constraints), adjacent (overlapping or adaptable), and reference or aspirational (mature examples that show the state of the art). Call a candidate direct only when it is close on several axes together.
- Aim for a decision-relevant shortlist rather than a census. Justify what is in and out; a skewed shortlist can make the choice look easy or hopeless.
- Sort on generic axes first so one type does not dominate, then prune to the instructive few. A usable habit is to scope perhaps ten to eighteen, profile perhaps eight to twelve; the counts follow the decision.
- Public-sector appraisal practice does the same in two passes: a long list screened against must-have objectives (the things the proposal has to achieve, not nice-to-haves), then a short list of about five that are developed in full.
- Survivorship check: visible, well-marketed candidates are not the whole field. Look for strong low-profile ones through directories, registries, or review sources and say you looked.
- Do not score before the set is scoped. Rating candidates that do not matter wastes effort and distorts the picture.
- Record every candidate the author or team set aside and why. Never quietly drop or reorder candidates.

## 3. The measurement contract

Fix these for every candidate and every number, and write them once where the reader can find them (table header, note under the table, or method section):

| Item | Question |
|---|---|
| Metric | Exactly how is it defined and computed? |
| Window | Same period, same as-of date? Seasonality and one-offs handled alike? |
| Baseline | Against what: last period, a standard, a rival, a control? |
| Scope | Same product tier, same use case, same geography, same environment? |
| Unit and denominator | Per user, per request, per month? Gross or net? Nominal or real? |
| Condition | Load, configuration, sample, percentile (a p50 is not a p99) |
| Source and date | Where from, when published, when retrieved |

When candidates cannot share a contract (a free tier against a paid one, one market measured by units and another by value), either normalize with a recorded conversion or put the mismatch beside the figure. A result built on mismatched bases is not a comparison.

Any conversion (currency, unit, nominal to real) is a calculation and is recorded as such. Never average conflicting measurements to make them agree; describe how they differ (method, date, environment, population) and say which you rely on and why.

**When windows or definitions differ and cannot be aligned,** do not rank, sum, or average on that criterion. Put the figures side by side with each window and definition named, say which way the mismatch could bias the result (a window with a launch spike, a holiday, or an outage flatters or penalizes its candidate) only when the material shows it, and state what measurement would make them comparable and who can supply it. The recommendation may still rest on the criteria that were measured alike; say that this one is undecided. The same applies across periods or survey waves: before comparing a metric between two of them, check that wording, population, definition, and collection mode did not change, and mark any break instead of feeding the difference into a trend. Where a definition change between periods strictly lowers counts (or strictly raises them) relative to the earlier rule and the newer period still moves the opposite way, you may state the **mathematically guaranteed one-sided bound** alongside the non-comparability warning — for example, that under the old rule the newer period would have been at least the reported count, so the true like-for-like increase is at least the raw gap (or, for a stricter-upward rule where counts still fell, that the true decline is at least the raw drop) — while stating plainly that the exact like-for-like delta remains unknown until one period is restated on the other's basis. Never invent a restated figure or estimate the rule's magnitude; when the rule change pushes in the same direction as the observed movement, no directional bound holds.

Break performance out by segment when a pooled number would hide the failure that matters (by site, region, customer type, scanner, workload).

## 4. Criteria, rubrics, weights, tension poles

**Criteria.** Choose the dimensions the decision actually turns on. A practical count is often six to ten; fewer is fine. Define each in one line and say what evidence would support a score. Criteria must be distinct: two that measure the same thing (cost and price, speed and latency) count one factor twice.

**Rubric anchors.** Use a small scale with level meanings that stay constant: for example 1 absent or generic, 2 below par, 3 competent and table-stakes, 4 strong and distinctive, 5 sets the bar. Adapt the wording to each criterion and to the set, with observable anchors where possible (a threshold, a count, a named capability). Generic anchors left unadapted produce scores nobody can reproduce. Allow "not assessable" as a rating; do not force a number where evidence is absent.

**Weights are value judgments.** State and justify them before looking at composites, name who set them, and write them down as choices ("we weight reliability highest because an outage costs us X"). Weights guide emphasis; they are not discoveries. A weight should reflect both how much a criterion matters and how far the options actually differ on it: a very important criterion on which all options score alike should carry little weight in the choice.

**Hard requirements gate.** A candidate that fails a hard requirement is out or flagged, whatever its total. A composite never hides a failed gate or a failed criterion. Keep gates outside the formula; averaging a veto away is the commonest scoring error.

**Tension poles stay separate.** When the decision is a trade-off, score and show both poles independently (two columns, or a 2 by 2). Averaging them destroys the information on whether an option achieves both or is merely an uncalibrated compromise. Say who else occupies the target quadrant; it is often the most important finding.

**No unearned composite.** Add a total only if the components and gates are shown beside it and the reader benefits from the shortcut. In competitive reports the default is no blended total column.

**Calibration pass.** Do not score each candidate alone. Before locking scores, compare them criterion by criterion across the set and check that a given level means the same standard for each candidate. Correct the outliers. If several people score, each scores alone first, then record evidence and uncertainty, study systematic disagreement, and resolve by documented reasoning, not by forced averages. Agreement among scorers shows consistency, not truth.

**Bias controls.** Name the ones that apply and what you did:

- Polish bias: a good-looking site or award-winning showpiece is not operational maturity or commercial credibility. Cross-check against client lists, directories, and independent reviews before scoring credibility.
- Recency bias: separate new features from production-proven stability.
- Survivorship bias: see section 2.
- Self-assessment leniency: the client's own row is scored by the same rubric and evidence as the others.
- Automation bias when a model assisted: predeclare criteria, require a written reason and an uncertainty note for each score, give a challenger who did not originate the idea the job of arguing the other side, and keep a "no decision yet" option.
- Contrarian evidence: look for downside and disconfirming evidence on purpose and include it.
- Group convergence: ask each assessor for an independent view before discussion, because groups drift to the loudest or most senior voice.

## 5. Weighted scoring and its pitfalls

Official multi-criteria guidance (UK government manual) lays out eight steps: set the context; list the options; list the criteria; score each option on each criterion; weight the criteria; combine; examine the result; test sensitivity. Skipping the last two is the usual failure.

| Pitfall | Effect | Defence |
|---|---|---|
| Weights set after seeing scores | The winner is chosen first and the weights reverse-engineered | Fix and record weights before scoring; changes after need a stated reason |
| Correlated or overlapping criteria | One factor counted twice, tilting the result | Merge them, or split the weight |
| Compensation hides a veto | A fatal weakness is outweighed by strengths elsewhere | Use pass/fail gates outside the formula |
| Missing data scored as zero or average | Unknown becomes a verdict | Mark "not assessable"; show results with and without it |
| Ordinal scores treated as measurements | A 4 is not twice a 2; totals imply false precision | Present as ordinal; avoid more decimals than the scale supports |
| False precision in totals | A gap of a few points reads as a clear win | Give a plausible low and high; say when the leader's margin is within judgment noise |
| Scale and unit differences | One criterion dominates by range | Normalize scores to a common scale and record the method |
| Rank reversal when an option is added (pairwise-comparison methods) | Order of A and B flips because C joined | Prefer direct scoring against anchors; note the risk if pairwise ratios are used |
| One weight set only | Order may be an artefact | Test at least one alternative weight set (equal weights, another stakeholder's) |

**Sensitivity.** Show the ranking under the stated weights and under at least one alternative. If the order changes, say the ranking depends on contestable weights, name the switching point where the leader changes, and do not present a winner as obvious. Check the effect of changing the least certain scores too. A range is not a confidence interval.

**Dominance check first.** If one option is at least as good as another on every criterion and better on one, set the dominated option aside before weighting (and record that you did, per section 2); it needs no weights.

**Use of the method.** Scoring structures a judgment; it does not replace one. Show the matrix to the decision-maker next to the prose reason for the choice, and state where the recommendation departs from the top-scoring option and why.

## 6. Options, including doing nothing

For each option the reader can choose:

1. What it is, in one sentence, without selling it.
2. What it gives and what it costs: money, time, risk, lock-in, effort, what it forecloses.
3. Evidence behind those claims, with status (proven, asserted, unknown).
4. Under what conditions it would be the right choice.

**Doing nothing is two different options.**

| Baseline | Meaning | Use |
|---|---|---|
| Business as usual | Current arrangements continue, with their running costs, rising demand, and risks | The benchmark every other option is measured against |
| Do minimum | The cheapest or smallest change that meets the objective | A check on whether the larger options earn their extra cost |

Doing nothing is rarely free: describe what continues to cost money, fail, or accumulate risk. Include these baselines when the notes describe them; do not assume a current arrangement or a fallback exists, and never invent one. If the notes say nothing about the status quo, say the notes give no baseline.

**Build real alternatives.** Offer a few options that differ in kind, not a favoured choice flanked by two implausible ones. A fixed set built to steer is a known abuse of the option list; readers who notice it stop trusting the rest. If only one option is viable, say why the others were rejected.

Put options before detailed solutions: let the decision-maker choose a path before you specify one in depth.

**Option comparison table**, for three or more options across several criteria: options as columns, criteria as rows, the stated requirement in a first column, and a short interpretation below. Keep it to about five columns; split otherwise.

**Strength tags** are acceptable on candidate ideas (for example: strong, worth exploring, speculative) if the criteria for each tag are stated. Close the section by saying which option to pursue first and why.

## 7. Cost, benefit, and value

Applies when money, time, or benefit is the deciding axis. Public-sector appraisal guidance (UK Treasury, official) sets rules that work for any comparison of this kind.

1. Compare every option on the same horizon, in the same price basis (real or nominal, stated), and with the same discounting where costs and benefits fall in different years. State the discount rate and the horizon. When options are quoted on recurring daily or monthly rates over a stated contract term or across different billing windows and the reader must compare totals on one horizon, you may show a clearly labelled scaled equivalent (for example `rate x 365` or `rate x 12` labelled as an annualized estimate assuming the quoted rate and volume hold). Never turn a short measurement window or pilot sample into an unlabelled annual projection, and never extrapolate to an unasked multi-year total when comparable totals already appear in the notes.
2. Separate what can be valued in money, what can be quantified but not valued, and what is qualitative. Do not drop the last two because they cannot be added in.
3. **Correct optimism explicitly.** Early cost, duration, and benefit estimates are biased toward the good side. Raise cost and time estimates and lower benefit estimates by a stated allowance, shown separately from the base figure, and shrink the allowance as design and evidence mature.
4. Report more than one measure: net present value, benefit-cost ratio, and cost per unit of outcome where benefits cannot be valued. Never decide on one number. A ratio below one can still be worth doing when large benefits are unvalued, and a high ratio can rest on one fragile assumption.
5. Compare options only on measures for the same objective; a ratio across different objectives is meaningless.
6. Show sensitivity: which assumption changes the ranking, at what value, and the downside case.
7. Give the summary in one table: option, costs, benefits, net result, main risk, and what is not valued.

For non-public decisions the same steps hold with payback, net present value, or return on investment: define the measure, state the rate and horizon, and test the assumption that matters most. A decision based on a single point estimate is a hunch with arithmetic attached.

## 8. Risks and risk registers

A risk section earns its place only if it changes the decision or the plan.

**Register fields:** risk statement (cause, event, effect, in one sentence); likelihood; impact; owner; response (avoid, reduce, transfer, accept) with the action; early-warning sign or trigger; status and review date. The government appraisal guidance requires likelihood, impact, and owner at minimum.

**Link to the recommendation.** For each material risk, say what it does to the recommendation or the plan: no change, a changed option, a condition, a contingency. Name the risks the author accepts.

**Define scales before rating.** "High" must mean something fixed: a probability band and a cost or time band. Without definitions two raters of the same risk disagree and the matrix looks more exact than it is.

**Cautions on the colour grid (risk matrix).** Research on risk matrices (an influential 2008 analysis and later tests) finds that they have poor resolution (many different risks share one cell), that inputs and outputs are ambiguous, and that they can rank a smaller quantified risk above a larger one, especially when likelihood and severity move in opposite directions. A review of standards also lists subjective scales, rater variation, and inability to add risks up. Use the matrix to inform a discussion, not to drive the decision; give numbers (probability band, money or days) where they exist and list the top few risks in prose.

**Risks to the recommendation versus risks to delivery.** Keep them apart: the first can change the choice; the second goes into the plan.

## 9. The recommendation

**Form.** Action, expected impact, effort or cost, and where known the owner and date, in active voice. "Reduce checkout steps from five to three; expected to lift completion (no baseline figure available; measure first); about two engineer-weeks." Impact stated qualitatively when no number exists. Illustrative numbers must carry a visible label saying they are illustrative.

**Phrase it as an answerable ask.** The decision-maker should be able to reply "agreed" or "not agreed". "That we proceed with option B, subject to condition X" is answerable; "that we discuss next steps" is not.

**Whose recommendation.** A recommendation is the author's judgment. If the notes name one, write it. If they do not, do not present a choice as the author's, and do not stop at "this decision remains open" with no next step either. Open directly in reader language with that the decision remains open, each option's headline cost, and the missing evidence blocking the choice, without narrating "the notes" in sentence one unless the source is in doubt. Keep two parts strictly distinct: (a) the **unsettled choice** — do not pick an option, never write "we/I recommend", "we/I propose", "we/I advise", head anything "Recommendation", or ask to "approve X", and never contradict "the decision remains open" by sliding in a veiled preference when deciding facts are still missing (note which way comparable evidence leans only when measured criteria already separate the options; otherwise state plainly that neither option is settled); and (b) a **concrete decision-unblocking process step** from the notes — such as running the missing survey, inspection, or test — framed neutrally as a next step subject to the decision-maker's sign-off, followed by a decision rule built from the notes' own options, thresholds, and deadlines (what evidence settles it, what to do if it passes, and what to do if it fails or cannot be had by the deadline). The question to the author goes in the reply as `[ASK AUTHOR: recommendation ...]` naming those options so the author can choose in one line; no marker goes in the document. A request for "our recommendation" does not turn a gap in the notes into permission to decide for the author.

**Quality tests** (from audit and evaluation standards, official): the recommendation follows from a stated finding; it addresses the cause, not only the symptom; it is specific enough to act on; it can be done at reasonable cost; it has a measure of success; it names who has the authority to do it. In an evaluation, each recommendation is tied to its findings and to a named group, and the set is prioritized.

**Priority and timing labels.** When several recommendations exist, tag each as do now, do by a stated date or milestone, or good practice, and tie the date to what it protects. Rank by expected impact against effort. If you score, say that scores are your judgment (impact, confidence in that impact, effort), keep them ordinal, and apply real constraints (runway, team size, dependencies) before the order is final. List what was ranked low and why, so the cut is visible.

**What would change it.** State the evidence, threshold, or event that would reverse or modify the recommendation ("If the pilot shows uptime below 99.5%, choose A") when the notes or the author give one. In analytic products, these are called indicators: the signs that would show the judgment is wrong. Do not invent a new gate, test or deadline for a recommendation the author stated unconditionally; name the risk the author accepts. This turns hedging into something the reader can monitor.

**Conditional form.** "Choose A unless X; if X, choose B" with X observable and dated. A recommendation that holds only under an assumption states the assumption beside it.

**Analysis is not advice.** Where the product is an assessment (research, intelligence-style, evaluation of a market), it may stop at implications and leave the choice to the customer; add a recommendation only when the brief asks for one.

**Audit against the brief.** Before delivery, test each recommendation against what must not be traded away. If adopting a rival's practice would erode the client's identity or a principle, revise it or flag the trade-off for the decision-maker. If a shift in identity is warranted, say so openly and state the trade-offs and mitigations.

**Dependencies and risks.** For each recommendation, what it depends on, what could go wrong, and what the effect on the recommendation would be. A risk list that does not say what it changes is decoration.

**Disconfirming and downside evidence** belongs in the body, near the claim it complicates, not in a footnote.

**Falsifiability before sending.** Ask whether the reader, with their own access, could prove this wrong within a minute. Volunteer the limits (sample size, ratio, configuration, date) yourself. If the reader rightly challenges a finding, concede the substance plainly once and move on; do not stack retractions.

**Decisions or alignment questions.** For a team review, end with the decisions the group needs to make, not with admiration for the analysis.

## 10. Quick checks

- Each metric has the same definition, window, and baseline across candidates.
- Weights and criteria were declared before the composite was seen; sensitivity is shown and one alternative weight set was tried.
- No failed hard requirement is hidden by a total; no criterion is counted twice.
- Both poles of a trade-off are visible.
- Every key claim says proven, asserted, or unknown; unknown is not shown as no.
- Each matrix row has a sentence of interpretation.
- Estimates, forecasts, and scenarios are labeled as such; no scenario carries a probability without a model.
- The options differ in kind; business as usual (and, where relevant, a do-minimum) is benchmarked when the notes describe it.
- Costs and benefits are on one horizon and price basis; optimism is adjusted; no single metric decides.
- Each material risk says what it changes.
- The recommendation has action, impact (qualitative if unmeasured), effort, a yes-or-no ask, and a reversal condition.
- The set is justified.
