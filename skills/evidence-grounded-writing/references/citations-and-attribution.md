Load when: checking references or quotes, auditing whether each citation supports its sentence, replacing vague attribution, quoting or paraphrasing a source, crediting data, code or AI help, marking secondary sources, or deciding what a citation must do.

# Citations and attribution

A citation is a promise: "the support for this sentence is here, and I looked." Every rule below protects that promise. Failure types and their measured rates are in [citation-errors-and-fabrication.md](citation-errors-and-fabrication.md); source ranking, fact-check method and synthesis are in [sources-and-synthesis.md](sources-and-synthesis.md).

## Contents

- 1. Integrity rules
- 2. What the citation is doing
- 3. Replacing vague attribution
- 4. Quotes, paraphrase, data and other attribution
- 5. Citation markers and placement
- 6. Bibliography checks (when a reference list exists)
- 7. Auditing the citations in a draft
- 8. Writing the marker text

## 1. Integrity rules

1. **Cite what you read.** Only cite a source that was opened and read at the relevant passage. A title, an abstract, a search snippet or a model's memory is a lead to follow, not evidence.
2. **The citation supports this sentence.** Check the exact claim against the exact passage (page, section, table). A real paper cited for a claim it never makes is a misattribution, as bad as a fake paper, and far commoner: in audits about one in six citations misstated its source. Check the setup too: does the cited experiment address what the sentence says, or only mention the topic?
3. **Never write a reference from memory.** Do not produce authors, titles, venues, years, volumes, DOIs, arXiv numbers or URLs that were not in the supplied material or checked in a real lookup. When a source is needed and not available, the text states the gap plainly ("The material gives no source for this.") or drops the sentence, and the author-facing notes carry `[VERIFY: find a source showing <what it must show>]` or, if the author probably knows it, `[ASK AUTHOR: source for <claim>]`. Do not substitute a similar-looking real source for one you cannot confirm.
4. **Know the fabrication patterns.** Real author names on an invented title; a plausible title with the wrong venue or year; a correct paper with the wrong identifier; a well-formed identifier that resolves to a different paper; a real topic with a nonexistent identifier; preprint and published version merged into one entry; placeholder or truncated author lists; a real author list with a name dropped or reordered; a quote or number that appears nowhere in the source. The harmful errors look plausible. Detection steps and rates are in the errors file. A reference missing from an index is not by itself one of these patterns (section 7, item 7).
5. **Secondary citation is marked.** When you only saw a claim reported inside another document, cite that document and say so ("reported in X"; "as cited in X"). Prefer to find and read the original; a claim with no traceable origin is unsupported however often it is repeated.
6. **Prefer the original and the final version.** Cite the study that produced the result, not a review of it, unless the review is itself the support. Label preprints; if a published version exists, check that the claim holds and cite that. Check key sources for corrections, expressions of concern and retractions (errors file, section 4); a retracted article keeps its DOI.
7. **Quotes are exact** (section 4).
8. **Citations do not prove by count or prestige.** Ten citations in one bracket do not make a claim stronger; one precise source usually does. Do not choose sources by venue prestige or recency quota instead of fit.
9. **Cite what materially contributed.** Data sets, software and prior ideas that the work really used or builds on get credit. Self-citation needs the same relevance as any other.
10. **Machine checks are not human verification.** A script can confirm an identifier is well-formed or a number appears in a file. A person (or the author) must confirm the source says what the sentence says.
11. **Three separate gates.** Existence (the work is real), metadata (authors, title, venue, year, identifier match the record) and claim support (the cited passage backs this sentence) are different checks. Passing one says nothing about the next, and a citation is done only when all three pass or the gap is marked.
12. **Verification lives in the record, not the prose.** Do not write "all citations verified" or similar reassurance into the document. Say in the report which citations were opened and which were not.
13. **Do not have a model generate or format references.** Retrieve entries from a reference manager or an authoritative record and check each by hand. Venues now treat an unchecked invented reference as misconduct, and authors answer for every reference whatever tool produced it (errors file, section 5). When citing a preprint, check whether a published version exists and prefer it; otherwise cite the current version without a version suffix.

## 2. What the citation is doing

Know the function; it tells you what to verify.

| Function | The citation shows | Check |
| --- | --- | --- |
| Background | Where an idea or fact came from | Is it the origin or a credible account of it? |
| Method or tool | What was used (software, dataset, protocol) | Exact version or release when it matters for reproducing |
| Baseline | What was compared against | The exact implementation or numbers used, and their provenance |
| Support | An independent result agrees | Same question, comparable conditions, not only the same topic |
| Dispute | A claim being challenged or qualified | The challenged claim is represented as the author actually made it |
| Data or material | Where an input came from | Identifier, version and licence; see section 4 |

