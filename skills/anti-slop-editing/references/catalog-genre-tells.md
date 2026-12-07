Load when: the text belongs to a specific genre (paper, review, marketing, social post, email, reply, fiction, docs or commits, reference article) and you want the patterns that genre attracts beyond the general ones.

# Genre-specific patterns

These entries add to the general patterns in the [pattern catalog](pattern-catalog.md); strictness per genre is in [genre calibration](genre-calibration.md). Entries use Looks like, Cost, Fine when, Fix. Evidence tags: measured, documented, opinion (legend in the index).

## Contents

- 1. Academic and scientific
- 2. Peer review
- 3. Marketing and product copy
- 4. Social posts
- 5. Email and outreach
- 6. Replies and comments
- 7. Fiction and creative prose
- 8. Documentation, commits and code comments
- 9. Reference and encyclopedic text

## 1. Academic and scientific

### Paper openers and coverage claims (`academic-opener`)
- Looks like: "In recent years, X has attracted growing attention", "With the rapid development of", "Extensive experiments demonstrate", "comprehensive evaluation", "pave the way for", "a plethora of".
- Cost: the opener fits any paper in the field; coverage claims name effort rather than the result.
- Fine when: a survey needs a scoping sentence and the next sentence names the gap; an experiment count follows ("on 6 datasets").
- Fix: open on the problem and what is missing; replace coverage claims with the datasets, metrics and effect.
- Evidence: documented (writer checklists); the vocabulary part is measured (see [vocabulary](catalog-vocabulary.md)).

### Anthropomorphic and inflated verbs for models and methods (found by reading)
- Looks like: "the model understands", "reasons", "grasps the nuances", "uncovers", "unveils", "a robust framework that leverages".
- Cost: overclaims capability; hides the measured behaviour.
- Fine when: the field's accepted usage ("attention", "learns") and defined.
- Fix: state the measured behaviour ("the model predicts X with Y accuracy").
- Evidence: documented.

### Base rates in abstracts (caution, not a pattern)
- Style words rose sharply in biomedical abstracts after 2022: at least 13.5% of 2024 abstracts showed signs of language-model processing, with field, country and journal estimates ranging from under 5% to over 40%, and the real figure is higher because writers delete flagged words. An excess of verbs such as "delves", "underscores", "showcasing" drove most of it.
- Use: raise the priority of a stock-word cluster in an abstract; never conclude from one word.
- Evidence: measured (a 2025 study of 15 million abstracts).

## 2. Peer review

### Generic review prose (found by reading)
- Looks like: a summary that paraphrases the abstract, a praise stack ("commendable", "meticulous", "innovative", "invaluable"), weaknesses such as "the experiments could be more comprehensive", no section or line references, no citations.
- Cost: no actionable content for authors; signals the reviewer did not read closely.
- Fine when: each point names a table, figure, claim or missing baseline.
- Fix: tie each comment to a location and a concrete request; delete praise that names nothing. When rewriting a review, do not invent strengths or weaknesses the reviewer did not state.
- Evidence: measured. In ICLR 2024 reviews a set of praise adjectives rose 10 to 35 times; the estimated share of text substantially modified by a model was 7% to 17% across several ML venues, with no detectable rise in a set of Nature-portfolio journals. Use rose near deadlines, in low-confidence reviews and in reviews with no citations; modified reviews were also more alike each other.

## 3. Marketing and product copy

### Pile-on closers and ad slogans (`unlock-potential`; others found by reading)
- Looks like: a claim followed by a comma and "no X, no Y" or a trailing "-ing" clause; "Say goodbye to", "Unlock the power of", "X, reimagined", "Take X to the next level", "Everything you need", "Join thousands of teams", `?!` punctuation.
- Cost: reads as a template; the product disappears behind the slot.
- Fine when: the piece is ad copy by design and the author's samples sell this way; a measured claim follows.
- Fix: describe what the product does, for whom, and the number that supports it.
- Evidence: opinion (copywriter checklists).

## 4. Social posts

