Load when: writing a research or analysis report, market report, competitive report, white paper, or investor materials.

# Report types: research, market, competitive, white paper, investors

Cards for these types are in [report types](report-types.md). Scoring and recommendations are in [comparisons and recommendations](comparisons-and-recommendations.md); the ledger and confidence wording are in [evidence and uncertainty](evidence-and-uncertainty.md).

## Contents

- Research or analysis report
- Market report
- Competitive report
- White paper
- Investor materials

## Research or analysis report

**Reader's job:** understand, then act or direct further work.

**Spine:**

1. Executive summary (see the decisions file).
2. Question and scope: the decision or question this serves, and what is out of scope.
3. Method and limits: sources, period, definitions, data you did not have. Short in the body, detailed in the appendix.
4. Findings: usually three to five, each as a claim, its evidence with baseline, and a "so what" for this reader. Organize by the question being answered, not by the order discovered.
5. Comparison or analysis section, if the report compares things (load the comparisons file).
6. Implications and recommendations. Keep analysis (what the evidence means) apart from advice (what to do); intelligence-style products stop at implications and leave the action to the customer.
7. Confidence and gaps: where sources conflict, where coverage is thin, what would resolve it.
8. Appendix: full source list with dates, raw data, calculations, glossary if needed.

**Finding first, not pain first.** Open with the discovery, not with a tour of the problem. Background answers one question: why should this reader care now?

**Finding quality test.** Strip a finding of the research behind it. If it still stands, the report did not need the research for it. If the opposite of a finding is absurd, it is a platitude. Findings that survive both are the report.

**Analytic standards to check against.** The US intelligence community's directive on analytic standards (official, 2015, still the reference) lists nine tests that carry over to any analysis report:

1. Sources are described with their quality and limits.
2. Uncertainty is expressed, and its causes stated.
3. Information, assumptions, and judgments are kept distinct.
4. Alternative explanations are analyzed.
5. The reader's needs and the implications are addressed.
6. The argument is logical and the main message comes first.
7. Changes from, or consistency with, earlier judgments are explained.
8. Judgments are accurate: precise enough to be proved wrong later, not hedged into emptiness.
9. Visuals add clarity and meet the same standards for sources and uncertainty.

The wording of likelihood and confidence is in the evidence file.

