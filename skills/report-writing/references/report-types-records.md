Load when: writing a status or progress report, incident report or post-mortem, lessons-learned entry, audit report, evaluation report, final report, or annual report.

# Report types: records of work, incidents, assurance, and the year

Cards for these types are in [report types](report-types.md). Recommendation form is in [comparisons and recommendations](comparisons-and-recommendations.md).

## Contents

- Status or progress report
- Incident report and post-mortem
- Lessons-learned entry
- Audit or diagnostic report
- Evaluation report
- Final report
- Annual report

## Status or progress report

**Reader's job:** know whether to worry and what is needed from them.

**Spine:**

1. Overall state in one line: health, the milestone reached, the biggest blocker or decision needed (or "none"), and what happens next, with the definition of the state words used (what "at risk" means here). If this line cannot be written, the situation is not yet understood. Pair each status word with a trend (improving, stable, declining); green means on track, not hopeful.
2. What changed since the last report, ahead of anything that did not.
3. Progress against plan: milestones with planned and actual or forecast dates; metrics with the target and baseline.
4. Risks and blockers, each with the effect on the plan, the owner, and the date by which a decision or action is needed.
5. Asks: each decision as a specific question with its options, the impact of each, a recommended option when the author has one, who decides, the date, and what happens if the date slips. If none are needed, say "No decisions needed this period."
6. Next period: the few things that will happen, not everything planned.

**Status words.** Tie each to the likelihood of delivery, not to feeling. The UK government's project-assurance scale is a good model (official):

| Rating | Meaning |
|---|---|
| Green | Delivery on time, cost, and quality is highly likely; nothing material threatens it |
| Amber/green | Delivery is probable, but issues need constant attention to keep it so |
| Amber | Delivery is feasible, but significant issues exist and are not yet resolved |
| Amber/red | Delivery is in doubt, with major issues and no clear way to resolve |
| Red | Delivery looks unachievable unless the baseline or scope is reset |

The rating is a judgment, not a score from a formula; give the reason beside it. Assess the project as it stands, before assuming the recommendations will be taken. Rate separate dimensions (time, cost, benefits, scope, risk) when they differ, so one colour does not hide a split. In a periodic report keep the same scale every time.

**Reporting by exception (PRINCE2 highlight report, practitioner wiki, widely used).** About a page for the board per period. Status against agreed tolerances for six variables (time, cost, quality, scope, benefits, risk); work completed and work starting stated as outputs, not tasks; change requests; the key risks and issues; a forecast. Only a breach of tolerance or a decision need pulls the reader in.

**Recommendations in an assurance review** carry a priority and a date: critical (do now), essential (do by a stated milestone), recommended (good practice). Tie each to the milestone it protects.

**Short update (under about 500 words):** skip unused spine sections. Open in two or three lines with overall health, headline totals or budget variance, and the concrete next action, without repeating context below.

**Voice:** terse and factual. Prefer a short table to paragraphs for dates and owners. Do not list activity ("held meetings, reviewed items") in place of outcomes.

**Habits:** keep the same layout every period so the reader scans to what moved; mark each status with a word, never color alone; report a slip when you know about it, with its cause and recovery plan; keep hard failures separate from hunches.

**Traps:** all-green status over a late milestone (a "watermelon": green outside, red inside); effort reported instead of results; unexplained changes in the plan baseline; asks buried in the last paragraph; a rating nobody can trace to evidence.

## Incident report and post-mortem

This is the blameless document written for the team. A public blog post that tells the incident's story is `post-writing`.

**Reader's job:** learn what in the system allowed this, and agree on changes.

**When to write one.** Fix the triggers in advance so the decision is not argued each time. Typical triggers in site-reliability practice (habit from a large operator): user-visible downtime beyond a set threshold; data loss; an on-call engineer had to intervene; time to resolve above a threshold; a monitoring failure. Anyone may also request one.

**Spine:**

1. Summary: what happened, impact (who, how many, how long, cost), and the main cause in plain terms, in a few sentences.
2. Impact: measured, with source. Separate what was measured from what is estimated.
3. Timeline: timestamped events (one time zone, state it) with the information available at each point. Decisions are judged against what was known then. Times and durations are the author's; compute a duration only from given timestamps and show the arithmetic. Carry every value in the notes into the document (a config value and the value it should have had, a timeout, a threshold, a policy interval), because the cause is often one number.
4. Detection, response, recovery: how it was noticed, who did what, what restored service.
5. Trigger and systemic causes: separate the **trigger** (the immediate event, deployment, or input that exposed the fault) from the **systemic causes** (the latent conditions in code, schemas, environment parity, monitoring, escalation, or runbooks that let that trigger become an outage). Use why-questions until you reach conditions a system change can fix, typically three to five levels. A single chain can miss contributing factors; for a multi-factor event follow each branch. Each causal link has evidence (log, metric, measurement), or is marked as probable.
6. What went well and where luck helped. Luck is a finding too.
7. Action items: each tied to a verified systemic cause and specific enough to check (name the exact service, schema, threshold, runbook, or alert; reject vague actions like "be more careful", "remind the team", or "improve monitoring"). Record follow-ups as concrete `Action | Type | Owner | Tracking` rows, where `Type` marks whether the change is preventive, detective, or mitigative, `Owner` names the assignee, and `Tracking` records the issue or ticket link (plus target date or priority when the notes provide them). Prefer changes to systems and automated checks over retraining or reminders. Tracked as work items in the team's tracker, not only in the document. If the author gave no owner, date, or tracking reference, put "to be assigned" and "not set" in the document and put the question in the reply and `open-questions.md`; never invent an owner, ticket, or deadline, and never leave a marker in the document.
8. Open questions and what is not known; whether it could recur and where else the same flaw exists (a check of the backlog and sister systems).

