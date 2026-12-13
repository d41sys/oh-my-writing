Load when: sorting reviewer findings into accept, reject or needs-author, defining severity, deciding whether a finding is a real defect, choosing fixes, or deciding whether to run another round.

# Finding triage and stop rules

A review is a list of proposals, not orders. Every finding gets one decision and a reason you could defend to the reviewer. Evidence labels: **measured**, **official** (a venue or company document), **opinion** (practitioner advice).

## Contents

- 1. Severity by reader impact
- 2. Other labelling systems and how they map
- 3. Findings that are not defects by themselves
- 4. The three decisions
- 5. Findings that would add unsupported content
- 6. Verify the finding before acting
- 7. Choosing and ordering fixes
- 8. Multiple reviewers and repeated findings
- 9. Stop rules
- 10. Human gates
- 11. Report format
- 12. Contesting a finding and drift

## 1. Severity by reader impact

Judge by what happens to the stated reader, not by how loud the reviewer sounds.

| Level | Reader impact | Examples | Default action |
|---|---|---|---|
| Critical | The reader reaches a wrong conclusion, acts wrongly, or cannot tell what the document claims or asks. Also: a claim, number or quote the sources do not support; a contradiction between sections. | Number differs from source; missing step that breaks a procedure; main point absent | Fix before release |
| Major | The reader stalls, misreads an important part, or loses trust in the document. | Undefined term the brief does not cover; conclusion stronger than the evidence; answer buried under background | Fix before release, or record why not |
| Minor | The reader notices friction but recovers on their own. | Repeated example narrative; slightly loose heading; one long paragraph | Fix if cheap |
| Nit | A preference; the document works either way. | Synonym choice, comma habit, rhythm taste | Skip unless the author agrees |

Notes:

- A presentation problem and a structural flaw have different fixes. Do not label a missing experiment, source, or decision as a wording problem; wording cannot repair it. Name it, state it once, and stop rewording.
- Taste findings ("make it punchier") are nits unless tied to a reader consequence. Where a real author sample disagrees with a reviewer's taste, the sample wins.
- A severity you disagree with can be changed in triage; write the new level and why.
- A claim-evidence gap can often be fixed by narrowing the claim instead of adding evidence (official, TMLR). Offer that fix first.

## 2. Other labelling systems and how they map

Reviews arrive in other vocabularies. Map them before triage, then work in the four severity levels.

| Source vocabulary | Maps to |
|---|---|
| Conventional-comment labels (opinion): `issue` with `blocking` | critical or major, by reader impact |
| `issue` with `non-blocking`, `suggestion`, `todo` | minor, or major if the reviewer shows a reader consequence |
| `nitpick`, `thought`, `chore` | nit (non-blocking by nature) |
| `question` | needs author, or reject if the text already answers it |
| `praise` | not a finding; keep what it names, change nothing |
| Journal request marked "critical" versus "strengthening" (official, TMLR) | critical or major versus minor |
| Conference "essential" versus "nice to have" revision (official, AAAI-26) | major versus minor |
| Reviewer's numeric score | not a severity; it is one reviewer's overall mood. Triage the findings underneath |

When you write review comments yourself for someone else to act on (a pull request, a peer draft, an RFC), use the same shape: a label, an optional blocking or non-blocking decoration, a one-line subject, then the reason. Rules from public review guidance (official, company engineering practices; opinion, the comment convention):

- Say why, in terms of the reader or the system, not "I prefer".
- Comment on the text, not the person.
- Pair every problem with a direction when you have one.
- Do not leave empty praise; praise only what you checked.
- Approve when the change makes the whole better even though it is not perfect: no document is flawless, so hold out only for what makes the reader worse off.

## 3. Findings that are not defects by themselves

These come up in human and model reviews. By themselves they are not valid reasons to demand a change; treat them as a nit, a suggestion, or reject them with the reason. The list is adapted from a conference's reviewer guidance (official, ACL Rolling Review) and generalised.

