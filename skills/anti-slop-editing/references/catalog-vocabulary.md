Load when: the candidate is a word or short stock phrase (showy vocabulary, inflated verbs, evaluative adjectives, reviewer praise), or you need to know which words are current, fading or unreliable.

# Vocabulary patterns

Entries follow the layout in the [pattern catalog](pattern-catalog.md): Looks like, Cost, Fine when, Fix. English only; other languages get the structural checks, not these lists. Evidence tags: measured, documented, opinion (legend in the index).

## Contents

- 1. How to weigh a word
- 2. Word lists by era
- 3. Stock vocabulary entries
- 4. Evaluative and reviewer vocabulary
- 5. Register-mismatch vocabulary

## 1. How to weigh a word

| Tier | Meaning | Use |
|---|---|---|
| A | Overrepresented in model text at several times the human rate in its era | One hit is a candidate; two in a paragraph is a finding |
| B | Plain-language weakness (inflated, vague, ornamental), not evidence of origin | Edit for clarity only when the word adds nothing |
| C | Cluster: two or more B or A words in one paragraph | Count the cluster as one finding |
| D | Density: many abstract nouns and "-ion" phrases per sentence with no concrete subject | Read the paragraph; no single word to blame |

- Word lists age fast. A 2026 study of nine models found that only 45% of the tells found in two consecutive versions of one model family were shared, and 65% of all tells belonged to one family. The most-quoted words fell sharply once named (a 2025 arXiv study), because users scrub them and vendors tune against them. Trust the reading of the sentence over a list hit.
- Authors adapt, so a clean vocabulary scan proves nothing; stale words in a text often point to an older model or to a non-native writer's textbook English, not to current tooling.
- A word the author uses in their own samples, or one that is the field's exact term, is not a finding (see [genre calibration](genre-calibration.md)).

## 2. Word lists by era

As of November 2026. Rows overlap; the same word can appear in two eras.

| Era | Words and phrases | Evidence |
|---|---|---|
| 2023 to mid-2024 | delve, intricate/intricacies, tapestry, pivotal, meticulous(ly), realm, landscape, underscore(s), showcase, garner(ed), boasts, surpass, bolster, interplay, testament, vibrant, crucial, commendable, noteworthy, groundbreaking, advancements, aligns, comprehending | measured: in 2024 biomedical abstracts, "delves" ran 28 times its expected rate, "underscores" 14 times and "showcasing" 11 times; reviewer prose used "meticulous" 35 times and "commendable" 10 times more |
| 2024 to 2025 | highlight(ing), showcasing, enhance/enhancing, fostering, emphasizing, align with, comprehensive, valuable, potential, findings, insights, notably, particularly, additionally, exhibited; fiction-leaning camaraderie, palpable, amidst, solace, fleeting, unravel, grapple, ignite, cacophony, unspoken | measured: in continuations of human text, a 2024 GPT model used "camaraderie", "tapestry" and "intricate" over 100 times the human rate; "tapestry" appeared in about 1 in 4 outputs |
| 2025 to mid-2026 | notability and source-type framing, "emphasizing", "highlighting", identification phrasing ("is identified as") | documented by an editors' guide as most common in tools released in that window |
| Mid-2026 on | dependable, practical, meaningful, steady, deliberate, thoughtful, measured (as praise); incredibly, profound, immense, remarkably, "absolutely essential"; quietly, load-bearing; "matters because" | measured on a 100,000-article corpus (up to 59 times the human rate for "dependable"); the "quietly" and "load-bearing" group held up in a 7-model test but appears in only about 1% of human replies, so it is rare on both sides |
| Model-specific | one family favours formal transitions ("furthermore", "ultimately this"); another favours superlatives ("the single most", "the most powerful", "is genuinely"); another favours "in addition", "need not", "does not establish"; one chatbot favours causal, empirical, correlate | measured for the first three; the last is documented only |

