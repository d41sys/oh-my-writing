Load when: you need to find the right pattern file for a candidate, decide what to check first, or audit by reading without the scanner.

# Pattern catalog

Every entry is a signal to inspect, not a rule to enforce. A pattern becomes a finding only after you have read the sentence, checked the genre (see [genre calibration](genre-calibration.md)) and compared it with the author's own samples. The lexical entries are English only; for other languages use the structural, evidence and preservation checks and say that word lists do not transfer.

Fix principle for all entries: subtract, or restate the point from the author's material. If the sentence needs a fact the text does not contain, leave the span as written or cut it, and put the question to the author in the reply; in `edit` and `rewrite` mode no marker goes into the text itself. A `detect` report is author-facing, so there a fix may name the question as `[ASK AUTHOR: ...]` or `[VERIFY: ...]`. Do not swap one stock word for another; that hides the symptom and keeps the emptiness.

Scanner names appear in parentheses where `scripts/slop_scan.py` has a matching check. Entries marked "found by reading" have no scanner check.

## Contents

- 1. Where each kind of candidate lives
- 2. Priority order
- 3. Evidence tags
- 4. Reading rules

## 1. Where each kind of candidate lives

| Candidate | File | Scanner family |
|---|---|---|
| Chat wrappers, leaked markup, placeholders, tracking parameters, invented or broken references | [residue](catalog-residue.md) | residue |
| A stock word, inflated verb, evaluative adjective, reviewer praise, era word list | [vocabulary](catalog-vocabulary.md) | lexical |
| An opener, transition, announcement, performed reaction, question, "not X but Y" or reveal | [framing and contrast](catalog-framing-contrast.md) | framing, contrast |
| Importance claims, promotional wording, vague sources, hedges, invented specifics, noun-heavy style | [puffery and attribution](catalog-puffery-attribution.md) | puffery |
| Rhythm, triads, repeated shapes, endings, headings, bullets, bold, dashes, symbols | [structure, endings and formatting](catalog-structure-format.md) | rhythm, ending, format |
| Paper, review, marketing, social, email, reply, fiction, docs or commit text, reference article | [genre tells](catalog-genre-tells.md) | framing (`academic-opener`) |
| Whether a sign is reliable, authorship questions, detectors, signals the skill refuses | [evidence and limits](evidence-and-limits.md) | none |

Load one file per candidate group, not the whole set.

## 2. Priority order

Check in this order; it matches the priority tiers in step 4 of the skill.

1. P0, credibility and residue: chat wrappers, placeholders, leaked markup, fabricated or broken references, unsupported specifics, invented claims (`residue` file, plus "reflexive specificity" and "vague attribution").
2. P1, reader trust: staged contrasts and reveals, significance inflation, vague attribution, era openers, formulaic closers, stacked stock words.
3. P2, polish: dash density, cadence, transitions, bold, copula swaps, hyphenation.

Inside each file, the most reliable and most frequent entries come first.

## 3. Evidence tags

An `Evidence:` line is added where measurement or an official guide changes how an entry should be used.

- measured: matched human and model text was compared in a corpus study; the line gives the rate or verdict and the generation of models studied.
- documented: a community guide built from observed cases, or an annotator study; no rate.
- opinion: a practitioner checklist with no stated method.

No `Evidence:` line means the entry rests on judgment by reading and on its cost to the reader. Some 2026 sources are vendor reports or a preprint that is not peer reviewed; the line says "vendor corpus" or "seven-model test" so you can discount accordingly. [Evidence and limits](evidence-and-limits.md) lists the results in one table and the signals this skill does not use.

## 4. Reading rules

- A cluster counts as one finding. Two stock words, one transition and one announcement in a paragraph is one paragraph-level finding with several spans.
- One weak sign (curly quotes, one dash, one transition) is rarely worth touching; several independent signs in one passage justify an edit.
- A pattern that the author uses in their own samples is voice. A pattern that is the field's exact term is not a finding.
- Say what the pattern costs the reader in this sentence. Never claim or imply who wrote the text.
- When measurement shows a famous sign is weak in a given genre, still fix it if it costs the reader, but do not cite it as a sign of anything.