### Hook line, one-line paragraphs and engagement tail (found by reading)
- Looks like: a first line built to stop the scroll, every sentence its own paragraph, "Here's what I learned:" before a numbered list, "I'm thrilled to announce", an emoji bullet per line, a closing question to farm replies, a block of generic hashtags.
- Cost: formats the post as an engagement product; the content is thin per line.
- Fine when: the author's feed posts this way and the facts are real.
- Fix: lead with the news or the result; keep paragraphs the length of their content; ask a question only if the author wants the answer.
- Evidence: documented (editor and platform checklists); opinion for the exact shapes. Many of these shapes are also ordinary human habits, so treat the pattern as a quality problem, not proof of anything.

## 5. Email and outreach

### Pleasantry openers, flattery asks and recap flattery (found by reading)
- Looks like: "Hope you're doing well", "I am writing to provide", a first sentence praising the recipient's work without naming a specific piece, "Thank you for your continued dedication", "I wanted to circle back".
- Cost: delays the ask; an unspecific compliment reads as a mail-merge field.
- Fine when: an established correspondence where the greeting is the convention.
- Fix: open on the ask or the news; if the author named a real piece of the recipient's work, keep it, and never invent one.
- Evidence: measured as phrase fragments on a vendor corpus (for example "i am writing to provide"); documented for the flattery form.

### Cover-letter and CV structural tells (`bold-runin-heading`; others found by reading)
- Looks like: bold run-in headings opening letter paragraphs (`**Experience.**`, `**Gaps.**`), an opening mission statement that belongs to a different role family or could fit any employer, one aphorism per paragraph ("Tools only matter when teams adopt them"), or a tidy templated closer that adds no concrete contribution.
- Cost: a hiring reader rejects the letter as templated even when `slop_scan.py` reports zero lexical hits ("scanner clean, structure not clean").
- Fine when: a public-sector criteria letter that requires headings, or an author whose own samples use a single earned maxim.
- Fix: report "scanner clean, structure not clean" when structural tells remain after a clean scan; in `edit`, remove run-in headings, cut aphorisms and templated closers, and align the mission to the target role from the author's material (or ask the author).

## 6. Replies and comments

### Reply as article (found by reading)
- Looks like: a short question answered with headed sections, three bullets and a summary; a reply that restates the question first; a closing offer to elaborate.
- Cost: the reader wanted the answer in one or two sentences.
- Fine when: the question asked for a structured comparison.
- Fix: lead with the answer; keep structure only for real lists.
- Evidence: opinion. In short forum replies, "rather than" and lists of three were the two most robust model markers (4.3 and 3.3 times the human rate); many other familiar tells were not.

## 7. Fiction and creative prose

Default mode is `detect`; creative voice is easy to flatten.

### Stock fiction patterns (found by reading)
- Looks like: a scene-setting first line with a time of day and weather, "No A, no B, just C", a sensory-detail catalogue ("the smell of rain and old paper"), mood words ("palpable", "unease", "weight of unspoken"), small stock gestures ("took a slow sip"), a neat reflective last line, interchangeable characters with no specific habits.
- Cost: the passage could belong to any story; nothing in it is specific to this one.
- Fine when: deliberate genre convention or the author's own style.
- Fix: report as an observation ("this passage could belong to any story"); suggest the author supply a specific detail; do not invent one.
- Evidence: measured for the mood-word set (100-fold in 2024 continuations); documented for the structural forms in a published novel dispute of 2026.

## 8. Documentation, commits and code comments

### Narrating comments and generic commit text (found by reading)
- Looks like: a comment that restates the next line ("// Loop through the items"), an apology or "carefully reviewed" note in a commit body, "Updated X to improve Y" with no detail, emoji in each commit subject, a README opening with "Welcome to" and a feature list where every bullet starts "Ensures", "Provides" or "Enables".
- Cost: noise beside the code; a reader cannot tell what changed or why.
- Fine when: a tutorial with deliberate comments, or a team style that requires emoji.
- Fix: delete comments that restate code; state the change and its reason in the commit subject.
- Evidence: documented (edit-summary and comment tells); opinion for the README forms.

## 9. Reference and encyclopedic text

### Lead and section patterns (found by reading)
- Looks like: a lead that treats a list's title as a proper noun ("The List of X refers to..."), an "Awards and recognition" section, a closing "Legacy" section, for species or places an overemphasis on ecosystem and conservation, a sentence per section that restates the heading.
- Cost: template content standing where facts about this subject should be.
- Fine when: a reference format that requires these sections.
- Fix: keep only sections with real content; ask for the facts rather than filling the section.
- Evidence: documented (encyclopedia cleanup guide).
