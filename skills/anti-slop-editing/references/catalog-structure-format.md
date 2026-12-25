Load when: the candidate is about shape rather than words: rhythm, triads, repeated paragraph shapes, endings and closers, headings, bullets, bold, dashes, quotes, symbols or emoji.

# Structure, endings and formatting patterns

Entries follow the layout in the [pattern catalog](pattern-catalog.md): Looks like, Cost, Fine when, Fix. Evidence tags: measured, documented, opinion (legend in the index). Scanner hits in section 1 are always weak; the shape is found by reading.

## Contents

- 1. Rhythm and shape uniformity
- 2. Formulaic endings
- 3. Formatting and typography

## 1. Rhythm and shape uniformity

### Reflexive triads (found by reading)
- Looks like: "fast, reliable, and scalable"; three parallel items where the content has two or four.
- Cost: the rhythm decides the list, not the facts.
- Fine when: there really are three things, or the triad is a deliberate rhetorical choice.
- Fix: keep the items the source supports; state what each does.
- Evidence: measured. Triads ran about 4 times the human rate in a large vendor corpus and 3.3 times in a seven-model test, the one tell that held in every model; about 1 human reply in 10 still contains one, so a single triad proves nothing.

### Same-opener and fragment runs (`same-opener-run`, `fragment-run`)
- Looks like: four sentences starting "We..."; "Fast. Cheap. Reliable. Done."
- Cost: a drumbeat that replaces argument.
- Fine when: instructions, dialogue, poetry, parallel structure the author chose. A run is not a sign of model origin: on the HAP-E corpus (human texts and 2024-model continuations of the same openings), human prose had more same-opener runs than GPT-4o and fewer than Llama 3, and staccato fragments were more common in 2026 human forum replies than in model replies, so report a run only for what it does to the reader.
- Fix: combine related sentences, or reorder so each starts from what it adds.

### Unlinked statements (found by reading)
- Looks like: "The new boiler uses less gas. It costs more to service. The fuel bill also leaves out servicing. A landlord must compare total costs." Each sentence is whole and true; none says what it does to the one before.
- Cost: the reader has to rebuild the reasoning, and the paragraph sounds clipped.
- Fine when: steps, reference entries, a deliberate pair of short sentences, or facts related only by order.
- Fix: say the relation the text already implies: "The new boiler uses less gas, but it costs more to service. The fuel bill does not show this, because it leaves servicing out, so a landlord must compare total costs." Facts with no stated reason can still be joined by time, place or subject. Add no cause the text lacks; vary the joins, and leave some sentences short.
- Evidence: opinion.

### Uniform sentence length (`uniform-length-run`)
- Looks like: four or more consecutive sentences within a fifth of the same length.
- Cost: monotone cadence tires the ear.
- Fine when: reference text, legal text, or any register where evenness is the norm.
- Fix: read aloud; vary only where repetition is accidental. Keep deliberate repetition and rough edges.
- Evidence: measured and consistent but modest. Sentence-length variation was lower in model text on three corpora (median coefficient of variation 0.40 to 0.44 against 0.65 for people on HAP-E; a lower standard deviation on a 100,000-article corpus; a standardised difference of about 0.55 in a seven-model test, rated real but weak). Words were also longer on average (5.2 to 5.7 characters against 4.9). Never use a score; the sign is a flat cadence a reader can hear.

### Synonym cycling (found by reading)
- Looks like: "the model... the system... the framework... the engine" for one thing.
- Cost: the reader wonders whether four things exist.
- Fine when: genuinely different referents.
- Fix: pick the clearest term and repeat it. Repeating a technical term is correct.
- Evidence: documented as typical of older models and of second-language writing; not a reliable sign of origin.