**Quality bar (from review checklists in site-reliability practice):** key data collected and kept; impact complete; cause investigated deeply enough; action plan and priorities appropriate; outcome shared with the people it affects. A document that no one reviewed has the same effect as no document.

**Timing and ownership.** Write while memory is fresh: a draft within a day or two, publication within roughly a week (habit; one vendor template says within one to two days of resolution). One named owner for the document and one for each action.

**Context for outsiders.** Define terms and abbreviations on first use. Summarize long logs and link the raw data instead of pasting it. State impact numbers consistently (the same figure each time, with its unit).

**Customer-facing version.** Answer three questions: why it happened, whether it could have been worse, and what stops it recurring. Keep the apology short and the mechanism specific.

**Short incident (a page or less):** fold the spine into a summary paragraph that carries impact and main cause, one timeline, a causes section separating trigger from systemic causes, and a compact `Action | Type | Owner | Tracking` follow-up table. Say each fact once: impact figures are not repeated under a second Impact heading, a timeline entry is not retold in the causes, and an unknown (for example why an alert was slow) is stated once where it matters and then only pointed to by the follow-up that investigates it. Where every action lacks an owner or tracker, note once above the table that owners and tracking are not yet set (or keep short `to be assigned` / `not set` cells without verbose repetition in prose).

**Blameless is a method, not a tone.** People are not the cause; the conditions in which a reasonable person acted that way are. Name roles and systems, not culprits, unless the people consented. Never stop at "human error", "carelessness", or "operator did not follow the procedure" as a root cause: separate the human-triggered event (the trigger) from the latent system gaps (the systemic causes) that allowed, encouraged, or failed to catch it. A root cause that restates the problem or whose only fix is "be more careful" or "remind the team" is still a symptom. Avoid emotive or dramatic wording; it makes people stop reporting.

**When the source notes blame a person,** keep the observable event (what was done, on what information, under what conditions) and drop the verdict ("X messed up", "careless"). Use the role, not the name, unless the person consented. Say in the change note that this was done.

**Separate confirmed, probable, and to fix.** Facts before opinions; cite the logs, frames, thresholds, or measurements. Do not infer actor or motive from the observable change; report the observable source. If a past event has no recoverable cause, say so.

**Voice:** calm, concrete, past tense for what happened and present for what we will change.

**Traps:** a timeline narrated with hindsight; a single root cause for a multi-factor event; action items with no owner, priority or verification; a long apology with no mechanism; copying a template for a trivial event; missing context that only the authors have; vague verbs ("improve", "be more careful").

## Lessons-learned entry

A reusable record after hard or surprising work, not a diary line.

- Title names the pattern, not the event: "Config inheritance does not mean behavior inheritance across sessions", not "Fixed bug in payment module".
- Four to eight sentences: what happened in one sentence; the root cause (why-questions down to the mechanism); the class of problem it belongs to; the rule, phrased as "Next time I see this signal, I will take this action"; and the signal itself, specific enough to recognize.
- Before writing, search existing entries for the same root cause. Same cause, new symptom: add the symptom to the existing entry. New cause: new entry.
- Write one after debugging, rework, rollback, or a non-obvious decision. Skip trivial fixes. If the transferable sentence cannot be written, the pattern has not been extracted yet.
- Redact secrets and personal data before sharing.

**Project-level lessons report (practitioner guidance for formal projects):** start with the risks and problems nobody anticipated; compare estimated against actual effort and duration; assess whether each management control (planning, reporting, change control, quality checks) did its job; record what was done about the lessons, not only what was learned. It works only where blame is not the response; a team that fears blame hides the lessons. Collect lessons through the work, not only at the end. A lesson from one case needs the limits of its generalization stated.

## Audit or diagnostic report

When the report checks something against a standard and finds problems. Public-sector audit standards (US government auditing standards, official) set the bar: accurate, objective, complete, convincing, clear, concise, and timely.