## 3. Replacing vague attribution

Vague attribution points at authority without giving the reader a way to check.

Patterns: "studies show", "research suggests", "experts say", "many believe", "it is widely known", "critics argue", "industry observers", "some say", "scientists have found", "it has been shown", "according to reports".

Resolve each in this order:

1. **Name it.** Who, in what, when: "A 2021 randomized trial in 312 adults (Rao et al.) found...". Use only details that are in the source.
2. **Narrow it.** If you can only support part, claim the part: "One of the interview participants said...".
3. **Ask it.** If the author knows the source exists but has not supplied it: leave the sentence out of the reader's text (or say plainly that no source is given) and put `[ASK AUTHOR: which study?]` in the reply and `open-questions.md`.
4. **Cut it.** If neither the author nor the material can name a source, remove the claim or convert it into the author's own opinion with first-person ownership ("In my experience..." only if the author said so).
5. **Keep it** when the plural refers to a list that follows immediately ("Three audits found... [1][2][3]") or when the sentence is a plainly marked summary of a cited set.

Anonymous validation ("customers love it", "teams report big savings") needs the same treatment: a named customer with permission, a survey with count, or nothing.

## 4. Quotes, paraphrase, data and other attribution

**Quotes.**

- Word for word, with a locator (page, section, timestamp). Mark omissions with `[...]` and edits or additions in brackets. Say "emphasis added" if you add italics.
- Quote only when the wording itself matters (a definition, a strong claim, a distinctive phrase). Otherwise paraphrase.
- If you only have a paraphrase, or a quote reported in another document, do not use quotation marks around it as if it were first-hand: write "as quoted in".
- Do not cut a sentence so that it reverses the author's meaning, drops a condition or turns a hedge into a claim. A translation is marked as such and the translator named.
- Fix an obvious error in a quote only with a visible mark ("[sic]", or a bracketed correction).

**Paraphrase.**

- Restate the meaning in your own structure. Swapping synonyms into the source's sentence is still the source's text: quote it or rewrite it.
- A paraphrase keeps the source's strength, scope, numbers and hedge (claim-strength section 5). Use a reporting verb that matches the source, never one level up.
- Cite at the paraphrase, in the same sentence.

**Opinion and fact.** Attribute opinion to its holder ("according to the minister"), not to "it is said". Pick speech verbs that carry no judgment ("said", "wrote", "reported"): "admitted", "claimed", "insisted" add the writer's stance. A named group ("researchers at X") needs the study behind it.

**Data, code and materials.**

- A dataset: creators, title, version, publisher or repository, a persistent identifier (DOI or similar), access date, licence. Principles for data citation (a 2014 joint declaration): data are cited like other works, with credit to creators, a unique persistent identifier, enough detail to find the exact version, and a landing page that outlives the project. Biomedical-editors guidance also asks for persistent identifiers.
- Software: name, version or commit, URL or DOI.
- A figure or table reused from another work: permission where needed and a credit line; "adapted from" for changes. Your own computation from someone's data is "computed from X's data", not "X reports".
- Prompts and model outputs: model name, version or date, settings.

**Unpublished and personal sources.** Personal communication, interviews and unpublished observations need the source's written permission; give name, date and medium. Biomedical-editors guidance says to avoid personal communication unless it is essential. Unpublished work from the author's group is cited as such, not as a publication.

**AI assistance.** AI-generated text is not a primary source and is never cited as evidence for a claim; the human author answers for the content and discloses use as the venue asks. Do not attribute a statement to a person or paper because a model said so; open the source.

**Own earlier work.** Cite it. Reusing earlier text or results without saying so misleads about what is new.

## 5. Citation markers and placement

- Put the citation after the claim it supports, within the same sentence, not at the end of the paragraph covering several claims.
- One claim, one or two best sources. Use more only when each adds something (different population, method, or a replication). Group by theme if you must cite many.
- In posts and READMEs, a direct link to the primary source works as a citation; the same truthfulness rules apply. Link text should say what is at the link.
- Use one style consistently (numbered, author-year, or links). Do not mix.
- Keep citation keys in the draft while claims are being checked; render final formatting last. A key whose source was never supplied is not left in as a placeholder: the sentence is cut or reworded as unconfirmed.
- Missing identifiers on older works are often legitimate; check before concluding a reference is wrong.

## 6. Bibliography checks (when a reference list exists)

