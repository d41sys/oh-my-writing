Load when: a citation looks wrong, a reference may be invented or AI-generated, a source may be retracted, corrected or only a preprint, a claim arrives through a chain of citations, or you need the failure types and rates before auditing a reference list.

# Citation errors, fabrication and retraction

Citations fail in four ways: the source does not say it, the source is not what the entry claims, the source was passed along without being read, or the source no longer stands. The checks and verdicts are in [citations-and-attribution.md](citations-and-attribution.md); this file lists the failures and how often they occur.

Tiers: **measured** = counted in audits or experiments; **official** = publisher, venue or standards-body policy; **model** = estimate from a simulation, not a count.

## Contents

- 1. Citations that do not support the sentence
- 2. Secondary citation and citation chains
- 3. Fabricated and AI-generated references
- 4. Retracted, corrected and preprint sources
- 5. Venue and publisher rules (as of November 2026)

## 1. Citations that do not support the sentence

Rates (measured): quotation errors, meaning a statement the source does not back, ran at 25.4% (11.9% major) in a 2015 audit and 25% in 250 citations from general-science journals in a 2020 audit; a 2025 pooled analysis of 46 studies and about 32,000 quotations found 16.9% incorrect (95% CI 14.1 to 20.0), 8.0% major, with no improvement over time. Plan on one in six citations needing a fix, one in twelve needing the sentence rewritten.

| Failure | Spot it by | Smallest honest rewording |
| --- | --- | --- |
| Topic-only match | The source covers the subject but the passage does not make this claim | Cite for what it covers, or cut the claim |
| Strength raised | "may", "suggests", "associated" in the source; "shows", "causes" in the text | Use the source's verb and tier (claim-strength sections 3 and 5) |
| One study written as many | "studies show" cited to one paper | "One study (n = 312) found" |
| Population, setting or period widened | Source is mice, adults, one country, one year | Keep the scope the source states |
| Number or unit differs | The figure comes from another table, subgroup, model or version | Use the exact table value with its condition |
| Opposite or null result | Source reports no effect or a reversal; text uses it as support | State what it found, or drop the citation |
| Claim belongs to someone else | The cited text quotes or reviews another work for the claim | Cite the original, or write "reported in" |
| Introduction statement used as evidence | The cited claim is a background remark in the source, with its own reference | Follow the reference to the paper that produced it |
| Citing an abstract or snippet | Only the abstract was read | Open the full text, or mark "abstract only" |
| First-party claim as independent | Vendor page or self-run benchmark cited as proof | "According to the vendor..." |
| Selective quotation | An extract that reverses or drops a condition | Quote with the condition, or paraphrase fairly |
| Wrong version | Preprint and published version differ on the cited point | Check the published text and cite it |
| Decoration | Bracket of many citations for one claim; none matches closely | One or two precise sources |
| Refuted claim still cited as true | Later large studies contradicted it | Cite the correction or say it is disputed (measured: contradicted claims keep being cited for years) |
| Self-citation without fit | A self-cite where no other source would be chosen | Same relevance test as any citation |

How to find them: open the cited passage, read the sentence's exact claim against it, and judge the three gates (existence, metadata, support).

## 2. Secondary citation and citation chains

- Copying a reference from another paper's list is how misprints and wrong claims spread; a model of misprint propagation estimates that only about a fifth of citers read the original (model estimate, not a count). A wrong volume or year repeated across papers is a copying signal.
- A 242-paper analysis of one scientific claim (measured) found three distortions: bias (supporting papers cited far more than refuting ones), amplification (papers with no data of their own increasing belief by citing each other), and invention (a hypothesis turned into fact through citation alone, without any supporting data).
- A famous decimal-point error about iron in spinach lasted for decades through repeat citation; the case shows that a number with no traceable first source is unsupported however often it is repeated.
- Responsible-referencing guidance (opinion, 2018) says to cite the work you used, read what you cite, avoid citing only for authority, and check that the original found what is being attributed.

Handling:

1. Trace the claim backward until a source reports a measurement or a derivation. Keep the chain in the note.
2. If the chain ends in an opinion, an uncited statement or a source that cannot be opened, the claim is unsupported: narrow it ("X is commonly stated that...") only if the author wants the claim as folklore, otherwise cut it or ask.
3. Cite the original. If only the secondary was read, write "as reported in" and cite that source.
4. Repeats are not independent. Count origins.

## 3. Fabricated and AI-generated references

Measured rates:

| Study (year) | Setting | Result |
| --- | --- | --- |
| Walters and Wilder (2023) | 84 short literature reviews on 42 topics, 636 citations from two chat models | 55% (older model) and 18% (newer model) fabricated; of the real ones 43% and 24% had substantive errors; 70% of the newer model's book-chapter citations were fabricated; fabricated entries often reused real journal names |
| Bhattacharyya et al. (2023) | Medical writing with a chat model | Of the references that were real, 87% had at least one error |
| Linardon et al. (2025) | A later model, mental-health literature reviews | 19.9% of 176 citations fabricated; 45.4% of the 141 real ones had errors, mostly wrong DOIs; fabrication was higher on less familiar topics (28-29% versus 6%) |
| Accepted conference papers (2026 analysis of the 2025 programme) | Scan of accepted papers | 100 hallucinated citations in 53 accepted papers (about 1% of the programme) that had passed several reviewers |

