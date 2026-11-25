Load when: drafting or checking a point-by-point reply to reviewer, editor or client comments (rebuttal, response letter, revision cover note), or planning revisions against such comments.

# Responding to reviews

Triage ([triage](triage.md)) decides which comments are worth acting on. This file turns that decision into the reply itself. The reply is an artifact like any other: the reader is the reviewer or editor, and every claim in it must trace to something the author has confirmed. The reply is reader-facing: it holds no `[ASK AUTHOR]`, `[VERIFY]` or `[UNTESTED]` markers and no notes to the author (unless the author asked for a draft to edit). The working file, issue list and hand-off in section 13 are author-facing, and markers stay there. Editing the manuscript text once comments are accepted belongs to the genre skill, or, for ML papers, to `structured-drafting` for structure plus `evidence-grounded-writing` for claims; checking numbers and citations against sources belongs to `evidence-grounded-writing`. Venue limits, as dated tables, are in [venue-rules](venue-rules.md). Evidence labels: **measured**, **official** (a venue or publisher document), **opinion** (practitioner advice).

## Contents

- 1. Read the contract before drafting
- 2. Split the comments into single issues
- 3. Choose the response mode per issue
- 4. Where to spend the effort
- 5. The response block
- 6. Structure and conventions of the letter
- 7. Three gates before the reply leaves
- 8. Keep the letter and the manuscript in sync
- 9. Over the limit
- 10. Check the reply with a fresh reader
- 11. Follow-up rounds
- 12. Reviews that are wrong, unprofessional or model-written
- 13. Hand-off

## 1. Read the contract before drafting

Collect, and ask the author for anything missing:

- Format (single document, one thread per reviewer, form field), hard length or character limit, anonymity rules, whether links or attachments are allowed.
- Whether new experiments, data or a revised manuscript are allowed at this stage, and the deadline.
- Which reviewers are friendly, undecided or hostile, only if the author knows.

Venue rules differ by year and track and change without notice. [venue-rules](venue-rules.md) lists the limits as of November 2026 for the main venues; use it as a starting point, never as the last word. Record `[VERIFY: current rules for <venue, year, track>]` in the hand-off and, until the author confirms, write the reply to the limit the author gave, or say nothing about the rule in the letter. For a venue not in the table, do not guess.

Know what the reply can change. At several venues the original submission is the basis of the decision, and new results, new contributions or promises are disregarded or forbidden. Answering with what the venue discards wastes the limited space.

## 2. Split the comments into single issues

1. Copy each review verbatim into a working file. Never edit the reviewer's words.
2. Split into atomic issues with stable IDs (`R1.1`, `R1.2`, `R2.1`). One question or complaint per issue. A bullet that holds two complaints becomes two issues, and the reply answers each; it is fine to split a bullet into interleaved answers.
3. For each issue record: the quote that anchors it; the kind (misunderstanding, unclear exposition, method problem, request for more scope, citation or novelty dispute); severity by what it does to the reviewer's decision; whether text alone can fix it (yes, partly, no); status (open, answered, deferred, needs author).
4. Give more drafting care to reviewers who are undecided and whose concerns are answerable (section 4). A concern that is purely a difference of philosophy gets one polite, evidence-based answer and no more.
5. Keep a list of blocked claims: points a reviewer raised that the material cannot back. In the reply they become concessions or plain statements of what the material does not show; the question for the author goes in the hand-off as `[ASK AUTHOR: ...]`. They never become new claims.
6. Mark comments that conflict with each other, or with the venue's page limit or policy. They go to the editor (section 6), not into a guess about which reviewer to please.
7. Run the non-defect list in [triage](triage.md) section 3 over the issues first: "not novel" without a reference, "not state of the art", "add more experiments" and similar do not oblige a change, and the reply can say why in a sentence.

## 3. Choose the response mode per issue

| Situation | Mode |
|---|---|
| Reviewer misread, or the text was unclear | Clarify, and treat it as the author's communication defect: thank the reviewer, say what was rewritten, show the new wording. Do this even when the text was already clear; a reviewer who missed it is a sample of readers who will. Do not write "as we already stated". |
| The answer already exists in the material | Point to it with the exact location, quote the evidence. |
| The comment is right but the claim is wider than the evidence | Narrow the claim in place and add the matching scope sentence. |
| New work requested | First check whether a lighter route meets the concern: narrower claim, clearer text, a limit sentence, a correction, an analysis the author already has. Offer new work only if the central claim needs it, the venue allows it, and the author confirms it is done or approved. |
| New work requested, cheap, and allowed | Do it and report the result; if it does not belong in the paper, say where it was put and why it does not (a stronger position than declining, opinion). |
| Comment is right and cannot be fixed now | Concede narrowly, say what remains true, record it as future work or a stated limit. |
| "It reduces to X" or "this is just Y" | Agree on what does reduce, name the structural feature that remains different, and back it with a mechanism the material contains. Without a mechanism, concede. |
| Evidence the author hoped for failed or came out unclear | Switch to a concession or future-work boundary. Never rewrite the result to fit the answer. |
| The reviewer asks for many things and most fall outside the scope | Do the few that are cheap and central, state the scope reason for the rest once, and let the editor decide the remainder. Calling nine of ten requests out of scope rarely satisfies a reviewer (opinion). |
| Reviewers or the editor conflict (shorten versus add detail) | Do the part the venue requires, say what you chose and why, and raise the conflict with the editor in the cover letter. |