1. Every in-text citation has an entry; every entry is cited. Compare the cited keys and the bibliography keys as two lists and name each key that is in one and not the other; matching counts prove nothing (one dropped key plus one stray key leaves the count equal). A wildcard `\nocite{*}` makes the whole bibliography the cited set. Commented-out lines and template example citations do not count as cited.
2. Entry fields come from the opened source: authors, title, venue, year, volume or pages, identifier. Re-check a suspect entry with a lookup built only from its title and first author, then compare the result with the entry field by field; reading the full entry first makes a wrong author list, year or venue look plausible. The usual errors are dropped or reordered authors, a wrong year and a wrong venue.
3. An identifier resolves to the intended work (open it; a well-formed DOI can still point elsewhere).
4. Preprint and published versions of one paper are one entry, using the published record.
5. Years are plausible and match the opened source; online and print years may differ, so use the accurate one.
6. No duplicates (same first author, year, near-identical title).
7. Prefer permanent links over shorteners and local paths.
8. A tool that finds references may propose them; the author confirms each against the source.
9. Retraction status of key sources was checked at the final version (errors file, section 4).

## 7. Auditing the citations in a draft

Use when asked "check my citations" or when a draft cites sources you were given.

1. **List every use.** For each citation number or key, write down every sentence that carries it, in full, with its line.
2. **Open the source** and find the passage, table or figure the sentence leans on. Cite the locator in your note.
3. **Judge each use on the three gates** (rule 11), in order: existence, then metadata, then support. Stop at the first failed gate. Verdicts: `supports`, `partly supports` (say what is missing), `does not support`, `cannot open`.
4. **Name the misfit** when it is not support, using the types in the errors file, section 1: topic only; widened population, setting or period; strength raised; one study as many; different number; opposite result; claim belongs to another work; first-party claim as independent.
5. **Choose one action per use.** `keep`; `fix` (metadata only); `replace` (right paper, wrong use: rewrite the sentence to what the source establishes, or ask for a source that does back it); `remove` (nonexistent or unsupportable). Report each use on its own line using the citation as written, for example `[2] line 4: the sentence says X; the source (section 3) says Y -> does not support -> narrow to Z`. Do not bury a failing citation in a summary count.
6. **Frozen bibliography.** If the reference list cannot change, the fix is in the sentence: soften it until it claims only what the source establishes, or drop the in-text citation and rephrase or mark it.
7. **Candidate lists.** When you propose references, tag each `verified` (say how), `unverified`, `pending` (a lookup failed; not the same as fabricated) or `malformed`, and keep unverified ones visible instead of dropping them. Treat two records as the same paper only when the title closely matches, the first author matches, the year matches or the difference is explained, and an identifier matches. Absence from one index (arXiv, DBLP, Crossref) is not evidence of fabrication: reports, blog posts and proceedings pages are often not indexed. Call a reference fabricated only when its own link or identifier is dead or points to something else and a general web search also finds nothing; until then it stays `unverified` or `pending`.
8. **A clean audit is bounded.** Say which citations were checked against which files. An unopened source stays `needs-check`; never mark it fine because it looks plausible.

## 8. Writing the marker text

Only three marker kinds are used, and they live in author-facing places: the ledger, the findings, the reply, `open-questions.md`, or a draft the author asked to edit. Reader text never carries them; there the gap is stated as a fact about the material or the sentence is left out. `[ASK AUTHOR: ...]` means the author knows or decides it (their measurement, a source they probably have, intent). `[VERIFY: ...]` means a source exists or must be found and checked. `[UNTESTED]` means a command or step nobody ran. When you edit text that carries any other placeholder spelling (a to-do tag, a citation-needed tag, a confirm tag), convert it to one of the three in the author-facing notes and fix the reader text.

| Situation | In the reader's text | Marker in the reply and `open-questions.md` |
| --- | --- | --- |
| Source needed, the author probably has it | cut, or "The material gives no source for this." | `[ASK AUTHOR: source for <claim>]` |
| Source needed, none supplied, a lookup is the next step | cut, or "No source is given for this." | `[VERIFY: find a source showing <what it must show>]` |
| Source exists, not opened | what the author supplied about it, labelled as not read | `[VERIFY: open <source> and confirm <exact point>]` |
| Only seen secondhand | `(as reported in <source>)`, a real citation form | none |
| Source retracted or under an expression of concern | the claim cut or the source replaced; if the retraction is the topic, say it was retracted | `[VERIFY: replace retracted source for <claim>]` |
| High-stakes statement | what the supplied source says, attributed to it | `[VERIFY: qualified source for <statement>]` |
| Command or code in the text was not run | say it has not been run, or omit it | `[UNTESTED]` |
