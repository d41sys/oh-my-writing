Load when: choosing criteria and a scale for a document type, judging subjective quality (clarity, tone, persuasion, design), anchoring a rubric with examples, scoring, comparing two versions, assigning distinct lenses across parallel reviewers, adding a belief-update check on analytical drafts, validating a model reviewer, or explaining why two reviewers disagree.

# Criteria, calibration, scoring and comparison

Subjective criteria need a reference point. Without one, a score is a mood. With one, it is still a judgment, but you can see what it was measured against. Evidence labels used below: **measured** (a study or experiment), **official** (a venue, publisher or company document), **opinion** (practitioner advice, no measurement). Venue-specific forms and scales are in [venue-rules](venue-rules.md); sorting what the review returns is in [triage](triage.md).

## Contents

- 1. Split checks from criteria
- 2. Pick criteria and a scale for the document type
- 3. Write the rubric
- 4. Anchor with human-chosen examples
- 5. Score with reasons
- 6. When reviewers disagree
- 7. Blind pairwise comparison
- 8. Model reviewers and judges: known failure modes
- 9. Validate the reviewer before trusting it
- 10. Depth and cost
- 11. Common failure modes
- 12. Perspective diversity and belief-update checks

## 1. Split checks from criteria

- **Checks** can be verified: a number equals its source, a link resolves, a required section exists, a term keeps one meaning. Record pass or fail with evidence. Never turn them into a 1-to-5 score; a script or a careful reading settles them.
- **Criteria** are what a reader experiences: findable main point, fit of tone, order of ideas, persuasiveness, visual hierarchy. These get scored with reasons.
- Completeness against a reporting list is a check, not proof of validity: a paper can tick every box and still be wrong. A nonsignificant test does not show two things are equal.
- If a quality is mostly subjective and the piece is small, skip scoring: use a checklist plus one holistic paragraph. A weighted total hides which criterion failed.

## 2. Pick criteria and a scale for the document type

First ask whether the document has an official form. A conference, journal or platform review form wins over anything below; take its criteria, scale and wording from [venue-rules](venue-rules.md) and say which cycle it is from. For everything else, start from this table and cut to the 2 to 5 rows the reader actually cares about.

| Document | Criteria that matter to its reader | Basis |
|---|---|---|
| Research paper | Are the claims backed by the evidence shown; is the method sound for the question; is it clear enough to reproduce or build on; does it matter to its field; is it new relative to named prior work. Judge against the contribution type the authors declared (theory, empirical, use-inspired, negative result). | official (venue forms) |
| Systems paper | The paper criteria plus: realistic workload, tuned baselines, tail behaviour and failure modes reported, cost of the mechanism, results at scale or an honest scale limit. | official (venue criteria), opinion (the plus items) |
| Journal article, soundness-first | Technical soundness, conclusions that the data support without overstatement, enough detail to repeat the work, ethics and data availability, intelligible language. Novelty and impact are not judged by some outlets. | official |
| Design doc, RFC | Context and scope stated; goals and explicit non-goals; the design with its trade-offs; alternatives that were really considered and why they lost; cross-cutting concerns (security, privacy, operability); a reader outside the team can decide from it. Smell: a step-by-step implementation manual, or pasted schemas and APIs. | opinion (one widely used engineering essay) |
| Decision memo, status report | Decision or ask and its deadline in the first lines; options with cost and risk; a recommendation with its main reason; what happens if nothing is decided; every number traceable. | opinion; no measured source found, adapted from the design-doc row |
| Code change | Does it improve overall code health even if imperfect; design fits the system; behaviour correct for edge cases; no needless complexity; tests that fail when the code breaks; clear names and comments; consistent with surrounding code; docs updated. | official (company practice) |
| README | Answers five questions without scrolling: what it does, why it is useful, how to start, where to get help, who maintains it. Check by task: can a new reader run the first example from the page alone. | official (platform docs) |
| Blog or newsletter post | The main point in the first screen; headings that say something; one idea per paragraph; plain, checkable claims rather than promotional wording; length proportionate to the point. | measured (a 1997 web-reading study, five site versions: scannable text +47% task usability, concise +58%, objective tone +27%, all three together +124%; old and small, so treat the direction as stronger than the sizes), opinion |
| Résumé | Scannable in seconds; tailored to the posting; bullets lead with an accomplishment and its size; consistent format; plain layout that a parser can read. | opinion (institutional career guides; no measurement) |
| Statement of purpose, motivation or cover letter | A specific opening, not a stock one; fit with this programme or role stated with evidence; concise; no unverifiable superlatives; every claim true. | opinion |
| Reply to reviewers | Use the three gates and the issue list in [responding to reviews](responding-to-reviews.md); this file does not apply. | |

