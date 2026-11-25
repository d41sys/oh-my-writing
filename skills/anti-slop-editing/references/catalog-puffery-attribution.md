Load when: the candidate claims importance, consensus, novelty or expertise (significance, promotional wording, vague sources, hedges, specifics that may be invented), or a sentence hides who did what.

# Puffery and attribution patterns

Entries follow the layout in the [pattern catalog](pattern-catalog.md): Looks like, Cost, Fine when, Fix. Evidence tags: measured, documented, opinion (legend in the index). For preserving facts while fixing these, read the [preservation check](preservation-check.md) first.

## Contents

- 1. Importance and promotion
- 2. Attribution and association
- 3. Certainty, hedges and invented specifics
- 4. Claims of value and wisdom
- 5. Sentence-level habits

## 1. Importance and promotion

### Significance inflation (`significance`)
- Looks like: "marks a pivotal moment", "a testament to", "plays a crucial role", "paves the way", "profound implications", "has shaped discussions about", "leaves a lasting legacy", "continues to shape".
- Cost: promotes a routine fact to history; credibility drops when applied to ordinary events.
- Fine when: the event really was a turning point and the text shows the evidence.
- Fix: name the concrete consequence, or cut.
- Evidence: documented as the most persistent encyclopedia-text pattern (legacy and impact phrasing); "pivotal" and "testament" are in the measured excess-word lists.

### Promotional wording (`promo-wording`, `unlock-potential`)
- Looks like: "game-changing", "breathtaking", "revolutionary", "unlocks the full potential", "rich cultural heritage", "nestled in", "a must-visit".
- Cost: reads as advertising in prose that is supposed to inform.
- Fine when: the piece is marketing copy by design and the author's samples sell this way, or the label is backed by a measurement (an exact "state-of-the-art" benchmark claim).
- Fix: state the capability or the number.
- Evidence: documented; the encyclopedia guide says promotional tone peaked around 2024 and has faded in the newest tools, so its absence says little.

### Copula avoidance (`copula-avoidance`)
- Looks like: "serves as", "stands as", "boasts", "features", "represents", "marks".
- Cost: dresses "is" and "has" in heavier clothes.
- Fine when: the role is literal ("a proxy that acts as a gateway").
- Fix: "is", "has".
- Evidence: measured (the swap verbs ran about 277 to 307 per million words in two GPT-4o models, 51 to 65 in Llama 3 and 36 in human text; use of "is"/"are" in academic text fell by over a tenth after 2022). 2024-era models only.

### Novelty inflation and invented labels (found by reading)
- Looks like: "a novel paradigm", "a first-of-its-kind framework", "she coined the term", a capitalised name for an ordinary process ("the Trust Loop").
- Cost: a priority claim or a coinage the text may not support.
- Fine when: the novelty is shown against named prior work, or the author did coin the term and says where.
- Fix: describe what is new in plain words and name the comparison; define a term on first use instead of claiming to have coined it. An unsupported priority claim goes, with the question in the reply.
- Evidence: opinion.

### Notability name-dropping and source-type framing (found by reading)
- Looks like: "covered in trade publications, regional media and national outlets", "has been featured in", "independent coverage", "maintains an active social media presence", with the sources' quality described rather than what they said.
- Cost: argues that the subject matters by listing outlets, and often misattributes the writer's own commentary to the sources.
- Fine when: a bibliography or press section reports what each outlet said, or a notability argument was asked for.
- Fix: cite the source for a fact; cut the list of outlet kinds and the "active presence" line.
- Evidence: documented as the most common newer pattern in tools released between mid-2025 and mid-2026.

### Identification-by-source emphasis (found by reading)
- Looks like: "official records identify him as", "is identified in the registry as", "listed in the database as".
- Cost: stresses that a source exists instead of stating the fact it supports.
- Fine when: the source's classification itself is the point (a legal status, a taxonomy entry).
- Fix: state the fact with the citation.
- Evidence: documented as common in text from 2026 tools.

## 2. Attribution and association

### Vague attribution (`vague-attribution`)
- Looks like: "Experts believe", "Studies show", "It is widely known", "critics argue", "observers have noted", a claim backed by an inflated count of unnamed sources.
- Cost: the reader cannot check the source; an editor who silently turns it into the author's own assertion adds a claim.
- Fine when: a name, citation or link in the same sentence says who.
- Fix: cite the source if the author supplied one; otherwise soften to what the author can stand behind, or cut, and ask the author for the source in the reply (`[VERIFY: source for ...]`, not inside the text).

### Stock attribution beside a citation (found by reading)
- Looks like: "Studies show that caching cuts tail latency (Lee, 2021)."
- Cost: the lead-in repeats what the citation already says and sounds like the vague form.
- Fine when: the lead-in says what kind of evidence it is ("In a randomized trial").
- Fix: drop the lead-in and let the claim carry the citation, kept byte-identical; keep a certainty word ("suggests") if the sentence had one.