| Finding as the reviewer states it | Triage |
|---|---|
| "Not surprising" or "contradicts what I expected" | Reject: expectation is not evidence. If the reviewer thinks it contradicts known work, they must name the work. |
| "Not novel" with no named prior work | Needs the reference; without one, reject |
| "No precedent for this approach" | Reject; absence of precedent is not an error |
| "Not state of the art" | Reject unless the document's own claim is about being best |
| "Too simple" | Reject if the simple approach supports the claim |
| "I would have used another method" | Reject unless the author's choice blocks the question the document asks |
| "Topic too niche", "only one language, dataset or client" | Reject if the scope is stated and the claims stay inside it |
| "Language errors" | Nit unless they change meaning |
| "Missing reference" | Minor, and only if the work is relevant to this claim and was available long enough before the deadline (the venue's own rule was three months) |
| "Run more experiments or analyses" | Suggestion unless the document's own claim needs them to stand |
| "Compare with a closed or inaccessible system" | Reject unless the claim depends on it |
| "Should have done X" | Accept only if leaving X out blocks the stated question or breaks a claim |
| "The limitations are a weakness" | Reject: an honest limitation is not a defect; a claim that ignores it is |
| "The authors or venue are not prestigious", "few citations" | Reject: not evidence about validity |
| Reporting-checklist box not ticked | Not by itself a reason to reject; check whether the missing item affects a claim |

Transfer to non-research documents: a reviewer who wanted a different document ("I would have written a longer memo", "I like cover letters with a story") is giving taste unless it ties to what this reader needs.

## 4. The three decisions

For each finding, choose exactly one.

**Accept.** The finding is true of the text, matters to the stated reader, and has a fix that stays within the material. Write the planned smallest edit.

**Reject.** Write one line with evidence. Valid reasons:

- The text already says it, at a quoted location.
- The finding contradicts the source; cite the source line.
- The reader brief says the reader already knows this (audience boundary).
- The fix would add a claim, number, quote, name, credential or example the material does not support.
- The finding is a style preference against the author's sample or stated style.
- The reviewer misread: quote the passage and say how.
- The finding is out of scope for the document type or the length limit.
- The author has already confirmed this choice (give where).
- It is one of the non-defects in section 3.

Invalid reasons: "I disagree", "that was intended" (a reader cannot see intent), "too much work" (that is a cost decision: accept it and list it under remaining), "the reviewer is a model".

**Needs author.** The finding is plausible but only the author can answer: a missing fact, a choice between two reasonable framings, an unstated audience, a claim the author must confirm. Write one plain question that names exactly what is missing and what would settle it ("Do you have an approved resident quote and a savings figure with its basis? If not, leave the benefit out."). Ask only for the evidence, not for a wider decision about the document's purpose. Use an `[ASK AUTHOR: <question>]` or `[VERIFY: <what, against which source>]` line only when the question has to travel inside a file the author will edit. Never put a marker, or the question, in the artifact or in any revised text: leave the spot as it was, drop the sentence, or state the gap plainly in reader language ("The notes do not give a date."). Do not fill the gap yourself.

## 5. Findings that would add unsupported content

Reviewers, especially models, like to propose "add a concrete example", "include a statistic", "mention the benefit". When the example or number is not in the material:

1. Reject the fix as written.
2. If the gap is real (the reader would stall), convert it to needs-author in the findings with the exact missing item. The artifact gets no placeholder.
3. If the author supplies it, accept the finding then.

Specificity comes from the user's material, never from the reviewer or from you. A reviewer may also propose a citation: it enters the text only after someone has checked that the source exists and says what the sentence claims (invented references are a documented failure of model-assisted writing and reviewing; official, 2026 ICLR retrospective). A reviewer who asks for citations to their own work gets the same check; if the work does not bear on the claim, reject.

## 6. Verify the finding before acting

The first question about any review is whether it is good enough to act on. A validated instrument for review quality (measured, a 1999 scale tested for reliability) scored a review on five aspects of the manuscript and two aspects of the review itself: constructiveness and substantiation. Apply the same two before accepting anything.

1. **Substantiated.** The finding has a location, a quote and a reason. A finding with none is returned to the reviewer as "no evidence"; it is not accepted by default or rejected by default.
2. **Checkable.** Open the cited location and confirm the quoted words exist. A model reviewer can quote text that is not in the document; a missing quote voids the finding.
3. **Constructive.** It says what would fix it, or names the missing evidence.
4. **Context read.** The reviewer saw the whole artifact and the reader brief, and the finding is not answered elsewhere in the document.
5. **Severity defensible.** A critical or major finding states the failure the reader would hit and why nothing already in the text prevents it. A top severity with no scenario drops one level (opinion, from code-review practice).
6. **Confident.** Where the reviewer marks its own confidence below roughly 80%, treat the finding as a question, not a defect (opinion). Confidence is a note on the finding, not a vote weight.
7. **Merged.** Combine findings that point to one cause; one cause, one fix, one line in the report.
8. **Zero is allowed.** A review that confirms the text is fine is a valid review. Do not ask for more until something turns up.

Typical false findings: the text already says it elsewhere; the "missing" item is out of scope for the genre; a genre convention read as an error; a reader limitation taken as a text defect (see the stall classification in SKILL.md).

## 7. Choosing and ordering fixes

1. Fix in dependency order: purpose and structure, then claims and evidence, then paragraph flow, then sentences, then surface. Do not polish a paragraph that may be cut.
2. Make the smallest edit that removes the defect. Keep the author's voice, claims, qualifiers, negations, numbers, names and structure unless one of those is the defect.
3. One finding, one edit. Do not bundle a "while I was there" rewrite.
4. Prefer deleting a repeated passage to rewording it. A repeated example is told fully once and called back briefly later.
5. Reviewer-required qualifiers (a hedge a reviewer asked for earlier) stay unless the reader impact changed; wording may change if meaning, scope and strength stay identical.
6. After fixes, diff the text against the version the reviewer saw. Small softenings across rounds can add up to a changed claim; undo any that changed meaning.
7. A limit on proposals, not on search. A scope limit tells a reviewer what to propose ("only fixes for something that happens in this document or for this reader"); it never tells it to look less. Discard a proposed fix against a case the document or its reader cannot meet (over-defence), and keep any real defect found while searching (opinion, from loop experience: real defects surfaced at a low rate across many rounds while most dropped proposals were over-defence).

## 8. Multiple reviewers and repeated findings

- Two reviewers raise the same finding: raise confidence, not severity automatically.
- Reviewers contradict each other: record both, apply the reader brief and the author's sample, and send the unresolved ones to the author. Do not split the difference in the text. Disagreement between reviewers on the same text is normal (see [calibration](calibration.md) section 6).
- A finding repeated in round two that you rejected in round one: reconsider once, and keep the rejection only with a stronger reason.
- Reply with no verdict line, or cut off before it: treat as `revise`, and as a failed review, not a partial pass. Rerun in a new session (the whole artifact, or the part that was missed) before any stop rule counts it.
- Reply says `ready` but lists no findings, no "no critical or major findings" line, and no scores against the stated threshold: not a pass. Ask in a new session for the checked list. If the reply covered only some sections, record those sections in the report and treat the rest as not reviewed.
- Reply with only praise: valid as a result, but check that the prompt did not contain leading language; if it did, rerun in a new session with a cleaned prompt.
- Reply that is long and generic with few specific findings: a known pattern of model reviewers (see [calibration](calibration.md) section 8). Ask a new session for the top three problems with quotes; do not triage the volume.
- A human-looking review that is plainly generic, wrong or model-written: when it is a review of your own submission, answer its factual errors on substance and, if a venue allows it, report it to the chair with evidence (see [venue-rules](venue-rules.md)).

## 9. Stop rules

Stop when any of these holds:

1. No accepted critical or major findings remain after a fresh round that finished and covered the whole artifact.
2. The second round is complete. The cap is two by default; a third needs the user's approval.
3. What remains needs evidence, a decision or a specialist you do not have; list it as open.
4. Only minor findings and nits remain; list them, apply the cheap ones, and stop.
5. Three revisions in a row changed nothing substantial; ask whether something can be cut, then stop rewording.
6. The user says stop.

Do not loop on "edit, re-review, repeat until clean". The reviewer is a sensor; using it as a target teaches the editor to please it (measured for same-model self-refinement: ratings rise while quality stalls). Re-run only to confirm that a named accepted finding is gone, in a new session.

Who may declare the loop finished: a mechanical gate ("did it run", "does the file exist", "do the numbers match the source") may be judged by the same agent that does the work. A quality gate ("is it clear", "is it correct", "is it persuasive") needs a different model family or a human; a loop can drive revisions but cannot acquit its own output. Five passes by one family are one opinion with error bars, and a cross-family pass is a second opinion, not ground truth.

If the cap is hit with critical or major findings open, say so plainly, name each with the effort needed, and recommend either manual follow-up or a different approach. Do not claim the text is verified.

## 10. Human gates

Stop for a person when the finding touches:

- Safety, security, medical, legal or financial statements: a domain expert or the author signs off; record what changed, why a human must look, and a risk level.
- Facts only the author can know: credentials, experiences, opinions, quotes.
- Anything that would send the text outside the author's control (publishing, emailing) unless the user asked for it.
- A decision about people (ranking, hiring, scoring a person rather than the text): out of scope for this skill.

## 11. Report format

Short and true. Match the shape to the request:

- **Focused triage of supplied findings (author-requested buckets):** When the author supplies a list of reviewer comments and asks you to sort them into named decision groups (such as act on / skip / needs your answer, or any custom bucket labels the author specifies), group the findings directly under those exact headings. Write one concise bullet per finding: the finding ID, the source-backed reason (quoting the draft or source when contradicting or verifying a claim), and either a concrete, ready-to-apply fix (for accepted items) or one plain question (for author-decision items). Skip the full-review metadata header block (`Independent review:`, `Depth:`, `Fresh-reader test:`, `Rubric:`, `Not covered:`) and skip wide multi-column table padding. Every verification rule in sections 4 to 6 still applies: reject fixes contradicted by the source, skip taste-only nits, and never invent figures, dates, quotes, or policy reasons.
- **Full review report (or when no decision buckets were requested):** For up to about six findings inside a full review report, a compact table (finding, decision, reason or next step) or short bullet list in the reviewer's order scans well. Any revised text delivered with it is clean: no markers, finding IDs or review notes. List what changed and why; what was rejected and why; what needs the author; what remains. Do not close with a recap of the table.

```
Findings: <n> total (critical <n>, major <n>, minor <n>, nit <n>)
Accepted: <n>   Rejected: <n>   Needs author: <n>
- F2 major, "<short quote>": added the deadline to the first paragraph. Reader impact: could not tell by when to act.
- F5 critical -> reject: "add a customer quote"; no quote exists in the material. Needs author: is there an approved customer quote? The draft is unchanged.
Remaining: <unresolved items, with reason>
Cost: <sessions, rounds>
```

For a clean text: "no accepted findings".

## 12. Contesting a finding and drift

A rejection in triage is a decision for the author, not a ruling on the reviewer. When the author (or user) disputes a finding that matters, or insists on a rejection the reviewer is likely to repeat:

1. Write a short card per contested finding, at most three per round: label (accept / partly accept / reject), the argument (already addressed, based on a misreading, out of scope), and the evidence (a quote, a source line, a section the reviewer can re-read).
2. If a ruling from the reviewer is wanted, run a separate verification job in a new session: the reviewer's own finding verbatim, the card's evidence as locations, and an instruction to open those locations and check them itself. A summary of the argument is not evidence. Label this verification; it never counts as a fresh review.
3. Ruling vocabulary: sustained (the card holds, drop the finding), overruled (the finding stands, keep the action), partly sustained (narrow the finding to what still holds). Withdrawn findings leave the must-fix list.
4. A rebuttal never fabricates evidence or misstates a result. Honest grounds are a factual error in the review or a point outside the document's scope. "Too costly" is not a ground; accept the finding and list it under remaining.
5. Before conceding that a concern cannot be addressed, try two different fixes (narrow the claim; add the limit; reframe). Only then concede, narrowly, and bound what is lost.

Drift: a suggestion that would change what the document is trying to do (a different audience, a different question, an added contribution) is a scope change, not a revision. Name it as drift, argue against it with evidence from the reader brief, or send it to the author as a decision. Do not fold it in as an ordinary fix.
