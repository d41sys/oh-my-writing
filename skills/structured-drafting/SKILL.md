---
name: structured-drafting
description: Use when drafting a piece of writing from notes, a transcript, an interview, source excerpts, a rough draft, or only a written request. Read it before drafting even a short bio, email, update, speech or abstract that looks easy, because the usual failures there are invented detail, a dropped part of the request and the wrong length. Works in English and Vietnamese. Covers emails, notices, letters, speeches, updates, bios, profiles, abstracts, summaries, articles, teaching material, story or book outlines and other outlines, including a piece that has to match an example document. Also restructures a draft or co-writes it section by section.
license: MIT
metadata:
  version: "1.18.0"
  skill-author: d41sys
---

# Structured Drafting

Turns loose material into a first draft that a reader can follow. The skill works from the reader backwards: who reads, what they already know, what they should walk away with. It then picks a shape, orders the blocks so nothing is used before it is explained, and drafts one block at a time. The draft is built from the author's material; gaps become questions, never inventions.

## When to use

- The author has notes, sources, a transcript, bullets, or a rough draft and wants a first draft or a restructure.
- The author wants an outline before any prose, or wants to write a document together, section by section.
- A draft exists but the order is wrong: points are used before they are explained, or the pieces could swap places unnoticed.

Not for: polishing sentence-level AI patterns (use `anti-slop-editing`); matching or building a personal voice (use `author-voice`); verifying claims, numbers and citations (use `evidence-grounded-writing`); a cold read of a finished draft (use `independent-review`); writing a finished document of a known genre from material that is already organized, which goes to the genre skill alone: posts (`post-writing`), reports (`report-writing`), documentation (`technical-docs`), CVs and letters (`career-documents`). When the input is loose notes or a transcript, this skill handles the path from material to structure, and the genre skill supplies the conventions of the form; use both. For ML paper sections use this skill for structure plus `evidence-grounded-writing` for claims.

## Inputs

Read first: everything the author supplied (files, pasted text, links they named). Treat it as read-only; write the draft in a separate place.

Needed for the brief (fill from the request and material before asking anything):

- Reader: who, what they already know, what they will do with the piece.
- Purpose: the one thing they should understand, decide, or do afterwards.
- Constraints: channel, length, deadline, required sections, house template, language.

Ask at most three questions, fewer for short tasks, and only when the answer changes the structure (for example, who the reader is, or which of two conflicting goals wins). In non-interactive runs proceed on stated assumptions and list them in the brief (or in one line of the reply for short tasks). If the type of document is ambiguous, ask once rather than guess the form.

No material at all, and no way to ask: do not draft content. Return the questions or an outline of what is needed (a skeleton with `[ASK AUTHOR: ...]` slots) and say so. That skeleton is an author-facing artifact, not a draft, so the markers stay. A request that itself names the topic, the reader and the parts it wants is material: draft from it, under the rules below.

## Workflow

Choose a mode, then run the stages that fit the size of the task.

Modes:

- **Solo (default):** the skill runs the stages and returns an outline (when warranted) and a draft.
- **Co-author:** the author wants to steer. Triggered by "write this together", "let's go section by section", or by a large, high-stakes document with the author present. Follow [the co-authoring protocol](references/co-authoring.md) for stages 6 onward.
- **Explore:** the angle is still open and the material is loose. Collect fragments first (see the co-authoring file), commit to a shape later.

### Scale the stages to the task

Size by the length of the deliverable, not of the material. On a boundary, pick the smaller row.

| Task | Stages to run |
|---|---|
| Message, email, caption, up to ~200 words | Brief (3 lines, in your head or one line shown) -> draft |
| Short piece, ~200-1,200 words (post, update, short memo) | Brief -> core message -> one-line-per-block outline in the reply -> draft |
| Standard piece, ~1,200-4,000 words (article, report, long doc) | All stages; show the outline and keep/cut/merge decisions; draft after the author confirms, unless told "just write it" |
| Large or high-stakes, multi-section, several sources, or several authors | All stages, ledger written down, co-author mode offered, fresh-reader test at the end |

A stage that adds no decision for this task is skipped and not mentioned. Never run the full ceremony on a short request; the extra questions cost the author more than they give back.

### Stages

