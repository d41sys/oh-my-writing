Load when: you see chat wrappers, leaked markup, placeholders, citation debris, tool tracking parameters, or references that may be invented. This is the highest-priority group (P0).

# Residue and provenance patterns

Entries follow the layout in the [pattern catalog](pattern-catalog.md): Looks like, Cost, Fine when, Fix. Residue is never part of the message, so remove only the wrapper and keep the content it surrounded. Evidence tags: measured, documented, opinion (legend in the index). As of November 2026.

## Contents

- 1. Conversational residue
- 2. Placeholders, markup and tracking debris
- 3. Fabricated and broken references

## 1. Conversational residue

### Conversational wrappers (`chat-opener`, `chat-closer`, `rewrite-wrapper`)
- Looks like: "Certainly! Here is a revised version:", "Sure! Here's a...", "I'd be happy to", "Hope that helps; tell me if you want it expanded", "Would you like me to...?"
- Cost: shows the text was pasted from a chat and was not read.
- Fine when: a real reply to a real person (an email, a support answer).
- Fix: delete the wrapper line.
- Evidence: measured at about twice the human rate on a vendor corpus, but sophisticated users strip them first, so a clean opening proves nothing.

### Self-reference, knowledge-cutoff disclaimers and cut-offs (`assistant-self-reference`)
- Looks like: "As an AI language model", "As of my last knowledge update", "I can't see live data", a refusal sentence left in the text, a text that stops mid-sentence.
- Cost: undermines the claim it excuses.
- Fine when: the text is about language models.
- Fix: delete the wrapper; check the claim, and if it may be stale keep it as written and ask in the reply (`[VERIFY: current status of ...]`).
- Evidence: documented. Cutoff disclaimers were common in 2022 to 2023 and have become rare in current tools, so absence tells nothing about the text.

### Leaked working notes (`reasoning-leak`)
- Looks like: "Okay, so the user wants...", "Let me think step by step", "Wait, actually", a scratch plan above the answer.
- Cost: visible debris; the reader sees the draft process.
- Fine when: a document about reasoning traces.
- Fix: delete the notes; check that nothing the reader needs went with them.

### Acknowledgment loops, recap flattery and wrong-reader re-explanations (found by reading)
- Looks like: "You're asking about X. To answer your question..." before the answer; "Great question", "You're touching on an important point"; re-explaining what the reader already knows.
- Cost: delays the answer.
- Fine when: the restatement orients a reader among several questions ("To answer your question from Tuesday:"), or the reader is new to the topic.
- Fix: read to decide; delete only restatements that add nothing before the answer.
- Evidence: documented; sycophantic openers were inconclusive in a 2026 seven-model test, so keep this to the pattern's effect on the reader.

### Submission statements and collaborative text (found by reading)
- Looks like: "Reviewer note: ...", "Delete this section before submission", "This draft was prepared for...", an offer to revise ("let me know if you'd like another version") inside a document.
- Cost: a message to a person is sitting inside the deliverable.
- Fine when: a real cover note to a named editor or reviewer.
- Fix: delete the line; ask in the reply if the section it addressed is complete.
- Evidence: documented in the encyclopedia cleanup guide.

### Edit-summary and comment templates (found by reading)
- Looks like: a changelog or comment that begins "I have carefully reviewed", "I apologize for any inconvenience", "Thank you for pointing this out", or a summary written in first person about its own diligence.
- Cost: courtesy in a place that wants the change.
- Fine when: a real correspondence thread.
- Fix: state the change ("Fixed date format in line 12").
- Evidence: documented for edit summaries and talk-page comments.

## 2. Placeholders, markup and tracking debris