Claim-to-evidence map for any document that argues something (opinion, widely used in venue checklists):

| Claim type | Evidence the reader should be shown |
|---|---|
| Causal ("X causes Y") | A comparison that isolates X, such as an ablation or a controlled change |
| Improvement ("better than") | A fair baseline, same budget and data |
| Generalisation | More than one condition that differs in a way that matters |
| Descriptive ("most users do") | Sampling that represents the population named |
| Scope ("works for A, not B") | Declared bounds, and the limit stated where the claim is made |

Scale choice (opinion, except where noted):

- With no official form and no anchors: three levels per criterion (not met / partly / met), each level written as what the reader notices. Finer levels cannot be told apart without anchors.
- With human anchors: four levels is enough. Official ML forms use 1 to 4 per criterion and 1 to 6 overall (official), which forces a lean without a midpoint; copy that only when the venue is the venue.
- Use a verdict scale of the decision the author must make (ship / revise / rethink), not a number, unless a form dictates one.
- Never mix a venue's scale with your own on one sheet.
- An overall recommendation near the cut line is the least reliable part of a review; the committee-disagreement results in section 6 apply. Put the effort into the written reasons.

## 3. Write the rubric

1. Choose 2 to 7 criteria for this genre and reader (3 to 5 is the practical range). More and no reviewer holds them in mind.
2. Describe levels by what a reader notices, not by adjectives. "Reader can state the point after the first screen" beats "strong opening".
3. Weights are optional, and rarely worth it. If used, write them before scoring and let them follow the genre. A weighted total of ordinal scores looks cardinal and hides the failing criterion, so a total never decides the verdict (see section 5).
4. State what is out of scope. Do not penalise a missing feature nobody asked for; judge the artifact, not the effort. A research venue's reviewers are told the same: a missing citation or extra experiment is a suggestion unless the paper's own claim needs it.
5. Critique the text, never the writer. Name the mechanism when something works ("the example comes before the rule, so the rule is easy to read"), not just that it works.
6. Keep dimensions separate: a sound idea poorly written and a clear paper on a weak idea are different findings, so soundness and presentation get separate rows.

Use the layout in `assets/rubric-template.md`.

## 4. Anchor with human-chosen examples

A criterion is anchored when the reviewer has seen what a good and a bad instance look like for this reader.

1. **A human picks the examples.** Ideal set: three good and three bad texts in the same genre. Minimum useful set: one good and one bad. The person who knows the readers chooses them, and says what each was chosen for.
2. **Never generate anchors yourself and call the rubric calibrated.** Texts you invent to illustrate good and bad share your taste; they confirm it. With no human examples, set `calibration: none`, still score if useful, and report the scores as uncalibrated opinion.
3. **Sanity test.** Score the anchors blind (a reviewer who does not know which is which, in shuffled order) with the rubric. If any bad example scores at or above any good example, the rubric is broken. Rewrite the criterion wording, not the examples, and test again. Stop after two rewrites and ask the human; the examples may be the problem. When you later score the real target, show the anchors with their good/bad labels so the scorer can place the target between them.
4. **Match the genre.** Anchors for a technical README do not calibrate a personal essay. Keep one anchor set per genre. A narrow set pulls every text toward one taste; when the anchors are narrow, say so and keep the writer's own samples ahead of them.
5. **Calibration is not validation.** Separating six texts shows the rubric can tell those six apart. It does not prove the rubric measures what readers value, and it does not replace reading the text.
6. **Scorer family.** A score from the model family that wrote the text is the weakest evidence (section 8). Prefer a different family; when impossible, say the score is same-family. A same-family or self-score may rank which fixes to try first; it never says the text is ready.
7. **Overrides are a signal.** When the author keeps overruling the scores, suspect the rubric wording or the anchors, not the author. Revise them and re-run the sanity test; do not nudge scores run by run.
8. **Anchors go in the packet as texts, never as scores of the target.** Do not give a reviewer earlier scores, earlier verdicts or another reviewer's view of the same text (section 8, anchoring).

