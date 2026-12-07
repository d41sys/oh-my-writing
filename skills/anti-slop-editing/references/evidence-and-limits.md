Load when: you must decide how much weight a sign deserves, someone asks whether a text "was written by AI", you are tempted to cite a detector or a word list, or an entry's evidence line needs interpreting.

# Evidence and limits

This skill reports writing quality, never authorship. These pages say what the measurement supports, what it does not, and which signals the skill refuses to use. As of November 2026.

## Contents

- 1. Evidence tiers
- 2. What measurement says about common tells
- 3. Signals this skill does not use
- 4. Readers and detectors
- 5. Things that look like signs and are not

## 1. Evidence tiers

| Tier | What it is | How to use it |
|---|---|---|
| measured | Rates compared between matched human and model text in a corpus study, with the model generation and genre known | Raises priority of the pattern in that genre and era; still not proof |
| documented | A community guide built from many observed cases (such as an encyclopedia's cleanup guide) | Good for finding candidates; no rate attached |
| opinion | A practitioner checklist with no stated method | Judge by the effect on the reader only |

- A measured result outranks an opinion about the same pattern. Where the two disagree, the entry says so.
- Every list ages. The studies behind this reference cover 2024 models on continued text, 2024 to 2026 models on short forum replies under a bare prompt, and large vendor article corpora. None covers edited human prose, second-language writers or long fiction well.
- Models differ. A tell of one family can be absent in another, and only about 45% of tells carried over between two consecutive versions of one family. Prefer reading the sentence to matching a list.

## 2. What measurement says about common tells

| Pattern | Result | Source type |
|---|---|---|
| "Rather than" contrast | 4.3 times human rate; above human in all seven models | seven-model test, 2026 |
| Lists of three | 3.3 times; above human in all seven models; about 1 in 10 human replies has one | same |
| "Not just X but Y" | about 3 times human rate | vendor corpus |
| Stock vocabulary ("delve" group) | 2.4 times on average, but only 2 of 7 models above human rate; fell after being publicised | seven-model test; 2025 arXiv study |
| "Quietly", "load-bearing" and similar newer words | 2.9 times, but in only about 1% of human replies | seven-model test |
| Em dashes | model-dependent: 10 times the human rate in a vendor corpus, below human for one family, almost absent in two vendors' newest models | vendor corpora; seven-model test; Wikipedia guide |
| Present participial clauses | 2 to 5 times in 2024 models; automatic counting was unreliable on human text in 2026 | PNAS 2025; seven-model test |
| Nominalizations | 1.5 to 2.1 times; real but weak | PNAS 2025; seven-model test |
| Flat sentence length | lower variation; real but weak | HAP-E; vendor corpus; seven-model test |
| Markdown, bullet lists in plain text | 9 to 12 times human rate in plain contexts; in forum answers it varied by model | vendor corpus; seven-model test |
| "It's not X, it's Y" (exact form) | below human rate on short forum replies; very high on one newest family | seven-model test; vendor corpus |
| "Worth noting", "note that" | about 4 times more common in human replies | seven-model test |
| Self-answered questions, staccato fragments | more common in human replies | seven-model test |
| Stacked transitions | below human rate on forum replies; high on one family | seven-model test; vendor corpus |
| Summary closers, sycophantic openers, hedging closers | inconclusive | seven-model test |
| Same-opener runs; stranded auxiliaries; hyphen pairs; agentless passives | human text matched or exceeded model text | HAP-E; PNAS 2025 |
| Vocabulary diversity (type-token ratio) | AI articles score higher within an article; not usable alone | vendor corpus; HAP-E |

Reading the table: a pattern can be a poor sign of origin and still be worth fixing, because the cost to the reader does not depend on who wrote it. Use the table to decide what to say, not whether to edit.

## 3. Signals this skill does not use

- Vocabulary-diversity ratios, punctuation-distribution or burstiness scores, function-word statistics and normalization or confusable-character checks come from detector work. They do not measure what a reader loses and they invite chasing a score; this skill reports reader cost only.
- Not tells on their own: repeating a defined term, short declarative sentences, first-person "we", plain "is" and "has", typographic curly quotes, and contrast sentences that carry a measured finding. Do not fix these.
- A pre-chat era date, an author's reputation, or a detector's percentage. The encyclopedia guide uses the date of 30 November 2022 only as a one-way exclusion; this skill goes further and ignores date arguments both ways.
- Single-word rules ("never use X"). The lists fade, writers adapt, and the words are fine in the right place.

## 4. Readers and detectors

- Readers who rarely use chat tools judge origin near chance: 50% to 52% on dating, hospitality and professional profiles written by 2022 models (six experiments, 4,600 participants), and 57% to 64% on German student theses in a 2025 study. Readers who use chat tools often reached about 93% on non-fiction articles with 3% to 4% false positives, and stayed accurate after paraphrasing. They named vocabulary, formulaic structure, scene-setting openers, neat cheerful conclusions and missing verifiable specifics as cues (a 2025 annotator study).
- Automated detectors misjudge second-language English. A 2023 study found they labelled a majority of non-native writers' essays as machine-written, and simple prompting evaded them. Treat any detector percentage as irrelevant here. Do not run one, quote one or edit toward one.
- Tells coevolve. Authors delete known words and select among outputs, vendors tune against named habits, and spontaneous human speech and writing drift toward model diction. A scan calibrated last year can mislead this year, and a clean result is not evidence of a human writer. In particular, "scanner clean" (zero hits from `slop_scan.py`) does not mean "reads human": structural tells such as bold run-in headings in letters, generic or role-mismatched mission openers, one-aphorism-per-paragraph rhythm, and tidy templated closers require a structural reading audit, and should be reported honestly as "scanner clean, structure not clean".
- Do not use a reader's gut sense of "AI-ish" as a finding. State which pattern, where, and what it costs the reader.

## 5. Things that look like signs and are not

- Perfect grammar and punctuation, or formal register in itself: expert human writers and non-native learners both produce them.
- A mixed register, casual in one place and formal in another: people do this.
- "Bland" or "robotic" prose, or "fancy" academic prose: vague impressions, not patterns; they fit weak human drafts as well.
- A transition word on its own, or a single "however", "moreover" or "additionally": count a stack, not a word.
- Unsourced statements: common in hurried human text; absence of a source is a content problem, not a provenance sign.
- Broken markup or odd formatting: copy-paste and editors produce it.
- Stacked passives, long noun phrases and mechanical connectors in second-language or translated text: clarity edits, not signs of machine writing.
- Moral or personified adjectives ("an honest shape"): sometimes imprecision, sometimes metaphor; check the meaning before changing.
- Uneven density, asides, exclamation marks, first-person experience and casual qualifiers ("pretty", "sort of"): signs of a human voice in the studies; keep them, and never insert them to change how a text reads.