### Unfilled placeholders and template slots (`placeholder`, `template-braces`)
- Looks like: "[Insert name]", "[Company]", "{{recipient}}", a date such as `2025-XX-XX`, a link placeholder, a citation such as `arXiv:2305.XXXX`, "Firstname Lastname".
- Cost: visible debris, or a missing fact the sentence needs.
- Fine when: template braces in docs and code, or a template shown as an example.
- Fix: fill the slot from the author's material; where the material has no value, cut the sentence that needed it or leave the slot out, and ask in the reply (`[ASK AUTHOR: ...]`).
- Evidence: documented; placeholders in citation fields are among the clearest signs of an unchecked machine draft.

### Chatbot citation markup (`citation-leak`)
- Looks like: `oaicite`, `contentReference`, `turn0search0`, `attributableIndex`, `[cite: 1]`, a `[span_1]` label followed by `(start_span)`, `grok_card`, a lenticular-bracket reference such as 【4†source】, `attached_file`.
- Cost: visible debris, and the claim it was attached to has no source.
- Fine when: a document about these tokens.
- Fix: delete the markup; re-check the claim at its real source, and if none is available, keep the claim as written and ask (`[VERIFY: source for ...]`).
- Evidence: documented (each chat product leaves its own token style).

### Tool tracking parameters (`ai-referral-parameter`)
- Looks like: a link ending `?utm_source=chatgpt.com`, `utm_source=openai`, `utm_source=copilot.com`, or `referrer=grok.com`.
- Cost: shows a tool produced or opened the link; says nothing about who wrote the text.
- Fine when: never harmful; some products do not add it at all, so its absence is not evidence.
- Fix: remove the parameter; keep the link target.
- Evidence: documented; one product family emits it routinely and others rarely.

### Hidden characters (`hidden-character`)
- Looks like: zero-width space, joiner, word joiner or byte-order mark inside prose.
- Cost: breaks search and diffs; sometimes pasted accidentally from a web page.
- Fine when: a required joiner in a script that uses it.
- Fix: remove it; it is not evidence of authorship.

### Markdown in a non-Markdown destination (found by reading)
- Looks like: `**bold**`, `## headings`, `---` rules, triple backticks or bracket-and-parenthesis link syntax in a plain-text email, a form field, a social post or a Word document.
- Cost: literal symbols on screen; the reader sees syntax.
- Fine when: the destination renders Markdown (README, issue tracker, chat).
- Fix: apply the destination's formatting or remove the syntax.
- Evidence: measured: about 12 times the human rate in plain-text contexts (bold about 40 times, headers about 20 times).

## 3. Fabricated and broken references

This skill does not look sources up. It flags what a reader can see and asks the author to verify. Never repair a citation by guessing; the [preservation check](preservation-check.md) keeps citations byte-identical.

### Invented reference lists (found by reading)
- Looks like: authors named like placeholders ("John Smith and Jane Doe", "Firstname Lastname and Others"), "and et al." inside an author list, a real paper title attached to the wrong authors, an arXiv identifier or DOI that points to a different paper, a URL that does not resolve, round or sequential page ranges (such as "1234-1243"), a missing volume or issue, a conference name with a plausible but wrong year.
- Cost: a fabricated source in a credibility document. Reviewers did not catch them: an analysis of 4,841 accepted NeurIPS 2025 papers confirmed at least 100 invented citations in 53 papers (a January 2026 report), and conferences treat hallucinated references as grounds for rejection.
- Fine when: never in a final text; a bibliography template shown as an example.
- Fix: in `detect`, list the entries with the specific mismatch and ask the author to check each (`[VERIFY: this reference]`). In `edit`, leave the reference as written and report it; never fill in authors, pages or identifiers.
- Evidence: measured and documented (conference-scale scans).

### Broken or unverifiable citations (found by reading)
- Looks like: a DOI or ISBN with an invalid check digit, a DOI that resolves to an unrelated paper, a book citation with no page or chapter, a named reference defined but never used, a citation whose year postdates the claim.
- Cost: the reader cannot find the source.
- Fine when: the source is old or informal and the author says so.
- Fix: report the specific break; do not replace the citation.
- Evidence: documented in the encyclopedia cleanup guide.