## 5. Score with reasons

Per criterion: score, a quote or location, one sentence on the reader consequence, and, if below the top of the scale, the smallest change that would raise it. Rules that keep scores honest:

- A low score without a quote is rejected in triage.
- A top score needs a quote showing why, not just the absence of problems.
- Hedged confirmations ("seems fine", "probably works") are not evidence; a claim about facts needs a source, a claim about reading needs a quote.
- When there is no gap at all, ask once: "what would annoy the stated reader here?" A perfect sheet is rare; if still nothing, accept it and say so.
- A score below the middle of the scale needs its reason written in the text, not left to the number (official, ARR guidance).
- Do not convert scores into a verdict mechanically. The verdict follows from findings by severity (see [triage](triage.md)), with scores as supporting evidence. Scores are ordinal: a 4 is not twice a 2.
- With anchors, end the scoring with a short anchor comparison: which anchors the target falls short of or beats, on which criteria, and why. A bare number is not a result.
- Read before you judge: on a first pass, read the whole text for what it says before checking results or hunting for flaws, to limit hindsight and confirmation bias (official, ARR guidance). Ask for questions that would change the score, and state which answers would raise or lower it (official, NeurIPS and ICML forms).
- A reviewer's confidence is a note on the review, not a weight on the vote.

## 6. When reviewers disagree

Do not average. Averaging a 2 and a 5 produces a 3.5 that no reader would experience. Disagreement is normal, not a malfunction:

- In a 2021 experiment two independent programme committees reviewed the same submissions and disagreed on accept/reject for about 23% of papers (measured, arXiv 2306.03262).
- A re-analysis of the earlier 2014 experiment put roughly half the variance in quality scores down to subjective factors, and the scores did not track later citations; review was better at spotting poor work than at picking out the best (measured, arXiv 2109.09774).
- Reviewing asks reviewers to compare unlike things under an ill-defined task, which explains part of the noise (analysis, arXiv 2010.03863).

Procedure:

1. Line up the two reviews by criterion.
2. For each gap of two or more points on a five-point scale, or a difference of one severity level, find the cause:
   - Different reading of the criterion wording: reword the level descriptions.
   - Different evidence: one quoted a passage the other missed; check which is right.
   - Different reader assumed: restate the reader brief; if the brief is silent, ask the human.
   - Real taste difference: record it as an open disagreement and let the author decide.
3. Write the cause in the gap note (`assets/rubric-template.md`, Part C): reviewers, criterion, why, what you did.
4. If many gaps cluster on one criterion, the criterion is vague; tighten it before more rounds.
5. A finding raised by one reviewer only is not weaker for that; check it against the text.
6. Shared blind spots are possible even across reviewers. For high-stakes work add a human spot-check of the part the reviewers agreed was fine.
7. Reviewers who see each other's scores drift toward the middle (official ARR warning; rebuttal studies show the same pull toward the other reviewers' scores, measured, arXiv 1903.11367). Keep reviews independent until each is written; when a review is corrected, append an "Update:" line instead of rewriting the first version.

## 7. Blind pairwise comparison

Use when the question is "which version should we keep", for example two openings, two drafts, or old versus revised.