Shape of a fabricated entry (a taxonomy from the conference analysis; every case showed compound failures):

| Type | Share | What it looks like |
| --- | --- | --- |
| Total fabrication | 66% | Plausible authors, title and venue; no such paper exists |
| Partial attribute corruption | 27% | A real paper with a changed author list, title, year or venue |
| Identifier hijacking | 4% | A valid DOI or arXiv ID that resolves to a different paper |
| Placeholder | 2% | Template author or title text left in ("Doe, J.", "Title here") |
| Semantic | 1% | Real work cited for a claim it cannot make |

Detection, in this order:

1. **Resolve the identifier** at its registry (DOI at doi.org or Crossref; arXiv ID at arXiv; PubMed ID at PubMed). Compare the returned title, first author and year with the entry. A resolving ID is not a match until they agree.
2. **Search by title and first author only**, not the full entry; compare the result with the entry field by field. Reading the full entry first biases the match.
3. **Check the venue's own contents**: the volume, issue or proceedings listing should contain the paper. A real journal and a real year with no such paper in them is the commonest fabrication shape.
4. **Look for corruption signals**: authors who never co-wrote; page ranges, volumes or issues that do not exist for that year; a very generic title; a DOI prefix that belongs to another publisher; "et al." or initials inside the author field; a book chapter with no editor or publisher.
5. **Then judge support**: a real work still has to back the sentence (section 1).
6. **Grade the result**: `verified` (identifier and fields agree), `corrupted` (real work, wrong fields; fix from the record), `unverified` or `pending` (a lookup failed or the work is not indexed; say so), `fabricated` (the identifier is dead or points elsewhere and a general search finds nothing).

Limits:

- A model asked "is this citation real?" is unreliable; the lookup, not the model's answer, is the evidence. Likewise a model's reformatted entry has to be re-checked against the record.
- Absence from one index is weak evidence. Reports, theses, blog posts, non-English journals, old works and proceedings pages are often not indexed; these stay `unverified`, not `fabricated`.
- Fabrication rises on narrow, specialised or recent topics, exactly where a lookup is also less likely to find the real work. Treat a thin result as `pending` and ask.
- Do not name an author as having fabricated a citation. Report the entry and the failed check.

## 4. Retracted, corrected and preprint sources

- **Check status separately.** A retracted article keeps its DOI and often its PDF, so resolving an identifier does not show retraction. Check the publisher page, the PubMed record, and the Crossref record, which carries the Retraction Watch database (made openly available by Crossref in 2023 and updated each working day; as of November 2026). Re-check at the final version of the text, since retractions arrive later.
- **Prevalence (measured).** Across 7,813 retracted papers, only 5.4% of 13,252 post-retraction citation contexts acknowledged the retraction. A falsified trial kept being cited approvingly for 11 years. Later work finds post-retraction citations come disproportionately from readers further from the field.
- **What to do.** Do not cite a retracted paper for the claim it supported. Replace the source, or cut the claim. A retracted paper may be cited when the text is about the retraction, and then the retraction is stated. An expression of concern or a correction means the cited number or claim must be checked against the corrected text. Retraction aims to correct the record; do not infer misconduct from a notice, and describe only what the notice says.
- **Preprints.** Label a preprint as one. If a published version exists, check that the cited claim survived review and cite the published version; a mismatch between preprint and published numbers is a finding. Say "preprint, not peer reviewed" in text where the claim carries weight. Cite the current preprint version only if nothing is published.
- **Abstracts, conference posters and "in press".** Cite the published article over a meeting abstract. "In press" is for accepted work only; "submitted" or "under review" is unpublished and needs the author's permission to cite.
- **Corrected data.** A source updated after you read it (a dataset release, a living guideline) needs its version or access date.

## 5. Venue and publisher rules (as of November 2026)

Checked on the official pages on 25 November 2026. Facts change; re-check before telling an author what a venue requires.

| Body | Rule |
| --- | --- |
| A major ML conference, 2026 handbook | Authors are responsible for all text, figures and references; hallucinated citations violate the code of conduct; language models cannot be authors; the paper checklist is required |
| A major ML conference, 2026 policy posts | A hallucinated reference is an ethics violation and can lead to desk rejection; use of language models must be disclosed; authors answer for generated content |
| Biomedical-editors recommendations | Authors must be able to attest that each reference supports its statement; verify against PubMed or the original; do not cite retracted articles except to discuss the retraction; prefer published articles to abstracts; label preprints; "unpublished observations" and personal communications need written permission and are avoided unless essential; give persistent identifiers for datasets; avoid predatory journals; AI-generated text is not an acceptable primary source and humans answer for AI-assisted content |
| Retraction guidance (2025 version 3) | Retraction corrects the literature and is not a punishment; an expression of concern is used when evidence is inconclusive |

A reference written by a model and never checked is a policy breach at these venues, not a formatting slip.
