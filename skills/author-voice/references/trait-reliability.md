Load when: judging whether a measured figure or an observed trait is stable enough to record, how many words a trait needs, or how genre, topic, date, editing or a model's rewriting distort a profile.

# Trait reliability

Research on identifying authors asks a harder question than this skill (who wrote it) but measures the same things, so its results tell us how much text a trait needs and what makes it wobble. Use the findings below to set floors and to downgrade weak evidence. Nothing here makes a trait a target.

## Contents

- Evidence tiers
- Words needed by kind of trait
- Counting rules for rare and absent features
- Length-sensitive measures
- What holds across genre, topic and time
- Machine-assisted and edited text
- Imitation limits
- Checking a draft against a profile

## Evidence tiers

| Tier | Meaning | How to use it |
|---|---|---|
| Measured | Published study with numbers on real text (peer-reviewed unless marked preprint) | Sets floors and traps. Still describes the studied text type, not every writer |
| Official | A style guide or standard of one organisation, as of November 2026 | Binding for that house only; a declared rule, not a finding about writers |
| Practitioner | One author's or one tool's rule of thumb | Hypothesis. Test against the samples before use |
| Derived | Arithmetic on counts (this file) | Reliable as arithmetic; the thresholds chosen are conventions |

When two tiers disagree, the measured one wins unless an official rule applies to the venue.

## Words needed by kind of trait

Floors count the author's own prose in one set (a channel and audience), after removing quotes, code and boilerplate. They are practical minimums for calling a row more than weak. They are not targets, and passing a floor does not make a trait strong.

| Kind of trait | Examples | Floor | Basis |
|---|---|---|---|
| Frequent rates | Pronouns, contractions, commas, common connectives (about 5 or more per 1,000 words) | 2,000 words, 3 samples | Derived: about 10 events per 1,000 words gives 20 events |
| Uncommon rates | Semicolons, dashes, parentheses, hedges at 0.5 to 5 per 1,000 | Words = 10 divided by the per-word rate (1 per 1,000 needs 10,000) | Derived; see counting rules |
| Absence | "Never uses X" | 5 pieces and 3,000 words; otherwise ask | Derived (rule of three) |
| Sentence shape | Mean, median, spread | 100 sentences (about 1,500 words); 200 for percentiles | Derived: standard error is spread over the square root of n |
| Structure per piece | Paragraphs, headings, lists, emphasis | 5 pieces; 30 paragraphs | Each piece is one decision, so pieces count, not words |
| Moves | Openings, closings, humor, concession | 3 pieces; "pattern" needs two of three | Convention in this skill |
| Word preferences | Plain versus formal pairs, never-use words | 3 pieces or 3 author edits | Convention in this skill |
| Function-word profile | Rates of the frequent words as a vector | 5,000 words to describe contrasts | Measured: identification accuracy rises steeply with sample size and was poor below about 3,000 to 5,000 words in one set of tests; a later test found the needed size ranged from 1,500 to over 20,000 words depending on the author and the text |
| Short messages | Posts, texts, tweets | Many items: tests used 50 to 1,000 per author | Measured: one short message can carry a signature, but only across many |
| Whole-text consistency | Does a long piece keep one style | Windows of about 5,000 words | Measured (single-text analysis used 5,000-word windows sliding by 500) |

Candidate-set size and data per author both matter: accuracy falls as the number of candidates grows and as training text per author shrinks, and email-length fragments are hard. For a profile this means more samples beat longer samples, and one sample is never enough.

## Counting rules for rare and absent features

Counts follow a Poisson pattern, so the uncertainty depends on how many events you saw, not how many words you read.

| Events counted | Rough 95% range around the true count | Use |
|---|---|---|
| 2 | 0.2 to 7 | Say "occasional"; no rate |
| 10 | about half to nearly double | Enough to say heavy versus light |
| 30 | about two thirds to one and a half times | Enough for a rate with a stated spread |
| 100 | about 0.8 to 1.2 times | A precise rate |

- Zero events in N words means the true rate could still be as high as 3 per N (the rule of three). None in 3,000 words allows up to 1 per 1,000. Say "not seen" until 3,000 words and 5 pieces back it.
- Divide events by the words in the set, not by the longest sample. Report per-sample figures too: the spread between samples is the tolerance band.
- Sentence-length mean has a standard error of spread over the square root of the sentence count: spread 8 and 100 sentences gives about plus or minus 1.6 words at 95%.
- No single piece may dominate. If one sample holds over about 40% of a set's words, report the set with and without it (convention).
- If the between-sample spread of a rate is wider than half its mean, the trait follows topic or situation: rate it weak or split the set.

## Length-sensitive measures

| Measure | Behaviour | Use in a profile |
|---|---|---|
| Raw type-token ratio | Falls steadily as text grows, so values from texts of different length are not comparable | Never compare across lengths. One open-source writing checker found whole-text TTR flagged every human text above about 1,900 tokens, and switched to averaging over 200-token windows |
| Classic length "corrections" (root, log and similar transforms) | In practice all such measures still vary substantially and systematically with length; in theory only a few are constant or nearly constant | Do not trust them across lengths |
| Windowed or sampled indices (moving-average TTR, MTLD, HD-D) | In one validation, MTLD was the only index not found to vary with length; HD-D was a viable alternative. A later review found that cutting every text to the same length removes the length dependence but makes the score depend on the cut length chosen | If measured: one index, one stated parameter, equal-length windows, the same for every set and the draft |
| Hand-read richness | Repeats key terms or rotates synonyms; quoted | Fine as a move trait (see [trait-catalog](trait-catalog.md)) |