### Manufactured punchlines and stranded auxiliaries (found by reading)
- Looks like: "We checked every invoice. Except March's.", "The tool died; the data didn't.", "Not always. Not perfectly."
- Cost: a twist or a beat stands where the specific event should be; one is style, a repeated habit is a template.
- Fine when: one earned short sentence carries real weight, or the passage is comic or theatrical by design. A single stranded auxiliary is ordinary human style: on the HAP-E corpus it was several times more frequent in the human texts than in 2024-model continuations. Report only a habit that repeats in one piece.
- Fix: keep one if earned; turn the rest into a sentence with the actual subject and cause. Keep the scope the original claims: "every invoice. Except March's." becomes one sentence that keeps "every ... except" ("We checked every invoice except March's"), not a smaller claim such as "we missed one". If the source does not say why the exception happened, keep the original beat or cut it, and ask in the reply (`[ASK AUTHOR: why was March not checked?]`) instead of guessing.

### Colon into a forced triple (found by reading)
- Looks like: "The architecture provides: separate ports, processes, and local state."
- Cost: the colon list is shaped as three even when the content has two or four parts.
- Fine when: there really are three, or a spec table or option list is the register.
- Fix: list what the source supports and state the real count.
- Evidence: measured on HAP-E (1.6 to 2.2 times the human rate in 2024 models).

### Interchangeable paragraphs and symmetrical sections (found by reading)
- Looks like: swapping two body paragraphs changes nothing; every section has the same length and shape; every part receives equal weight and closes on a tidy line.
- Cost: no cumulative argument; the structure is a template. Human drafts usually have uneven density, with one part worked harder than the rest.
- Fine when: reference entries, FAQs, option catalogs where order is arbitrary by design.
- Fix: report it; restructure only if the user asked for structural work.
- Evidence: opinion.

### One-aphorism-per-paragraph rhythm (found by reading)
- Looks like: each paragraph opens or closes on a neat general maxim ("Good software only matters when teams trust it", "Reliability starts with clear ownership") rather than concrete evidence.
- Cost: prose reads as templated wisdom even when no stock vocabulary appears; a clean lexical scan does not catch it.
- Fine when: an essay or speech whose author deliberately uses aphorisms in their own samples.
- Fix: cut the maxim or replace it with the concrete fact or result already in the source.

### Generic or mismatched mission statements (found by reading)
- Looks like: an opening goal or positioning line in a letter, bio or statement that could fit any application or states a career goal from a different role family than the target opening.
- Cost: signals boilerplate copy-paste and misleads the reader about why the author is writing; lexical scans miss it completely.
- Fine when: the goal is specific to the target role and backed by the evidence that follows.
- Fix: in `detect`, flag the mismatch and name what it costs the reader; in `edit`, narrow to what the author's material supports for this target or ask the author (`[ASK AUTHOR: ...]`).

## 2. Formulaic endings

### Closing formulas and future-narrative closers (`closing-formula`, `future-narrative`)
- Looks like: "In conclusion", "In summary", "The future looks bright", "This is just the beginning", "Only time will tell".
- Cost: restates or gestures instead of finishing.
- Fine when: a long document ends with a real recap the reader will skim, or a concrete next step follows.
- Fix: end on the last concrete fact or the next action.
- Evidence: documented; expert readers noted that model text always ends on a neat, cheerful wrap-up, and that conclusions are often long and restate everything. Summary closers were inconclusive in a 2026 forum test, so judge the genre first.

### Resilience formula (`resilience-formula`)
- Looks like: "Despite these challenges, the city continues to thrive."
- Cost: no challenge and no response is named.
- Fine when: the challenges and the response are specific.
- Fix: name them or cut.
- Evidence: documented.

### Endorsement and engagement closers (`endorsement-closer`, `engagement-bait`)
- Looks like: "Worth your time", "Thank me later", "Highly recommend", "What do you think? Let me know below.", "Agree?"
- Cost: a vote of confidence with no reason, or a reply farm.
- Fine when: a DM between acquaintances, or the author really wants replies about something specific.
- Fix: give the reason the item is worth the reader's time, if the text has it. When the closer carries a real request (send feedback, where to ask), keep the request as one plain sentence; otherwise end earlier.