1. **Size the task and pick the mode.** Use the table. State the choice in one line only when it is not obvious.
2. **Write the brief.** Fill [the brief template](assets/brief-template.md): reader, what they know, purpose, the one takeaway, constraints, channel, length. Use what the request and material already say. Mark each guess as an assumption.
3. **Inventory the material.** Split the material into units and label each by kind (claim, example, datum, story, opinion, definition, quote), by source (file, speaker, page, "author's head") and, for notes and transcripts, by status (decided, proposed, unconfirmed, open; a speaker's "about" or "I think" belongs to the unit). Note duplicates and contradictions: two values for one thing are both kept with their sources, never merged or picked. Write each gap the draft will need as a question (an example, a number, a counter-case), not as filler. See the mechanics in [outlining](references/outlining.md#material-inventory).
4. **State the core.** Write the main message in one or two sentences. Test it: could a knowledgeable reader sensibly argue the opposite, and where does it stop holding? If the core is a platitude, find the trade-off or the condition that makes it specific, using only what the material supports. If no core can be stated, say that and ask; do not outline around an inventory of topics.
5. **Build the grounding ledger.** List the concepts the reader already has (prerequisites) and the concepts the draft must introduce. Decide the prerequisite boundary from the reader in the brief: too high shuts people out, too low buries the opening in definitions. Order blocks so each block only leans on concepts that are already on the ledger. A block that needs an ungrounded concept gets a grounding block before it, or that concept is promoted to a stated prerequisite.
6. **Choose the shape.** Pick by purpose: argument, explanation, narrative, decision, or instruction (see [shapes](references/shapes.md)). Mixed purposes get a primary shape with a labelled secondary one. Do not impose one template on every task. If the document is a repackaging of a longer source, also decide how much of it is kept (default: keep everything that serves the purpose and say what was cut).
7. **Outline.** Use [the outline template](assets/outline-template.md). One line per block, each line a complete message, so that reading the lines alone tells the story. Give blocks unequal weight on purpose: more room for what is new or central, less for what the reader knows or can infer. Note for each block its source units and what it grounds.
8. **Test each block and decide keep/cut/merge.** For every block ask: what does the reader lose if this is removed? If nothing, cut it or fold it into a neighbour. In a piece long enough to carry headings, check that the headings alone carry the argument; a short piece has none. Check that swapping two body blocks would break something. Check coverage too: does the outline say who is affected and what could go wrong or be objected to, not only the happy path? Add such a block only when the material supports it; otherwise record it as a gap. Record the decisions where the author can see them: kept, cut (with the reason), merged, and left over. Surplus material is expected; the piece ends when its argument is complete, not when the pile is used up.
9. **Draft for the ear, then check for the facts.** Two passes, never one. First write the block the way the author would tell it to this reader, from what the inventory says and not in the order or wording of the notes. Then hold the draft against the inventory: every fact this reader needs is there at its own strength, and nothing is there that the inventory lacks. Repair the one sentence that fails, in the voice of the draft. Per block: the message first (or when the shape needs a different order, such as a story that turns), then the evidence from the inventory, then, only where the next block does not follow on its own, a plain bridge that names no section. Paraphrase, split or merge the material so the piece reads in one voice; quote only when the original wording is the point. Choose the form of each block deliberately (prose for reasoning, a list for parallel items, a table when the same fields repeat). Sentence-level craft is in [paragraphs and sentences](references/paragraph-and-sentence.md). When a block needs something the material lacks, state the gap in the reader's language or leave that sentence out (see [gaps in the draft](references/gaps-in-the-draft.md)), write the author's question as a marker line for the reply, and keep going. The brief, inventory source labels, outline and decisions are for the author; none of their notes go into the draft text.
10. **Close and hand off.** Make the ending serve the reader's next need (a decision, an action, a verified result, an earned implication), not a template. Run the checks in [eval.md](eval.md). Then route: sentence-level polish to `anti-slop-editing`, voice to `author-voice`, factual and number checks to `evidence-grounded-writing`, a cold read to `independent-review`. If those skills are absent, apply the matching checks in eval.md yourself and say what was not checked.

## Rules

- **Brief before prose.** Without a reader and a purpose, every structural choice is a coin flip. Exception: for a tiny message the brief is two lines of thinking, not a form.
- **Reader path, not discovery path.** The order in which the author learned things is rarely the order the reader needs. Order by what the reader lacks. Exception: a narrative whose point is the discovery itself.
- **No invention.** Missing example, number, quote, source, credential, or opinion becomes a stated gap or an omission in the draft, and a question to the author. A slot the chosen shape expects but the material cannot fill (for example the recommendation in a decision piece) is handled the same way, never guessed. A figure you compute from the material (a difference, a ratio, "doubled", an average) is also a new claim: give the inputs as stated, and compute only when the author asked. Reason: an invented detail is a fabricated claim in the author's name. Exception: an example the request itself asks for, under the next rule.
- **A requested example is part of the task.** When the request asks for cases, stories, scenarios or sample answers and the material holds none, write them instead of dropping that part. Build each one from what is typical for the reader's situation and say it is an example in its first words ("Take a student who…", "Picture a customer who…"), so no reader takes it for something that happened. It names no real person, gives no quote, and states no date or figure as measured; the piece carries no separate disclaimer about it. The reply says which passages are composed. A composed case never stands in for a real one: what the author, a named organisation, its customers or real people actually did or said stays under the rule above. Reason: a piece missing a part the request asked for fails its reader, and a composed case passed off as real misleads them.
- **The draft reads as finished.** Unless the author asked for a draft to edit, the draft the reader receives (the saved file, or the text labelled as ready to use) holds no `[ASK AUTHOR]`, `[VERIFY]` or `[UNTESTED]` marker, no `[source: ...]` tag, no comment lines carrying outline or source notes, and no process narration ("as requested", "based on your notes", "I checked"). A gap is stated as a fact about the material ("The notes give no launch date.") or the sentence is left out. The author's question goes to the reply as a marker line and, when a file was saved, also to `open-questions.md` beside it. Reason: a placeholder in text sent to a reader looks unfinished, and "don't wait for me" means nobody answers before it goes out. Exception: the author asked for a draft to edit; then markers stay in place and the reply says it is a draft. The brief, decisions, outline with its grounding ledger and the no-material skeleton are author-facing and keep their markers and source labels.
- **Tell it, do not list it.** Notes are separate facts; a draft says how they bear on each other: this happened, so we did that, which cost us this. Use every such link the material holds or plainly implies by its order ("then", "once we", "but"), and let one sentence carry two related facts. Do not join facts by tacking on "which I manage" or a neat list of three verbs; if a join sounds built, use two sentences. A paragraph of same-length sentences that each hold one fact is the notes with the bullets removed. Reason: this is the most common way a correct draft reads as machine-made. Exception: a cause the notes do not give is not supplied.
- **Say limits the way the genre says them.** A boundary the author insists on (who did which part, what is not promised) goes into the sentence as information: "She rebuilt the organ's bellows; the restoration was run by Piet Aalders", not "bellows only; others were responsible for the rest". Same fact, no clause-like wording. Keep the edges exact when you reword: from or until a date, some or all, "resend them" and not "if you still need them", three years and two months and not "just over three years". A date stays as the notes give it: "last Friday" is not turned into a calendar date, and no year, month or weekday is added; if the reader needs one, ask in the reply. Ask the reader only for what the notes ask, with no deadline ("before then") or extra request of your own. Volunteer no shortcoming the author did not ask to mention; put it in the reply.
- **No line anyone could have said.** A sentence that would fit any other person, event or company is cut or replaced by a detail from the material: praise in general terms ("a true professional"), a lesson spelled out after the story that already showed it, a stock wish. Let the incident do the praising. Reason: general lines are what readers point to when a correct text sounds generated. Exception: a message the author asked to include, said once in ordinary words.
- **Give what was asked, once.** No extra the request did not name: a script for the reader to paste, a total you added up, a summary on top of a short text, a first sentence that repeats the title. Reason: each one makes the piece longer and more like a template.
- **Keep the small useful facts.** Selecting drops what this reader has no use for. What was done free of charge, who did the work, what was agreed, what they still have to answer, and one personal detail in a bio or speech are of use. Wishes and thanks name only people and things in the material.
- **One block, one message.** Two points need two blocks. Exception: a short list of genuinely parallel items can share a block.
- **Ground before use.** A concept used before it is introduced loses the reader, even if no jargon is visible. Exception: a deliberate hook that names a puzzle the piece will resolve, said to be a puzzle.
- **Shape follows purpose, not genre label.** The word "report" or "guide" does not give an outline. Exception: a venue or house template that fixes the structure; then gather material against that template.
- **Match the required document.** When the author gives an example, an earlier accepted version, a template, a call text or a house guide, read it before outlining: it sets the length, the structure, the person, the register, how much detail a claim carries and how sources are cited. Without one, follow what this kind of document looks like for this reader. Reason: readers judge a text against the documents they know; a correct draft in the wrong register reads as generated.
- **Count the example, then write to that count.** When the author points to an example, an earlier piece or a sample to match, measure it before outlining: its words, its paragraphs, whether it has headings, lists or bold, how it opens and closes (greeting, sign-off, last line), and how much detail one point carries (dates, figures and names per paragraph). That is the budget. Stay within about a fifth of its length unless the request states a length, keep its paragraph count give or take one, use no heading, list or bold it lacks, and open and close the way it does. Material that does not fit stays in the notes, the facts this reader needs least going first. Count the draft again before handing over and trim when it is over. Reason: a piece half as long again as its model does not match it, however close the tone.
- **A stated length is a target.** When the request gives a length (words, pages, minutes of speech, number of items), the draft lands within about 15% of it. When the material runs out first, give the parts the request names more depth (the reasoning, the steps, the requested examples) rather than stopping short; restating a point is not depth. Count before handing over. Reason: a draft well under the asked length reads as an unfinished answer.
- **One storyline, chosen before drafting.** Decide what the reader should come away with and the path there; for an account of the author's own work that is usually the problem, what was tried and why, what happened, and what it means or comes next. Keep a fact when it moves that line or the reader needs it to act; leave the rest in the material, or in a table or appendix where the genre has one. Selecting is not inventing: a result that changes the conclusion, a null result or a conflict stays in.
- **Translate shorthand.** Internal codes, ticket and approval reference numbers, timestamps written as conventions, abbreviations and tool names become what they mean to this reader ("the build that ships on Friday afternoon", not "RC-F 14:00"). When drafting from notes, a bare first name of someone the reader cannot place becomes their role ("my second supervisor"); a person the reader needs to contact or credit keeps their name, and when revising the author's own text names stay (see "Do not shuffle"). Keep a term the reader uses themselves. Before handing over, list every code, number-as-name, abbreviation and first name in the draft and check each against this reader.
- **Keep decisions visible.** Cut, merged, and left-over material is reported in a line or two. Reason: silent cuts erase things the author wanted; silent keeps bury the point.
- **Do not shuffle the author's claims.** Restructuring may reorder and merge; it must not strengthen, weaken, or drop qualifiers, numbers, names, negations, or status (a tentative plan stays tentative, an unconfirmed partner stays unconfirmed, an attributed opinion stays attributed). Framing and derived figures count: a position in a schedule ("sprint 3 of 8"), or a stated total or duration given beside its endpoints, stays in the draft; shortening or restyling the author's own text cuts words, not the figures the author supplied. Drafting a new document from notes selects instead (see "One storyline"); a figure that is kept keeps its exact value and status. Exception: the author asks for a stronger or softer claim, or the notes mark the figure as private or out of date.
- **Contradictions stay visible.** When the material gives two values or positions for one thing, ask; when the author cannot be asked, the draft reports both with who gave each and says plainly that the material does not settle which is right ("the interview gives about 40% in one answer and 30% in another"), nothing downstream (totals, percentages, conclusions, "up from X") leans on either, and the question goes to the reply as an `[ASK AUTHOR: which is right]` line. Leaving both figures out, or folding them into a range ("roughly a quarter to a third"), is not reporting them: the first hides the disagreement, the second is a figure nobody gave. Reason: picking or averaging creates a figure nobody gave. Exception: the material itself says which one supersedes, in the speaker's own words (a stated correction, "the final number is", "I misspoke"). A later restatement, a rounder figure or an answer to a clarifying question is not a correction; when in doubt keep both.
- **Bridge only real relations.** Add connective tissue only where the relationship exists in the material. If it does not, report a missing through-line instead of papering over it.
- **Scale the process.** More stages are not more quality. If the author signals "just write it", write; list assumptions in the reply, not in the deliverable.
- **Write like the person, not the process.** The draft reads as the author wrote it, not as an analysis of the material. Each caveat, limit or "my guess" appears once, at the claim it limits, and not again in a later section or the close; a measurement caveat is not repeated after every number. A text under about 400 words, and any email, letter, message or post, has no headings and no bold at all (no labels, no bold question, no "Action needed"): a request to the reader is a plain sentence near the top. It opens on the matter itself, not on "Good news" or "I'm pleased to"; a longer piece has only the headings its blocks need, stated as the point and not as a category ("What 28 sprints tell us" is a label). Use plain transitions with no signposting ("This section", "In summary", "The key point is") and no labels the author would not write ("Confidence: medium", "Decision rule"). Use prose for fewer than about four items. Keep the author's person and register: when author samples or a voice profile are given, their person, asides, questions and sentence habits govern the draft and this rule only keeps the scaffolding out; otherwise the author is "I" or "we", never "the lead" or "Anika" in their own memo, and the outline's words are not copied into the draft. Reason: the outline is scaffolding; a draft that shows it reads as a report about the author. Exception: a venue or house template that fixes the structure; faithfulness rules are unchanged, so every qualifier, number, negation and status still appears once where it applies.
- **Language: the request's, English or Vietnamese.** Write in the language of the request unless the author says otherwise in so many words ("write it in Vietnamese") or the task is to rework a draft, which keeps its own language. An audience, platform, country, personal name or source in another language is not an instruction, however natural that language would look for the piece: an English request for a notice to be posted abroad gets an English notice; quote or translate the foreign material and keep going. Structure, grounding and evidence checks apply in both languages. Lexical word lists and English sentence-position advice do not transfer to Vietnamese; keep the structural stages and write sentence-level choices by Vietnamese norms. Told in so many words to write in any other language, say in the reply that the skill covers English and Vietnamese only, and apply the structural stages alone. Reason: an agent otherwise drifts to the language of the topic, and the reader cannot use the result.

## Output

Return, in this order, only the parts the task size calls for:

1. **Brief**, as filled fields with assumptions marked (omit for tiny tasks beyond a one-line restatement).
2. **Decisions**: kept / cut (reason) / merged / leftover.
3. **Outline**: one line per block. Brief, decisions and outline are author-facing: they may carry source labels and markers.
4. **Draft**, free of markers and notes as the rule above says. Gaps appear as plain statements or omissions.
5. **Questions for the author**: each `[ASK AUTHOR: ...]` and `[VERIFY: ...]` item in full, with what it blocks and what the draft says meanwhile.
6. **Short note**: what the draft depends on that was not verified, and which sibling skill to run next.

When the request names a file or place to save, that file holds the draft only: no label, brief, outline, decisions, note, marker or source tag. Scaffolding goes in the reply (for short tasks, one line of assumptions). When there is at least one open question, also write `open-questions.md` in the same folder, one numbered item per question with what it blocks and what the draft says instead, and repeat the same items in the reply. A deliverable with no open question needs no such file. Otherwise label the draft so it can be used as is (for example "Draft (ready to post)"); brief, decisions, outline and note are scaffolding for the author and never appear inside it. A short deliverable stays short: a three-sentence email is three sentences. Short means no scaffolding and no padding, not fewer of the supplied figures: a lead that states the status still carries the schedule position and counts the notes give. An unknown the email can ask its recipient about is asked in the email, in plain words. When the author cannot be asked, proceed with stated assumptions and stated gaps instead of questions.

In co-author mode the deliverable is one section at a time, each followed by the next question, not the whole document. The section text is clean like any draft; its gap questions are listed under it in the reply.

## Examples

Outline lines that carry the story alone (a decision piece from meeting notes):

- Weak: "Background", "Options", "Discussion", "Next steps".
- Strong: "Support tickets doubled after the March release", "Three fixes were considered; two fail the staffing limit", "Recommend the smaller patch, reviewed in two weeks", "Decision needed by Friday; owner and trigger for revisiting".

Gap handling:

- Weak: adding "a recent survey found most users prefer shorter forms".
- Weak: leaving `[ASK AUTHOR: one real example showing users abandon the long form]` inside the article that goes to readers.
- Strong, in the draft: "The notes do not say how many users abandon the long form." (or drop the sentence), and in the reply and `open-questions.md`: `[ASK AUTHOR: one real example or number showing users abandon the long form]`. Continue with the next block.

Contradiction, author away (an interview gives "about 40%" early and "30%, maybe less in the south" when asked again):

- Weak: "Adoption was between a third and 40% before the change." (a range nobody gave), or no figure at all.
- Strong, in the article, both figures in one paragraph: "Asked about adoption before the change, Joelle first said about 40%, then 30%, maybe less in the south. The interview does not settle which is right, so this article states no gain." The reply and `open-questions.md` carry `[ASK AUTHOR: which adoption figure is right, 40% or 30%?]`.

## Reference files

| File | Load when |
|---|---|
| [shapes.md](references/shapes.md) | Choosing a shape from the reader and purpose (stage 6), setting weight, openings, endings and block form, repackaging a longer source |
| [outlining.md](references/outlining.md) | Material inventory, core test, outline methods, reverse outline of an existing draft, checks on an outline (stages 3, 4, 7, 8) |
| [gaps-in-the-draft.md](references/gaps-in-the-draft.md) | Stage 9, whenever the material lacks something the draft needs; wording, `open-questions.md` format |
| [co-authoring.md](references/co-authoring.md) | The author wants to write together, the angle is open (explore mode), or the document is large |
| [paragraph-and-sentence.md](references/paragraph-and-sentence.md) | Drafting blocks (stage 9), or fixing paragraphs that read as lists of points |
| [brief-template.md](assets/brief-template.md) | Writing the brief (stage 2) |
| [outline-template.md](assets/outline-template.md) | Writing the outline and ledger (stages 5-8); author-facing |
| [eval.md](eval.md) | Before returning any output |