### Vague association (`vague-association`)
- Looks like: "He is associated with the leadership of ExampleCorp.", "tied to economic modernization", "in connection with".
- Cost: implies a role or link while hiding what it was.
- Fine when: the source leaves the relationship unspecified, or a measured statistical association is the correct term (epidemiology, social science).
- Fix: name the relationship the text gives. If it does not give one, keep the vague wording and ask in the reply (`[ASK AUTHOR: what was the role?]`); never invent a title or mechanism.
- Evidence: documented as one of the most common patterns in new text as of October 2026.

### Speculative gap-filling (found by reading)
- Looks like: "likely began his career in", "maintains a low profile", "details of her early life are not widely documented", "appears to have".
- Cost: fills a missing fact with a guess or a comment about the missing fact.
- Fine when: the author states a real uncertainty with its basis.
- Fix: say only what the source gives; delete the filler about what is unknown and ask in the reply for the missing fact.
- Evidence: documented.

### Vague third-party validation (found by reading)
- Looks like: "industry leaders have praised", "users around the world rely on it", "trusted by teams of all sizes".
- Cost: praise from nobody in particular.
- Fine when: the praise is quoted with a name and a date.
- Fix: quote the named source, give a count, or cut.
- Evidence: opinion.

### Source-availability hedges (found by reading)
- Looks like: "limited information is publicly available", "sources do not clearly specify", "according to available records, which may be incomplete".
- Cost: a disclaimer about the writer's own research in place of the missing fact.
- Fine when: the gap is the finding and the text says what was searched.
- Fix: cut it and ask for the missing fact, or state what was checked.
- Evidence: documented (named among the most common newer patterns as of October 2026).

## 3. Certainty, hedges and invented specifics

### Stacked hedges (`hedge-stack`)
- Looks like: "could potentially possibly help".
- Cost: several hedges say no more than one.
- Fine when: the source itself is that uncertain; a single accurate hedge ("may", "in our sample") is not a defect.
- Fix: keep one hedge at the source's level of certainty. Never drop a hedge the claim needs.
- Evidence: opinion; very few hedges across a long text is its own signal (see chatty certainty).

### Parenthetical hedges (`parenthetical-hedge`)
- Looks like: "(and, lately, Z)", "(or, to be exact, Y)", "(and arguably the bigger point, W)".
- Cost: an afterthought tucked inside the sentence that either matters and deserves its own sentence, or does not.
- Fine when: the correction is exact and short ("or, more precisely, 4 of the 6 sites").
- Fix: make it a separate sentence, or delete it. Keep a hedge the claim needs at the source's level of certainty.

### Chatty certainty (found by reading)
- Looks like: casual asides, contractions and "honestly" or "look," wrapped around claims that are all stated as settled, with no hedge, limit or "I think" anywhere in the passage.
- Cost: the friendly tone borrows trust and the flat certainty hides which claims the author actually checked.
- Fine when: the author's samples talk this way, or each claim is backed by something the text shows (a number, a source, a first-hand test).
- Fix: cut the chatty filler and leave the claims at the certainty the source gives them. Do not add hedges the author never wrote; that changes the claim. For a flat claim with nothing behind it in the text, leave it and ask in the reply (`[VERIFY: basis for ...]`).

### Reflexive specificity (found by reading)
- Looks like: a round statistic ("nearly 70% of teams"), a too-neat anecdote ("a founder once told me over coffee that..."), or an exact-sounding detail added because specifics read as credible.
- Cost: decoration that looks like evidence. If the source never had it, it is a fabrication, not style.
- Fine when: the source contains the figure or story, or the author supplied it. Keep it exactly. In `edit` and `detect`, a figure already in the author's text counts as supplied: keep it, and if nothing backs it, ask for the basis in the reply instead of cutting it.
- Fix: if the source does not contain it, cut it (never keep it as ornament, and never swap in another invented one; see rule 5) and ask in the reply (`[VERIFY: source for the figure]` or `[ASK AUTHOR: which real example?]`). In `detect`, name it as an unsupported specific.

### Generic content with no named specifics (found by reading)
- Looks like: a non-fiction passage with no names, dates, places, measurements or quoted sources, where every noun is a category ("a company", "a study", "a city").
- Cost: nothing in it can be verified; expert readers named missing verifiable specifics as a strong cue.
- Fine when: a general explainer or a deliberately anonymised case.
- Fix: report it; if the author supplied the specifics elsewhere, bring them in; never invent them.
- Evidence: documented (annotator study; encyclopedia guide).

### Overbroad ranges and analogy stacks (`false-range`)
- Looks like: "from startups to nations, from ideas to infrastructure", three historical comparisons in a row.
- Cost: sounds expansive and covers nothing in particular.
- Fine when: both ends are real points on a scale the text covers; one analogy that explains a mechanism.
- Fix: list the real topics, or keep the single analogy that carries the analysis and state what it explains.