### Paragraph-final echoes (found by reading)
- Looks like: the last sentence of a paragraph restates the paragraph, or a section ends with its own summary.
- Cost: the reader reads everything twice.
- Fine when: a summary sentence helps a skimming reader of a long, dense section.
- Fix: end on the strongest concrete sentence, or hand off to the next point.
- Evidence: documented (section summaries).

### Lead-in that states the next sentence's conclusion (found by reading)
- Looks like: "Searches are faster." followed by "The index now answers in 40 ms, down from 90."; "The platform is built for every team." before the facts about who uses it.
- Cost: the reader meets the claim twice, once as a bare adjective and once with the evidence.
- Fine when: the genre needs a headline or summary line, or the first sentence adds a fact the second does not.
- Fix: fold the lead-in into the sentence with the evidence, keeping the topic it names ("Searches are faster: the index now answers in 40 ms, down from 90"); keep any scope fact (who, for what, what it does not do) as a plain sentence. A bare description with no fact behind it ("built for every team") is deleted.

### Paper-style endings (`future-work-formula`)
- Looks like: "Future work could explore more settings."
- Cost: no specific next step.
- Fine when: a particular experiment or open question follows.
- Fix: name the next experiment, or omit.

### Tidy templated closers (found by reading)
- Looks like: a neat wrap-up sentence at the end of a letter, statement or update that sounds polished and balanced while adding no concrete fact, contribution or next step ("Together, these experiences equip me to contribute from day one").
- Cost: reads as machine-finished even when zero stock words appear ("scanner clean, structure not clean").
- Fine when: the final sentence names a concrete contribution, date or next step grounded in the author's material.
- Fix: end on the specific contribution or next step, or stop one sentence earlier.

## 3. Formatting and typography

### Dash density (`em-dash-density`)
- Looks like: several dashes in a short passage, each doing a comma's or a colon's job.
- Cost: constant interruption.
- Fine when: the author's samples use them, a house style requires them, or a list term uses a dash.
- Fix: comma, colon, parentheses or two sentences, only where the join is weak. A dash count is a prompt to look, never a limit.
- Evidence: measured but unstable. Several model families ran 7 to 10 times the human rate in 2024 to 2025 snapshots; one family ran below the human rate, and the newest models of two vendors cut dashes by 88% to 99% against their predecessors by late 2026. A seven-model test found dashes in 0.3% of replies for two Opus-class models and 46% for a small GPT-class model. A dash is a model-specific, fading sign; never treat it as the primary one and never use it alone to suspect a text.

### Decorative bold and label lists (`decorative-bold`, `label-bullet-list`)
- Looks like: three bold phrases in one paragraph; every bullet starting with a bold label, a colon, then a restatement.
- Cost: nothing stands out when everything does.
- Fine when: UI labels, warnings, glossaries, reference entries.
- Fix: put the key point in the sentence's stress position; fold label-and-restatement bullets into prose only if the scope allows restructuring.
- Evidence: measured. Bold ran about 40 times the human rate in plain-text contexts on a vendor corpus; in forum answers it split by model (two models wrote far more bold than people, three wrote almost none).

### Bold run-in headings in letters (`bold-runin-heading`)
- Looks like: prose paragraphs inside a cover letter or personal letter opening with bold run-in labels such as `**Background.**`, `**Technical work.**` or `**Gaps.**`.
- Cost: turns a personal letter into a template form; readers flag it immediately even when the vocabulary scan returns zero hits.
- Fine when: a structured report, chapter progress update, glossary, or public-sector selection-criteria form where the employer explicitly requires headings.
- Fix: remove the bold run-in labels and open each paragraph with its substantive topic sentence in plain prose.