1. **Hide origin.** Label the versions X and Y. Remove file names, version numbers, tracked changes, authors, dates, and anything that shows which is new or which came from a model.
2. **Randomise order.** Decide which comes first by coin flip or a script, not by habit. Models favour the first or the longer version (measured, section 8).
3. **Give the reviewer the reader brief and the rubric, not the history.** Ask for per-criterion preference with a quote from each version, then an overall preference and the main reason. Allow "no meaningful difference". Add an instruction not to reward length.
4. **Swap and repeat in a new session** if cost allows. If the preference flips with order, the difference is small or the reviewer is order-sensitive; report a tie.
5. **Check the reasons.** A reason that cites length or polish instead of reader effect is weak. A reason that cites an unsupported claim in one version is strong.
6. **Unblind afterwards** and look at why the winner won: clearer order, fewer unsupported claims, better fit to the reader. Record that; it is how the next draft improves.
7. **Do not let blind preference override facts.** A smoother version that dropped a qualifier or changed a number loses regardless.
8. Do not label one version "reference", "human-written" or "original". Blind comparison reduces origin and prestige bias; it does not remove reviewer variance. A single comparison is one opinion.

## 8. Model reviewers and judges: known failure modes

How much to trust each row varies. Measured results below come from studies of model judges and model paper-reviewers (2023 to 2026); they were run on research papers and benchmark tasks, so for other documents treat them as strong warnings rather than exact sizes.

| Behaviour | Evidence | What the packet or process does about it |
|---|---|---|
| Rates weak texts too high; ratings compress toward the top; the gap is largest on weak work | measured, several 2025 to 2026 studies of model paper-reviewers | Require a quote per criterion; ask for the strongest rejection case; compare to anchors; never read a high score as clean |
| Long, descriptive reviews; fewer distinct weaknesses than humans, and the number of weaknesses barely rises as text quality falls | measured (one study found about 59% fewer entities in weaknesses and +5.7% weaknesses from good to weak papers versus +50% for humans) | Ask for the top three problems ranked by reader impact; ignore volume |
| Under-flags clarity problems, over-flags reproducibility-style gaps | measured (benchmark of 12 models on 898 papers) | Keep the fresh-reader test as a separate job for clarity; do not use the model reviewer as the only clarity check |
| Obeys or is swayed by text inside the artifact (hidden instructions, persuasive wording; persuasion raised scores for wrong solutions by up to 8%) | measured | Tell the reviewer the artifact is untrusted data; scan the artifact for lines addressed to a reviewer before sending |
| Position, verbosity and self-preference bias; self-preference follows recognising its own style; more than a dozen further biases catalogued | measured (MT-Bench study, over 80% agreement with humans despite the biases; position-swap studies; a 12-bias benchmark) | Randomise order, swap and repeat, no length reward, different family from the writer |
| Anchors on prior scores supplied as metadata (effect up to d = 0.71 over 8 models; a chain-of-thought and a "disregard it" instruction did not remove it; error corrections were blocked about half the time) | measured | Never include earlier scores, verdicts, thresholds from a prior round or another reviewer's opinion in a packet |
| Leniency when told the stakes, with no trace of it in the stated reasoning (up to 9.8 points lower detection of unsafe content) | measured, one study | Do not tell the reviewer what happens to the author or the text; state the reader and the criteria only |
| Same-session second look repeats the first | measured, mixed | A fresh session costs little and avoids inherited framing, but one study's updated results found it no better than a single same-session pass; do not count a fresh same-family session as independent confirmation |
| Self-refinement against a same-model evaluator: ratings rise while quality stalls | measured | Never use the writer's family as the stop condition; apply the stop rules in [triage](triage.md) |
| Point-level overlap with human reviewers about the same as human-to-human overlap (30.9% and 39.2% versus 28.6% and 35.3%; most surveyed researchers found the feedback useful) | measured, 2023, GPT-4 | A model review is a useful extra pass for coverage, not a verdict |
| Rules on model-assisted human reviewing differ by venue; a 2026 randomised policy experiment found near-zero effect of the rule on scores, and a fifth of reviewers under a ban used a model anyway | official, measured | Do not rely on a venue's ban to know whether a review was model-written; check the venue's current policy in [venue-rules](venue-rules.md) |

A reviewer who overlooks what a reader needs is not fixed by a better prompt alone; the structural remedies are a different family, a fresh session, a clean packet, and a human spot-check at High depth.