Vocabulary richness separates authors much less reliably than once believed, and has marginal value for describing style; do not make a richness figure a profile row on its own. It is useful as a drift alarm: model polish raises vocabulary diversity.

## What holds across genre, topic and time

| Finding | Source type | Consequence |
|---|---|---|
| Identification accuracy was 83.5% when training and test text came from the same platform and 34.3% across blog, Twitter and Reddit text | Measured | A profile from one channel does not transfer. Keep sets per channel |
| 112 people supplied about 10,000 words each across six discourse types (emails, texts, essays, interviews and others); stylometric tools found very low stability for many features across types | Measured (2022 conference report; a later journal article describes the dataset) | Do not average across genres. Mark any cross-channel use as extrapolated |
| Authors' stylometric differences line up with differences in register, so what separates writers is partly which register they habitually write in | Measured (one newspaper-columnist study) | A "voice" difference may be a register choice; compare within the same register |
| Preferred word partners and frequent word sequences are nearly disjoint between conversation and academic prose. Across six corpora, formal registers repeat less, and one- to two-word units identified authors best there, while three- to six-word sequences worked as well as short ones in informal registers | Measured | A recurring phrase is voice only inside the register where it recurs; expect fewer repeats in formal text |
| Character n-grams hold up across topics better than content-word features; topic variety in the known text improves cross-topic results; syntax helps cross-genre while lexical features help across topics; masking topic words keeps structure | Measured | Collect pieces on different topics. Trust structural habits and spelling or punctuation habits over topic vocabulary |
| Low-commitment epistemic forms (the way a person says "I'm not sure") stayed steadier across genres and twelve years than other discourse features, in nine speakers of one language | Measured, small | Hypothesis: the forms of hedging travel better than their rate. Verify with the author's samples |
| Language-use dimensions, function-word categories among them, were internally consistent within people across diaries and writing assignments, with modest effect sizes against personality measures | Measured | Moderately reliable; do not over-read small differences |
| With age people use more positive-emotion words, fewer self-references and more future-tense verbs, across 3,000 participants and ten authors over five centuries | Measured | Pieces from years apart blur a profile. Prefer the last year or two, or split by date |
| Markers must be reliable (stable within a writer) and valid (distinctive between writers), and sampling the linguistic data is harder than it looks | Measured, argued | Sample the same genre, topic range and period as the target; say what the set cannot cover |
| Zero-shot imitation still scored on attribution tests, driven by overlap of topic and content | Measured | A draft that reuses the samples' topic can look "in voice" to a classifier; judge style rows, not topic |

## Machine-assisted and edited text

| Finding | Source type | Consequence |
|---|---|---|
| Three frontier models rewriting 300 personal narratives all moved 13 style markers the same way: fewer function words and first-person pronouns; more vocabulary diversity, longer words, more elaborate punctuation; texts converged. A prompt asking to preserve voice cut the size of the shift by about a third and kept its direction | Preprint, 2026 | A model-polished sample is not the author's. A draft "in voice" must be checked for lost "I", contractions, short words and plain punctuation |
| Heavy assistant rewriting lowered authorship attribution by up to 66.5 percentage points on blogs and workplace email, much less on topic-heavy news; rewritten messages may also dodge AI-text detectors | Preprint, 2026 | Heavy rewriting erases the author signal; ask whether any assistant touched a sample |
| Machine editing leaves a smaller, less consistent trace than machine generation (small rise in lexical diversity, fall in some features) | Peer-reviewed, 2026 | Do not rely on detection. Ask the author |
| People co-writing with an instruction-tuned model wrote essays more like each other's; the base model did not do this | Measured (2024) | Treat assistant-touched text as homogenised |
| AI suggestions pulled writing toward Western styles, in a 118-person US and India experiment | Measured | Suggested text carries the model's norms, not the writer's |
| A 2026 journal briefing on 880,000 texts reported less varied writing after chatbots spread (abstract only read) | Summary | Supports the screening rule; adds nothing numeric |
| Models built on purely human or purely machine text do worse on text written jointly in human and AI sessions; classifiers built on authorship embeddings did best | Measured | Mixed-author text cannot be split by feel |

Screening consequences are in the [sampling guide](sampling.md#exclusions). A sample is clean when the author says they wrote it without assistant rewriting; text published before late 2022 cannot have come from current assistants.

## Imitation limits

A 2025 study of more than 400 real authors and over 40,000 generations per model found that models approximated news and email style but struggled with informal blog and forum writing, defaulted to a generic average tone, stayed easy to detect as machine text, and gained little from more demonstrations. Few examples beat none, but the gains flatten.

- Treat the profile as constraints to verify, not as a prompt that will be obeyed. Run `check` on the draft against measured rows.
- For informal authors lean on structural rows (openings, rhythm, layout) and the never-use list; fine lexical habits are the ones models miss.
- Pasting more of the same sample does not add information; add pieces from other topics instead.
- Models tend to over-polish toward a generic register, so the common failure is flattening. Overshooting a few salient markers when told to be distinctive is also seen in practice (practitioner observation, not measured here).

## Checking a draft against a profile

1. Measure the draft with the same tool and settings as the set. Under a few hundred words, rate traits are "not testable".
2. Compare to the per-sample range of the set, not to its mean. Inside the range is a match; a little outside is a note; far outside is drift.
3. For rates with few events, use the counting table. Two contractions in 500 words against a set that predicts about 15 is drift; one semicolon in 500 words against 0.5 per 1,000 is not.
4. Read for the machine direction listed above (lost "I", fewer contractions, longer words, extra punctuation, uniform paragraphs).
5. Read for rows the profile lacks: lines that would read the same under any author's name carry no voice.
6. A trait under its floor is reported as "not testable", not as a pass.