A reviewer's generic "add more experiments" does not override the venue's rules or the paper's scope.

## 4. Where to spend the effort

Measured, on conference rebuttals (several analyses of public review data, 2019 to 2026):

- A reply has a small but real effect on the outcome, concentrated on borderline papers.
- The final score depends mostly on the initial score and on how far it sits from the other reviewers' scores; a reviewer who is far from the group moves toward it.
- Reviewers whose text reads more positive than their score are the ones most likely to raise it (increase rates around 8% when the text read below the score and around 32% when it read above).
- How far a reply can move a score is bounded by what the first review already said.

What follows for allocation (opinion from those results):

1. Find the pivotal reviewers: those near the decision boundary whose concerns are answerable. Give them the best-written answers.
2. A reviewer far above or far below the group on a concern that cannot be answered gets one concise answer and no further space.
3. Answer the common concerns first and once; refer other reviewers' threads to it only where the format has a single shared reply (never in per-reviewer fields).
4. In a single shared document, a rough split: 10 to 15% opening summary, 75 to 80% across reviewers weighted to the pivotal ones, 5 to 10% closing (opinion).
5. Pressing a reviewer to raise a score is counterproductive; one polite request to reconsider is acceptable (official, ACL Rolling Review).

## 5. The response block

One block per material issue. In tight limits, shorten the quote to the issue ID and start with sentence 1.

```
R1.2 — "<verbatim quote of the reviewer's point>"
Answer: <sentence 1: agree / clarify / disagree, stated directly>
Evidence: <existing result, quoted passage, or a new analysis that was actually completed and is allowed>
Change: <where the text changed (section, page or table); omit when the venue allows no revision>
Remaining limit: <what the evidence cannot yet show>
```

Rules for the block:

- Sentence 1 answers directly, yes or no where the point allows; it does not thank, apologise or defend. Background comes after the answer. When the reviewer is right, say so.
- Prefer the smallest evidence that answers this reviewer's question over dumping every result.
- Counter-intuitive points get a number or a quoted passage, not an assertion.
- Planned or hypothesised work is labelled as planned; a planned analysis is never written as done.
- Disclose a non-obvious design choice before a hostile reading invents a worse one, but only if it is true that the choice was made that way and when. Do not describe a protocol as fixed in advance unless it was.
- Concede when the reviewer is right. A narrow, honest concession beats a broad denial.
- When a reviewer misunderstood, state first what you think the question was, then the answer; the misunderstanding usually shows what the paper failed to make clear.
- Answer friendly reviewers too, and keep one tone: respectful, concrete, no sarcasm, no suggestion of bad faith. A rude review does not license a rude reply.

## 6. Structure and conventions of the letter

For journals, and for any venue with a single free-form response (official, a 2025 journal editorial; opinion, a widely cited guide of ten rules):

1. **Open with a short overview.** The main concerns, the new data or analyses that answer the most important ones, and anything several reviewers raised. Keep it to a short paragraph or a few lines.
2. **Quote every review comment in full**, then answer directly after it. Do not abridge or reorder the reviewer's text.
3. **Separate the three layers visually**: the reviewer's text, your answer, and quoted manuscript changes (different typeface, indent or colour), and say so in the opening line.
4. **Make each answer self-contained.** Quote the changed passage in the reply, so the reviewer does not have to flip between documents. Give the line, page or section, and say whether it refers to the old or the revised manuscript. Do not paste every new passage into the letter; long text and new figures are the exception, shown only where they help the reviewer.
5. **Say what changed.** "This is addressed in the manuscript as follows" is ambiguous: it does not say whether the text is new. State the old behaviour, the new text and where it is.
6. **Respond to every point**, including those you disagree with. An ignored point is the most common complaint about authors' replies.
7. **Justify what you will not do**, briefly and by reasoning from the paper's scope or the evidence; also put the clarification in the paper where readers would have the same question.
8. **State factual errors in a review politely** and with a location; do not accuse.
9. **Acknowledge reviewers in the letter** when a suggestion was adopted. Acknowledgement in the paper depends on journal policy, and some forbid it.
10. **A separate confidential cover letter to the editor** (never shown to reviewers) is the place to raise: a conflict of interest or suspected bias, reviewer requests that conflict with each other or with journal policy, and requests you consider infeasible. Do not confront a reviewer directly in the reply.
11. For per-reviewer reply fields: one field per review, no cross-references to other reviewers' threads.
12. Write the real reply as a clean second document; a venting draft, if the author wants one, stays outside the files you hand back.

## 7. Three gates before the reply leaves

Any failure blocks the reply.