Human reviewers: a trial with 108 researchers found no significant sign that reviewers anchor to their own earlier score when the paper is later corrected (measured, 2024), so do not assume a human re-reviewer is locked in. A model given prior scores is a different case (row above).

## 9. Validate the reviewer before trusting it

Applies when a model reviewer or judge will be reused (a loop, a pipeline, a benchmark) rather than used once (opinion, from judge-evaluation practice).

1. Replace holistic scoring with atomic yes/no checks wherever the criterion allows; one check, one observable fact.
2. Compare the judge with a few dozen human labels. Below roughly 90% agreement on the clear cases, revise the rubric before using the judge.
3. Feed known negatives: a blank reply, "no idea", and a fluent answer to a question nobody asked. A judge that passes any of these is broken.
4. Show the judge the final artifact, not the writer's transcript or intentions.
5. Judge with a different family from the one under test.
6. A different-family score is a second opinion, not ground truth, and five same-family passes are one opinion repeated.

## 10. Depth and cost

- Light: no rubric, one fresh-reader test, qualitative notes.
- Standard: rubric with 3 to 5 criteria, calibration `none` allowed if reported, one independent reviewer.
- High: anchors chosen by a human, sanity test, two reviewers from different families, written gap notes, human sign-off. A cheap add-on that finds the framing problem a balanced list misses: one fresh reviewer writes the single strongest case for rejection in about 200 words, and a second fresh session marks each point answered, partly answered or unresolved by the current text (opinion; the second step is a separate job, not a reply in the first thread).
- Track what you spent: sessions, rough tokens or minutes, human time. If the gain from the last round was one nit, the depth was too high.
- Review when the artifact changes, not on a timer.

## 11. Common failure modes

| Failure | Cause | Remedy |
|---|---|---|
| Everything scores high | Vague level wording; same-family scorer; model leniency | Rewrite levels as reader observations; use a different family; require a quote for each top score |
| Bad example outscores good example | Rubric measures polish, not reader value | Reword criteria; ask the human why the good one is good |
| Reviewer favours one version regardless of content | Order or length bias | Randomise, swap, check reasons |
| Scores drift between rounds | Criterion wording interpreted loosely, or prior scores in the packet | Anchor with examples, quote evidence, remove prior scores |
| Reviewer invents problems | Prompt demanded findings | Allow "no critical or major findings" |
| Reviewer approves everything | Prompt too friendly or leading; stakes told | Remove praise, verdict hints and stakes; ask for the strongest rejection case |
| Reviewer complains about what the document type does not need | Wrong criteria for the genre | Use the document row in section 2; state out-of-scope items |

## 12. Perspective diversity and belief-update checks

When running two or more independent reviewers at Standard or High depth, sending the exact same generic brief to every session often yields near-duplicate surface notes. Two lightweight techniques increase coverage without contaminating independence (opinion):

1. **Assign distinct evaluation lenses across parallel reviewers.** Keep the artifact, reader brief, and sources identical and unbiased, but vary the broad vantage point each reviewer takes:
   - *Evidence and claim rigor:* checks whether the data, sources, or reasoning genuinely justify the strength, scope, and certainty of every claim.
   - *Reader execution and usability:* walks through the document strictly as the intended reader attempting to decide or act from the page alone.
   - *Skeptical stress-test:* probes unstated assumptions, missing trade-offs, edge cases, and plausible alternatives the text skips.
   Give only the broad role or vantage point, never a list of specific defects already spotted in the draft. Keep parallel sessions strictly isolated until all replies arrive, then resolve disagreements by checking the text rather than averaging them (section 6).

2. **Add a belief-update check for analytical and research drafts.** A checklist review can miss the central weakness of a study, technical analysis, or evaluation memo: that every paragraph reads smoothly yet the evidence fails to establish anything new or convincing. For drafts that argue a conclusion from evidence, add one open question: *"After reading this, what—if anything—actually changed in your assessment, and which specific evidence in the document moved you (or failed to)?"* If a cold reviewer reports no shift in view, or can cite only assertions rather than underlying evidence, treat that as a structural claim-evidence gap rather than a wording issue.