**Competing explanations.** When several hypotheses fit, list them, then judge by evidence that disconfirms rather than confirms: tabulate each item of evidence against each hypothesis, note which items discriminate between them, try to knock hypotheses out, and test how the conclusion changes if a key item is wrong (the method known as analysis of competing hypotheses, from a CIA analyst's handbook). Report the surviving hypothesis, the runner-up, and what would flip the ranking.

**Writing about numbers (UK Analysis Function guidance, official).** Plain words; sentences of about 25 words or fewer; one idea per paragraph with the point in its first sentence, so a skimmer gets the story from first sentences; most important content first; each number with context or comparison; limits stated openly; headings that say something.

**Depth through perspectives.** For an unfamiliar or many-sided topic, look at it from several stakeholder angles (for instance performance, reliability and security, operators, cost and governance), but pick the angles the topic needs, not a fixed number. Include one generalist angle that covers the basic facts so fundamentals are not crowded out. When angles disagree, the synthesis should integrate them rather than list what each said. Decompose the question into three to five concrete sub-questions before searching and structure the findings around them.

**Experimental reproducibility checks.** For empirical and benchmark reports, report four details from the material where applicable:

- **Variability factor:** state what error bars, intervals, or variance figures capture (random seeds, cross-validation splits, bootstrap resamples, or sample subpopulations) along with the run count.
- **Budget parity:** state the hyperparameter search and compute budget for each compared method, and flag any baseline given less tuning, fewer runs, or weaker hardware than the proposed method.
- **Split leakage:** check whether preprocessing, normalization, feature selection, duplicate records, or temporal overlap leak evaluation data into training or tuning, and note any exposure plainly.
- **Dedicated limitations:** preserve a standalone Limitations section when the venue, committee, or reader expects one, naming scope boundaries, failure modes, and assumptions that do not transfer.

**Density:** habit is roughly 1,500 to 6,000 words depending on whether it is a brief, competitive report, or white paper. Length follows the number of findings that matter, not the other way round.

**Traps:** a catalog of facts with no thesis; findings without "so what"; background longer than findings; predictions with no basis; numbers without comparison; a method section that hides what data was missing; assumptions the conclusion depends on left unstated.

## Market report

**Reader's job:** size or characterize a market and know how far to trust the numbers.

Everything in the research spine applies, plus these specifics.

**Front matter** (habit from market-research report guides): subject and scope, as-of date, the sponsor or any conflict, what the report is not (not investment advice), and the confidence in its key numbers. A release check before it goes out: every figure traces to a ledger line, estimates are labelled, definitions match across sections, the totals add up.

**Spine:** summary; scope and definitions; evidence and method; market size; demand evidence (what buyers actually do); dynamics (drivers, regulation, technology; a list of external factors is a prompt, not evidence); competitive landscape; forecast and scenarios; risks and what would change the view; limitations; appendix.

- **Fix the measurement contract first.** What counts and what does not, who buys and pays, geography, period or as-of date, measure (stock or flow, gross or net), currency and base year (nominal or real), classification version, denominator. Estimates that do not share a contract are not comparable; say so when you put them side by side.
- **Size from two directions or more.** Top-down from a published aggregate and bottom-up from customers times addressable fraction times quantity times price, and reconcile the gap. Practitioner guidance adds a channel-based or competitor-revenue-based route as a third check. When methods disagree by about three times or more, an assumption is broken: find it rather than average. Report a range, name the one assumption that moves the result most, and write down each logic leap. Treat the total addressable, serviceable, and obtainable figures as scenarios under stated assumptions, not facts about the world and never a guaranteed share.
- **Rank the evidence by closeness to buyer behaviour:** the company's own first-party data, then observed purchasing or usage, then proxies, then third-party reports, then expert opinion, then weak proxies. A higher-ranked source wins a conflict; say when you used a lower one.
- **Guard against double counting.** Typical sources: manufacturer plus distributor revenue; parent plus subsidiary; bundle plus components; installed base plus new transactions; overlapping filters applied one after another. Use mutually exclusive segments, one denominator, and show an unallocated residual rather than forcing the total.
- **Label every figure** as reported fact, estimate, calculation, forecast, opinion, or recommendation, and keep the ledger described in [evidence and uncertainty](evidence-and-uncertainty.md).
- **A figure is not true because a paid report prints it.** Cite the original producer where possible, note when several outlets repeat one origin, and do not count mirrors as independent confirmation.
- **Growth rates:** show start value, end value, and number of periods for any compound rate; it hides volatility and breaks and is undefined from a zero or negative start. Do not mix nominal and real values in one total.
- **Stocks and flows:** an installed base, headcount, or capacity is a stock; revenue and shipments are flows. Converting one to the other needs a stated turnover, utilization, or replacement-cycle assumption.
- **Forecasts:** build paths from named drivers, separate history from forecast visually, give a downside and an upside, and do not attach probabilities to scenarios without a model that produces them.

**Traps:** one big number with no definition; a market "size" that is a vendor's headline; CAGR with no endpoints; confident forecasts from a single source; a total market figure used as a revenue promise.

## Competitive report

**Reader's job:** decide who to treat as the real rivals, how to differentiate, and where to stand.

The report settles three things: who the rivals are, on what grounds we meet them, and which position we can hold. A section that moves none of them forward is cut.

**Before assembling:** lock the brief. What is the client's differentiator, who do they sell to, which two tensions define their target position (for example memorability versus credibility, or developer ergonomics versus strict enterprise controls), and what must not be traded away. Scoring against no brief drifts. Finish each competitor profile before assembling; partial profiles undermine every map built on them.

**Spine:**

1. Executive summary: three to five takeaways. Where the client is strong, where exposed, who sits in the target position, top two or three moves. No method here.
2. Landscape and category framing: define the category, then a map on two axes that matter, placing every profiled competitor and the client so crowding is visible. Follow it with one or two sentences interpreting it.
3. Tiers: direct, adjacent, aspirational. A rival is direct only when close on positioning, specialization, size, and market together. One short paragraph per tier.
4. Benchmark matrix: competitors by criteria, grouped by tier, with an honest row for the client. Show both poles of any tension as separate columns. No blended total column. Call out where the client leads and trails.
5. Deep dives on three to five rivals chosen for what they teach, not for rank: the best example of the target position, a cautionary case that holds only one pole, the competent but forgettable archetype, and any direct threat. For each: what they do, what to learn, what to avoid.
6. White space and threats: argue the ownable position from the map and matrix, and check that it is really open. Threats include rivals closing gaps, substitutes (in-house, generalists, automated tools), category shifts, and the client's own exposure.
7. Recommendations, sequenced by impact against effort, each audited against the brief: does copying this practice erode what the client is?
8. Appendix: criteria, weights and rubric anchors, the scoped set and tiers, per-competitor sources, which claims are proven and which only asserted.

**Close with decisions, not admiration.** Questions that help a team align: Is the target position still open or is a rival moving in? Which direct rival is the sharpest threat in the next planning horizon, and what is the counter? Does the identity balance still hold? Which trailing criterion is worth closing and which to concede on purpose? What single move widens distinctiveness most without costing credibility?

**Habits:** use a decision-relevant shortlist instead of a census, and justify inclusions and exclusions; a skewed shortlist can make the client look unbeatable or doomed. Look past the well-marketed names for strong low-profile players. When arguing a rival's limits, also inspect what they advertise as their strength; the strength often hides the deeper limit. Typical length is roughly 1,500 to 3,000 words plus appendix.

**Table stakes versus differentiators:** list each claimed feature and ask whether every comparable rival also has it. If so it is table stakes and is mentioned in passing, not listed as a strength. Each remaining differentiator says how this one differs, not "we also have it", and a differentiator for the client needs customer, win and loss, or review evidence, otherwise it is a hypothesis.

**Traps:** methodology first; scores without the tension map; a matrix with a blended total; deep dives chosen by ranking; recommendations that ignore the brief; brochure language adopted as fact.

## White paper

**Reader's job:** be persuaded, by evidence, that a problem is real and a stated approach deals with it. Originally a government report, the white paper became an authoritative advocacy document aimed at people outside the author's organisation, often readers the author cannot name in advance. Evidence on the form is thin: one university writing guide and general practice (practitioner sources), so the structure below is a convention.

**Spine (habit):**

1. The reader's problem, with its size or cost, in the reader's words. Lead with the problem, not the author's product: "how to choose a payment processor" over "introducing our payment product".
2. Background and what is already tried, with sources.
3. The argued approach or position: how it works and why it addresses the problem. Evidence: data, case, or comparison with alternatives, including the strongest objection.
4. Limits and when the approach does not fit.
5. Call to action: one clear next step.

**Length:** roughly six to twelve pages is the usual range; no standard exists. Length follows the argument.

**Rules**

- Name the claim in the first page and prove it in the rest.
- Claims without a source are marked as the author's view or cut.
- Keep the vendor's name and pitch out of the argument pages; a short "about" at the end is enough.
- Treat it as a long-form report in plain tone, not a brochure; it must survive a sceptical expert reading it.

**Traps:** a brochure in report clothing; "thought leadership" with no evidence; the reader's problem arrives on page four; unfair comparisons with alternatives.

## Investor materials

Covers pitch deck, one-pager, investor memo, periodic investor update, accelerator or grant application answers, and the model excerpts that support them. This is writing support, not investment, legal, or financial advice.

Investor, customer or partner outreach messages (cold emails, pitches, sales follow-ups) are out of scope for all of the writing skills here; this section covers the materials, not the message that asks for a meeting.

**Golden rule: the materials must agree with each other.** Before drafting any piece, create or confirm one list of canonical facts: traction figures, pricing and the revenue assumptions behind it, how much is being raised and in what form, where the money goes, who is on the team and in what role, milestones and dates. If drafts or assets disagree, stop and resolve it before writing more. Check every number in every asset against that list before sending.

**Workflow:** list canonical facts; list missing assumptions and log them as questions for the author in the reply; choose the asset; draft with the logic visible, stating each missing assumption plainly in the asset ("The notes give no churn figure for the downside case.") or leaving the claim out; cross-check every number.

**Default deck sequence** (a sensible order, not a rule; shorten only on purpose, never by burying the ask): company and wedge, problem, solution, product or demo, market, business model, traction, team, competition and differentiation, the ask, use of funds and milestones, appendix.

**One-pager or memo:** open with one plain sentence on what the company does; say why now; put traction and proof early; make the ask precise; keep every claim easy to verify.

**Periodic investor update:** headline result and one-line state; key metrics against last period and plan with the same definitions each time; what went well and what did not, honestly; asks (introductions, hires, decisions); next-period commitments to be judged against later.

**Financial model excerpts:** show assumptions in plain view; layer revenue logic step by step; link spending to milestones; give bear, base, and bull cases where the decision depends on fragile assumptions, with sensitivity on those assumptions; do not attach probabilities to cases.

**Application answers:** answer the exact question asked; lead with traction, insight, and team advantage; no puffery; keep internal metrics identical to the deck and model.

**Red flags to fix before sending:** claims nobody can verify; market sizing with unstated assumptions; titles or roles that differ between assets; use-of-funds or revenue layers that do not sum exactly; certainty over fragile assumptions; figures without as-of dates. Label market-size and traction figures with their as-of date and verify current figures before anything goes outside.

**Pre-send gate:** every number matches the canonical list; sums are exact; assumptions are visible; the story is clear without hype; the piece could be defended line by line in a meeting.