## 4. Claims of value and wisdom

### Commitment and values claims (`commitment-claim`)
- Looks like: "underscored our commitment to developer productivity", "our dedication to quality", "our passion for excellence".
- Cost: asserts a value nobody can check, in the place where the fact should be. Often rides on a verb such as "underscored" or on a trailing rider.
- Fine when: a concrete obligation follows (a refund window, a deadline, a service level), or the line sits in a quotation or a contract.
- Fix: keep the fact the sentence rides on (what shipped, what changed) and cut the value claim, listing the removed claim in What changed. If nothing checkable is left, delete the sentence and say so. Do not invent the evidence of commitment.

### Hollow aphorisms, "real/actual" inflation and invented coinages (`aphorism-formula`)
- Looks like: "Trust is the currency of teams.", "At its core, what really matters is...", "real product-market fit", "genuine utility", "a failure mode nobody talks about", "she coined the phrase".
- Cost: profundity by template; "real" implies fake alternatives without saying which; "coined" and "nobody talks about" are priority claims the text may not support.
- Fine when: the contrast is explicit ("real revenue from paying customers, not grants"), the line is literal (the currency of a country), or the author's voice uses aphorisms deliberately.
- Fix: replace the template with the assertion the material supports; drop the adjective; define a term on first use instead of claiming to have coined it. An unsupported priority claim goes, with the question in the reply (`[VERIFY: ...]`).
- Evidence: measured on one model family in 2026: "is genuinely", "single most" and similar emphasis frames ran many times the human rate.

### False concession and invented antonyms (`false-concession`)
- Looks like: "Although X impresses, Y stays hard.", "false precision rather than genuine accuracy", "Despite its limits, X remains vital".
- Cost: balance by template; the second half is a stock worry, or the pair has a made-up opposite that only exists for symmetry.
- Fine when: both halves carry named facts the text supports, or "while" is only about time ("While the build ran, I wrote the notes").
- Fix: state each half as its own fact and keep both, including a stated value judgment and an unresolved limitation; keep the uncertainty on both sides as the source has it. Do not resolve a tension the author left open.

### Wisdom-shaped and performed-cleverness sentences (found by reading)
- Looks like: a sentence that has the cadence of a maxim ("Speed is a feature; reliability is a promise") and no claim the reader can test; a pun or a turn of phrase added to sound clever.
- Cost: the first thing left after a de-slop pass; it reads as insight and carries none.
- Fine when: the author's samples use maxims, or the sentence is a quotation.
- Fix: ask what the sentence claims; state that, or cut.
- Evidence: opinion (a "second-generation" pattern that appears after the obvious tells are removed).

## 5. Sentence-level habits

### Trailing commentary riders (`trailing-rider`)
- Looks like: "..., highlighting the importance of collaboration", "..., underscoring its value", "..., contributing to a broader understanding".
- Cost: a participial phrase that comments instead of informing; often attributes significance to a source that never claimed it.
- Fine when: the phrase adds a new fact or a measured result.
- Fix: end the sentence at the fact, or turn the commentary into a sentence with evidence.
- Evidence: measured for present participial clauses (2 to 5 times the human rate in 2024 models, 5.3 times for one GPT-4o model); a 2026 test that counted trailing "-ing" clauses by parser found its automatic counter unreliable on human text, so confirm each hit by reading.

### Buried verbs and noun-heavy style (`nominalization`)
- Looks like: "conducted an analysis of" (analyzed), "performs an evaluation of", "the implementation of the optimisation of".
- Cost: the action is hidden in a noun; sentences carry no subject.
- Fine when: a Methods section names a formal procedure; the register is a changelog, README or commit subject.
- Fix: put the action in the verb and name the actor only if the text gives one ("we" is not invented when agency is unclear).
- Evidence: measured. Instruction-tuned models used nominalizations 1.5 to 2.1 times the human rate and "that" clauses as sentence subjects about 2.6 times, and a 2026 test found nominalization a real but weak flag. The same study found agentless passives at roughly half the human rate, so a passive sentence is a clarity edit only, never evidence of model origin.

### Developer slogans (`dev-slogan`)
- Looks like: "it just works", "batteries included", "zero config", "sane defaults".
- Cost: slogans stand for behavior the text never states.
- Fine when: the slogan is the product's own name for a feature or is quoted.
- Fix: replace a slogan with the behavior ("installs with no config file").

### Unexplained relabeling, false agency and transformation crutch (found by reading)
- Looks like: "the concern turns into panic", "the data tells us", "the market decided", "this transforms X into Y".
- Cost: hides the mechanism or the person who acted.
- Fine when: the change is explained next, or the figure of speech is plainly metaphor.
- Fix: ask what changed and who acted; use only what the text says.