### Fragment bullets and parallel openers (`short-fragment-bullets`)
- Looks like: five or more bullets of two or three words with no verbs; a list where every bullet opens with the same verb ("Ensures", "Provides", "Enables"); bullets that are bare noun phrases.
- Cost: lists the topics without saying anything about them.
- Fine when: real parameter, option, feature or step lists.
- Fix: report it; convert to prose only when scope allows.
- Evidence: measured for bullet lists as a whole (about 9 times the human rate in plain-text prose); opinion for the parallel-verb form.

### Heading decoration (`heading-emoji`)
- Looks like: an emoji in each heading; a heading that repeats the title; a rule between every section; dramatic headings; Title Case subheadings in a sentence-case document; a skipped or wrong heading level.
- Cost: noise before content; mixed case reads as pasted from elsewhere.
- Fine when: social posts or a brand style that uses them, or a house style that requires title case.
- Fix: headings that name what the section holds; match the document's own case. Change structure only when the scope allows.
- Evidence: documented (heading case, heading levels and repetitive subheaders).

### Template section outlines (found by reading)
- Looks like: "Challenges and future prospects", "Awards and recognition", "Impact and legacy", "X and Y" headings on every section, a closing section that mirrors the intro.
- Cost: a section whose content, if any, is generic; the outline came from a template, not from what the subject has.
- Fine when: the genre's conventions require the section (a grant's "Risks", a paper's "Limitations").
- Fix: keep a section only if there is content for it; ask what the author has.
- Evidence: documented.

### Hashtag blocks (`hashtag-block`)
- Looks like: a row of six generic tags.
- Cost: reads as stuffing.
- Fine when: one or two meaningful tags on a platform that uses tags; an issue or PR reference like `#123` is not a hashtag.
- Fix: keep the meaningful ones.

### Heading echoes (`heading-echo`)
- Looks like: "## Performance" followed by "Speed matters." before the real content.
- Cost: a one-line restatement of the heading delays the content.
- Fine when: the line is a real scope statement for a formal section.
- Fix: delete the echo line and start with the substantive sentence. Only change structure when the scope allows.

### Numbered-list inflation and excess structure (found by reading)
- Looks like: "five key takeaways" where three are the same point; a small table holding two facts; a short reply split into headed sections; a wall of text in a chat reply.
- Cost: structure stands in for argument; the reader scans and finds nothing.
- Fine when: reference text, step lists, real comparisons.
- Fix: report it; convert to prose or merge items only when scope allows.
- Evidence: documented (unnecessary small tables, excess structure); opinion for the count form.

### Decorative symbols and emoji (found by reading)
- Looks like: arrows, check marks, warning signs, box-drawing lines, almost-equal signs or emoji bullets in prose that is not a technical or UI context.
- Cost: UI decoration in a document; unusual symbols can also signal an attempt to disguise text.
- Fine when: math, code, tables, UI text, or a platform and brand style that uses emoji.
- Fix: replace with plain words or punctuation.
- Evidence: measured on a vendor corpus (unusual symbols ran 3 times the human rate; certain glyphs far more; emoji about 2 times).

### Unnecessary hyphenation and modifier stacks (found by reading)
- Looks like: "in real-time" (adverbial), "works out-of-the-box", "a premium, well-built, future-ready solution".
- Cost: noise at the margins; stacked modifiers repeat praise without properties.
- Fine when: the hyphen precedes a noun ("real-time analytics") or is the style guide's rule.
- Fix: "in real time", "out of the box"; name the property the stacked adjectives stand for. Low priority (P2).
- Evidence: measured as a separate effect: hyphenated pairs were more frequent in human text (53 per million words) than in 2024 models (32 to 43), so do not count hyphens as a sign.

### Typographic residue (found by reading)
- Looks like: curly quotes plus perfectly even punctuation in a casual chat message or commit note.
- Cost: weak signal only; most editors auto-curl.
- Fine when: almost always.
- Fix: leave it unless the destination uses straight quotes.
- Evidence: documented: some chat products emit curly quotes and others do not, so it separates models, not authors.