- Lead with what is broken and the verdict, not with what works. Split what is confirmed, what probably caused it, and what must be fixed. Keep it short.
- Contents: objectives, scope, and method (so the reader can judge what was and was not tested); results (findings, conclusions, recommendations); the audited party's response to the findings; and a note when sensitive material was left out and why.
- Findings table: location, evidence (quoted or measured), the issue, why it matters, confidence, action. Highest confidence first. Say how many findings there are by group. Audit practice commonly states each finding as criterion (the standard), condition (what was found), cause, and effect; use these four when the audit is formal (habit, not checked against the standard's text today).
- Put limitations next to the finding they limit, not in a distant method section. Relate any count to the population it was drawn from ("4 of 25 files sampled from 300"); if the sample cannot be generalized, say the conclusion does not extend.
- A conclusion is an inference from findings, not a summary of them. Mark the inference.
- "Could not check X" is different from "X is broken." Do not call the audit complete if a required source failed to load; say what was not examined.
- If nothing is found, state the scope and assumptions and give a one-line verdict that the surface is clean.
- Recommendations follow from findings, address the cause, and are specific, feasible, measurable, and addressed to the party with the authority to act (see the comparisons file).
- Close with a clear verdict (pass or fail, or the needed fix).

**Traps:** adjectives that judge people; a finding without a baseline for "wrong"; recommendations that treat symptoms; a clean verdict where scope was partial.

## Evaluation report

For what a programme or intervention achieved and why. Quality standards of the UN evaluation system (official, 2017 adaptation) set the structure.

1. Executive summary: no information absent from the full report.
2. Object, context, purpose, objectives, scope, intended users.
3. Method: criteria, questions, data sources, sample, limits, ethics.
4. Findings: respond directly to the evaluation questions and criteria, backed by evidence, positive and negative alike, with benchmarks or comparisons, causal factors (why results came about), unintended effects, and a statement of what the data could not show.
5. Conclusions: judgments that follow from findings; no new evidence appears.
6. Lessons beyond the case; recommendations.
7. Annexes: terms of reference, instruments, list of sources, evidence tables.

**Recommendations** derive from findings and conclusions, are actionable, are addressed to named groups, are prioritized, and reflect consultation with those affected.

**Criteria.** The OECD criteria for development evaluation (2019) are relevance, coherence, effectiveness, efficiency, impact, and sustainability. The OECD says to choose the criteria and questions that fit the purpose, not to apply all of them mechanically; state which were used and why others were set aside.

**Traps:** only the good news; recommendations to "all stakeholders"; method with no limits; conclusions that introduce evidence not in the findings; findings by criterion that never answer the commissioning question.

## Final report

For the end of a project, grant, or programme. The aim is to confirm delivery, measure results against commitments, and carry the lessons on. A widely used project-method guide (practitioner wiki) lists the contents:

1. Summary assessment in the manager's own words.
2. Business-case review: the benefits expected against the benefits realized or still to come, and return where it applies.
3. Performance against the plan across the six variables (time, cost, quality, scope, benefits, risk), with the reason for each variance.
4. Team performance and collaboration (where the reader needs it).
5. Product status: completion, quality checks, acceptance by the customer, handover for operation and maintenance.
6. Lessons.
7. Open issues and risks passed to the owner.

Funders and programmes often prescribe a template: use theirs and answer each of their questions first. Agree the format with the board or funder early; a short presentation of it helps. Build it from existing records rather than from memory. State deviations from the original commitments with their reasons. Benefits that cannot yet be measured are shown as expected, with who will measure them and when.

**Traps:** restating the plan as results; benefits claimed with no measure; omitting what was not delivered; no owner for the open issues.

## Annual report

The content is set mostly by regime, so confirm which one applies (company law, listed-company rules, charity or public-body regulation, or the entity's own governance) before drafting. As of November 2026, the following are in force.

**UK companies (Companies Act 2006, section 414C, official).** The strategic report holds a fair review of the company's business: a balanced and comprehensive analysis of development and performance in the year and of its position at year end, proportionate to size and complexity. It also covers the main risks and uncertainties the company faces and an analysis using key performance indicators: financial ones, and other ones where they help understanding (including environmental and employee matters, for entities not exempted; medium-sized companies are exempt from the non-financial part). Check the current text of the section before relying on thresholds.

**US listed companies (Form 10-K, official).** A fixed item order: business; risk factors; unresolved staff comments; properties; legal proceedings; market for equity and related matters; management's discussion and analysis; quantitative and qualitative disclosures about market risk; financial statements; controls and procedures; directors, officers, and governance; then exhibits.

**Writing rules (habit, common to the regimes):**

- Balanced: bad news and shortfalls carry the weight of good news. A "fair review" is the legal test in the UK, not a marketing standard.
- Indicators are defined once, stay the same year to year, and carry comparatives. If a definition changes, say so and restate the prior year.
- Targets and actuals are kept distinct; forward statements are labelled as such.
- Say what changed since last year's judgments and why (this holds for any recurring product).
- Risks are specific to the entity and ranked, not a generic list.

**Traps:** promotional tone; selective indicators; changing the metric when it turns bad; no comparatives; a risk list copied from last year.