1. **Provenance.** Every factual statement maps to the manuscript, the review, or a result or derivation the author confirmed in this conversation. A statement with no source is deleted from the reply or restated as a limit ("The current results do not cover X."); the question goes to the hand-off as `[ASK AUTHOR: ...]`, not into the letter.
2. **Commitment.** Every promise ("we will add...") is already done, approved by the author for this reply, or labelled future work. Keep a checklist of every manuscript edit the reply implies, each tied to an issue ID. Every promised edit must be on the list and every list item must appear in the reply. Where the venue forbids promises, remove the promise rather than soften it.
3. **Coverage.** Every issue ends as answered, deferred on purpose with a reason, or needs author. None may disappear. Count each status in the hand-off.

Also check: no invented experiment, number, citation, participant quote or deployment; a citation you add to the reply stays out of the letter until the author has checked that it exists and supports the point, and until then it is listed in the hand-off as `[VERIFY: citation exists and supports the point]`; leftover markers from earlier cycles are stripped from the letter and listed in the hand-off for the author to keep or drop. Before sending, scan the letter for `[ASK`, `[VERIFY`, `[UNTESTED`, "TODO" and notes that address the author instead of the reviewer.

Also check against the venue's rules (venue-rules table): no link where links are barred, no new result where results are barred, no attachment, and the length. A violation can cost more than the reply gains; ACL Rolling Review states that a text-only rule breach can mean desk rejection.

## 8. Keep the letter and the manuscript in sync

- Passages quoted from the manuscript in the reply match the revised text word for word. After every manuscript edit, update the quotes in the same pass, in every copy of the letter.
- Table, figure and section numbers in the reply match the revised manuscript. If a float was added or removed, renumber the reply's references first, then apply the quote updates.
- Never edit the reviewer's own text in the reply.
- Before sending, compare the letter against the previous version; every changed paragraph is an intended change.
- Blind venues: scan the reply and its attachments for identifying details (names, affiliations, lab or tool codenames, self-citation phrasing, mentions of earlier submissions or other venues, repository links).
- When a venue wants a highlighted or diffed revised version, every change the letter mentions is highlighted there, and nothing is highlighted that the letter does not mention.

## 9. Over the limit

Cut in this order: repetition, friendly elaboration, opening padding, then wording. Never drop the answer to a critical concern to save space. If a strict paste version and a fuller version are both wanted, deliver the paste version clean; show the author what was cut as a separate list or as highlighting in an author-facing copy, never as marks inside the paste version. When the limit is characters, count them in the final paste text, including the issue IDs and quoted headers.

## 10. Check the reply with a fresh reader

For Standard or High depth, send a new session the reviewer's comments, the reply and the revised text, and nothing about the author's reasoning:

```
Below are one reviewer's comments, the authors' reply, and the revised
document. For each comment: is it answered, partly answered or not answered,
by the reply and the revised text? Quote the passage that answers it. Name any
claim in the reply that the revised document does not support, any promise the
reply makes that the document does not show, and anything in the tone that
could read as dismissive. Do not rewrite the reply.
```

Triage what comes back like any other review. Cap at two rounds; a third needs the author's approval. A model reader checks coverage and tone well; it does not say whether the reviewer will be persuaded (see [calibration](calibration.md) section 8).

## 11. Follow-up rounds

Log the new comments verbatim, attach them to existing issue IDs or open new ones, and draft only the delta. Escalate with evidence, not rhetoric. Once a reviewer will not move and you have nothing new to show, stop arguing; spend the remaining space on concerns that can still change the decision. Keep reviewer-requested qualifiers unless the reader impact changed.

Limits that bind follow-ups: stop at about three exchanges per reviewer thread (opinion; ICML 2026 allows three rounds and ACL Rolling Review recommends no more than two author responses per thread). A reply that resolves an issue the reviewer and chair both missed should be pointed out once, with the location and no complaint (official, ACL Rolling Review).

## 12. Reviews that are wrong, unprofessional or model-written

1. Answer the substance. Quote the factual error and the source line that disproves it; do not argue about tone.
2. Say once, neutrally and in the confidential channel if the venue has one, that a review looks generic, factually wrong or model-generated, with specific evidence (a quote that does not exist in the paper, a claim that contradicts a page). Never write "this looks AI-generated" in the public reply.
3. A review the venue itself supplied as machine-generated may be answered like any other, on substance (AAAI-26 allowed it).
4. A suspected hidden bias or competitor goes to the editor, not the reviewer.
5. If a model produced the draft of a reply, apply every gate in section 7 to it; a model-written reply is likelier to promise work that was not done.

## 13. Hand-off

Author-facing: markers belong in this hand-off and nowhere in the letter.

```
Issues: <n> (answered <n>, deferred <n>, needs author <n>)
Commitments: already done <n>, approved <n>, future work <n>
Needs author: <list of [ASK AUTHOR: ...] items, each with the issue ID and what the letter says in the meantime>
Unverified: <list of [VERIFY: ...] items, each with where the letter is silent or hedged until checked>
Concessions made: <one line each>
Not covered: <what the reply cannot establish, for example results not yet run>
```