Human text leans the other way: first person, direct address ("you can't"), casual qualifiers ("pretty", "sort of"), small anecdotes, plain verbs (used, tried, wrote) and plain "is"/"has" (measured on the 2026 corpus and in the editors' guide). Exclamation marks and parenthetical asides ran far higher in human articles.

## 3. Stock vocabulary entries

### Showy stock vocabulary (`delve`, `tapestry`, `pivotal`, `intricate`, `showcase`, `foster`, `unveil`, `embark`, `beacon`, `meticulous`, `nuanced`, `paramount`, `underscore-verb`, `multifaceted`, `groundbreaking`, and similar)
- Looks like: "delves into the intricate tapestry of", "fosters a pivotal shift", "meticulously crafted".
- Cost: the reader meets a flourish where a fact should be; trust drops with each one.
- Fine when: the literal sense applies (a tapestry on a wall, foster care, a real unveiling), the author's samples use the word, or it sits in a title or quotation.
- Fix: use the plain verb or noun ("examines", "encourages"), or cut the clause if it adds nothing.
- Evidence: measured (Tier A in 2023 to 2025 text); the strongest single group on the biomedical and peer-review corpora; declining since 2025.

### Inflated verbs for "use" (`leverage-verb`, `harness-verb`, `utilize`, `inflated-verb`: facilitate, streamline, empower, elevate, underpin)
- Looks like: "leverages advanced techniques to harness data".
- Cost: longer, vaguer, and hides who does what.
- Fine when: the word is the field's exact term (financial leverage, a test harness, a harness for a climber, facilitation in a workshop sense).
- Fix: "uses", "applies", "runs on"; name the technique.
- Evidence: measured (a mid-2026 word group included "leverage"); opinion for the rest.

### Soft-compliment adjectives (`seamless`, `holistic`, `robust`, `comprehensive`, `cutting-edge`, `world-class`)
- Looks like: "a seamless, robust, comprehensive solution".
- Cost: praise without evidence. A reader cannot check "robust" but can check "survives a node failure without data loss".
- Fine when: the term is technical and defined (robust standard errors, seamless session migration, comprehensive test suite with a stated scope).
- Fix: replace the adjective with the property it claims, or the measurement behind it.
- Evidence: measured for "seamless", "comprehensive", "robust" (reviewer prose and biomedical excess words); opinion for the marketing set.

### Cluster words (`tier2-word`: crucial, vital, notably, particularly, enhance, insights, valuable, effectively, highlight, various, diverse, essential, robust, comprehensive, ecosystem, significant)
- Looks like: one paragraph holding "crucial insights", "valuable", "effectively enhances", "various".
- Cost: each is fine alone; together they signal filler and flatten emphasis.
- Fine when: only one or two appear in a long section, each carries a real distinction, or "significant" has its statistical sense.
- Fix: keep the one that carries meaning; state the rest as facts. Treat the cluster as one finding, not four.
- Evidence: measured as a group (several rank among the top excess words in 2024 abstracts).

### Figurative landscape and journey words (`realm-landscape`: landscape, realm, journey, navigate the complexities, roadmap, toolkit, quest)
- Looks like: "navigating the evolving landscape of modern work".
- Cost: places a metaphor where the topic should be named.
- Fine when: literal (a landscape photo, a legal realm), or a deliberate image in creative writing.
- Fix: name the actual field, problem or process.
- Evidence: measured ("landscape", "realm"); expert annotators listed the rest as giveaways (documented).

### Stock phrases from reader checklists (found by reading)
- Looks like: "paving the way", "a testament to", "packs a punch", "weaving", "in a world where", "when it comes to", "cautionary tale", "simple yet powerful", "the rise of", "it's crucial to", "remember that".
- Cost: each phrase fits any topic, so it fills space instead of informing. Expert readers who use chat tools often named these as cues (documented by an ACL 2025 annotator study).
- Fine when: a real quotation, or the phrase is literal in context.
- Fix: delete the phrase and keep the claim; name the actual consequence in place of "paving the way".

### Density phrases (found by reading)
- Looks like: "an emerging sector", "the integration of", "at the intersection of", "community-driven", "designed for long-term" repeated across a short text.
- Cost: abstract noun phrases carry the sentence and no one acts; none is a tell alone, the density is.
- Fine when: a technical field where the noun phrase is the term of art.
- Fix: put a concrete subject and verb in the sentence ("teams integrate X with Y").
- Evidence: opinion; related measurement: instruction-tuned models used nominalizations 1.5 to 2.1 times the human rate (see [puffery and attribution](catalog-puffery-attribution.md)).

## 4. Evaluative and reviewer vocabulary

### Evaluative adjectives and intensifiers (found by reading)
- Looks like: "a dependable, practical and meaningful approach", "incredibly profound", "remarkably", "absolutely essential", "a deliberate, steady process".
- Cost: rates the thing without describing it; two or three in a paragraph read as vendor praise.
- Fine when: a source or measurement stands next to the adjective, or a review that needs a verdict says what it rests on.
- Fix: replace the adjective with the observed property or delete it.
- Evidence: measured (mid-2026 corpus; the adjective set differs by model family, so do not treat any single one as universal).

### Reviewer-praise stacks (found by reading)
- Looks like: "a commendable and meticulous study with an innovative, versatile and invaluable framework", "ingenious", "laudable", "lucid", "undeniably", "methodically", "effortlessly".
- Cost: generic praise gives the authors nothing to act on and no sign the reviewer read the paper.
- Fine when: each adjective is followed by the specific result or method it refers to.
- Fix: name the strength and where it appears ("the ablation in Table 3 isolates the effect of the filter"). For peer review, point to the section; do not invent a strength.
- Evidence: measured on ICLR 2024 reviews (several adjectives rose 9 to 35 times after late 2022); overuse correlated with late submission, low reviewer confidence and absence of citations.

### Gratuitous universal quantifiers (found by reading)
- Looks like: "universally recognised", "always the best choice", "every team needs", "nobody talks about".
- Cost: an unsupported absolute that one counter-example breaks.
- Fine when: the claim really is universal and the text shows it (a definition, a law).
- Fix: scale to what the source supports ("most teams in the sample"); never invent the figure.
- Evidence: opinion; one mid-2026 word group included "universally".

## 5. Register-mismatch vocabulary

### Fiction-leaning mood words in factual prose (found by reading)
- Looks like: "an unspoken tension", "a palpable sense of", "amidst the chaos", "a fleeting moment", "unravel the story", "grapple with".
- Cost: sentimental colour in a report, news item or abstract signals an overwritten text; the same words are ordinary in fiction.
- Fine when: fiction or a literary essay, where the author's samples use them.
- Fix: state the event or condition plainly; keep emotion only if the source reports it.
- Evidence: measured (2024 continuations of non-fiction text used these at 25 to 160 times the human rate).

### Academic filler verbs and phrases (found by reading)
- Looks like: "bolster", "delineate", "elucidate", "accentuate", "traverse", "perpetuate", "myriad", "plethora", "pertaining to", "prior to", "in light of", "with respect to" used by habit.
- Cost: formality for its own sake; plain words say the same in fewer syllables.
- Fine when: the venue's style or a precise meaning requires it (elucidate a mechanism, prior to in a protocol sequence).
- Fix: use "support", "describe", "explain", "about", "before", "given".
- Evidence: opinion (a writers' list of AI-flavoured academic words); partly overlaps measured excess words.

### Moral and personified adjectives on data or objects (found by reading)
- Looks like: "an honest shape", "assumptions that stop being true", "the data tells us", "a humble model".
- Cost: sometimes plain imprecision, sometimes metaphor; hides the property being claimed.
- Fine when: obvious metaphor in an essay.
- Fix: check the meaning; replace with a property the text supports (calibrated, no longer holds).
