Load when: the candidate is an opener, transition, announcement, performed reaction, rhetorical question, or a "not X but Y" or reveal shape.

# Framing and contrast patterns

Entries follow the layout in the [pattern catalog](pattern-catalog.md): Looks like, Cost, Fine when, Fix. Evidence tags: measured, documented, opinion (legend in the index). Where a measured result contradicts the common belief, the entry says so.

## Contents

- 1. Empty framing and throat-clearing
- 2. Performed voice
- 3. Contrast and reveal templates

## 1. Empty framing and throat-clearing

Words that announce, introduce or comment on content instead of delivering it.

### Era openers (`era-opener`)
- Looks like: "In today's fast-paced digital world", "In an era where", "ever-evolving", "In a world where".
- Cost: delays the first useful sentence and fits any document on any topic.
- Fine when: a history piece names and dates the era.
- Fix: open on the concrete problem, fact or claim.
- Evidence: measured as a phrase family (vendor corpus ranks "in today's fast-paced world" among the high-ratio phrases).

### Announcement phrases (`announce-note`, `stock-phrase`)
- Looks like: "It is worth noting that", "It is important to remember that", "Note that", "The reality is that", "When it comes to", "In terms of", "At the end of the day".
- Cost: the reader is told something matters instead of being shown it.
- Fine when: the next clause is a caveat that alters what the reader should do next, or the phrase is ordinary speech in a conversational voice.
- Fix: delete the phrase and keep the claim; recast "In terms of X" as the direct sentence.
- Evidence: contested. In a 2026 seven-model test on short forum replies, "worth noting" and "note that" were more common in the human replies (about 4 times), so do not read them as a sign of model origin; they remain filler to cut.

### Staged hooks, "Let's" constructions and scenario openers (`staged-hook`, `scenario-opener`)
- Looks like: "Let's dive in", "Let's unpack this", "Buckle up", "Imagine a world where", "Have you ever wondered", a first sentence that sets a scene with a time, place and atmosphere ("On a grey November morning...").
- Cost: performs excitement or atmosphere before delivering content; scene-setting first sentences in non-fiction were a named cue for expert readers.
- Fine when: tutorials, spoken scripts and fiction where the author's samples work this way and the scenario is then used.
- Fix: start with the content or the concrete scenario itself.
- Evidence: documented (annotator study on scene openers); "Here's the thing" and "Let's dive in" style signposting appeared in 24 of 4,199 model replies and 0 of 600 human replies, too few to rate.

### Audience sweeps (`audience-sweep`)
- Looks like: "Whether you're a beginner or an expert".
- Cost: claims everyone and addresses no one.
- Fine when: the two audiences really get different next steps.
- Fix: name the reader the piece is for, or cut the clause.

### Performed reaction, candor and attention (`stock-reaction`, `lingering-attention`, `hollow-intensifier`, `announced-feeling`)
- Looks like: "What surprised me most", "The line I keep coming back to", "To be honest", "I'm thrilled to announce".
- Cost: borrows the look of a personal response without content.
- Fine when: the author actually had the reaction, with or without a stated reason: a bare "my favorite part" or "the most surprising result" is their stance; mid-sentence "honestly" in casual voice.
- Fix: remove only the empty frame and keep the judgment itself ("What surprised me most was the 2 ms gap" becomes "The 2 ms gap surprised me"). If the text gives the reason, lead with it. Never delete the stance, and never invent a reaction, reason or experience to fill the gap.

### Restated importance (`importance-restated`)
- Looks like: "This matters because", "Here's why this matters", "the distinction matters", "matters more than".
- Cost: the claim of importance replaces the consequence.
- Fine when: a concrete consequence follows immediately.
- Fix: state the consequence; if the text has none, cut and flag the gap.
- Evidence: measured on the 2026 corpus ("matters because" 130 to 360 times the human rate on the newest models).

### Stock transitions (`transition-opener`)
- Looks like: sentence-initial "Moreover,", "Furthermore,", "Additionally,", "Ultimately,", "In addition," repeated.
- Cost: adds no logic; the reader senses a template.
- Fine when: the step really is additive and the connector is the lightest way to show it, especially in formal and academic writing.
- Fix: let the sentences connect by content, or use "and", "also", "but".
- Evidence: model-dependent. One model family leans on formal transitions; a seven-model forum test found stacked transitions below the human rate. Count a stack in one paragraph, not a lone "Moreover".

### Rhetorical questions and question runs (`rhetorical-question`, `question-run`)
- Looks like: "So what does this change for maintainers?", "Why should anyone care?", "Does it scale? Where does it fail? What did it skip?"
- Cost: a question the reader did not ask, used as a transition or a drumbeat; the answer was ready anyway.
- Fine when: a genuine question to the reader that the text then works through or leaves for them ("Do you want the short version or the long one?"), an FAQ, an interview, a survey, or a Socratic passage the author chose. The author's samples that use questions are voice.
- Fix: delete the question and state the answer or finding. One immediately answered question per piece is a habit, not a defect; a run of three is a pattern.
- Evidence: self-answered questions were more common in human forum replies than in 2026 model replies (measured), so judge by effect on the reader.

### Authority and sincerity phrases (found by reading)
- Looks like: "Make no mistake", "The truth is", "Let's be clear", "Here's the reality", "Plain and simple".
- Cost: asserts that the next claim is honest or decisive instead of supporting it.
- Fine when: quoted speech, or a spoken-word register the author uses.
- Fix: delete the phrase; keep the claim and add its basis only if the text has one.
- Evidence: opinion.

### Template sentence frames (found by reading)
- Looks like: "By leveraging X, teams can Y" (a sentence opening on "By" plus a gerund), "Think of X as a Y", "In the realm of", "This begs the question", "shed light on", "As we explore the topic".
- Cost: the frame is the same in every document; the content slot is an afterthought.
- Fine when: a teaching analogy that is then developed with the analogy's limits.
- Fix: write the subject-verb sentence the frame wraps.
- Evidence: opinion; two phrases ("shed light on", "as we explore") overlap an expert-annotator list.

### Roadmap announcements and dev-blog boilerplate (found by reading)
- Looks like: "In this post we'll explore", "Without further ado", "TL;DR:" with no summary after it, a heading that promises "Everything you need to know".
- Cost: tells the reader what is coming instead of giving it.
- Fine when: a long tutorial where a one-line map helps navigation, or a real TL;DR that carries the result.
- Fix: delete the announcement; put the result first.
- Evidence: opinion.

### Launch-copy introductions and slot-fill praise (`launch-intro`, `madlib-step`)
- Looks like: "Meet Flowdesk, your new favorite dashboard.", "Say hello to calm.", "Enter Flowdesk.", "a major step forward for AI infrastructure", "I recently had the pleasure of".
- Cost: any adjective or product name fits the slot, so the sentence says nothing about this product or result.
- Fine when: the piece is launch copy by design and the author's samples do this, or a measured result follows ("a first step toward the full API: it covers 4 of 11 endpoints").
- Fix: "Flowdesk is a treasury dashboard." State what it does or what was measured. Do not invent the capability.

### Affective adverbs (`affective-adverb`)
- Looks like: "Interestingly,", "Surprisingly,", "Remarkably,", "Undoubtedly," at the start of sentences.
- Cost: tells the reader how to react; two or more in a text read as filler.
- Fine when: once, and the text says what was expected and how the result differs.
- Fix: delete the adverb. Keep the fact; if the expectation matters, state it.
- Evidence: measured (2024 GPT-class models opened with "notably"/"interestingly" two to three times as often as human text; an open model used them less than people).

### Defended text and inline working (`caveat-stack`, `inline-arithmetic`)
- Looks like: a document where definitions, figures and diagrams each carry their own disclaimer ("The timing diagram shows the request path; it does not reproduce production load.", "The cooling curve is a sketch, not a calibrated model.", "These latencies do not establish that the cache size is optimal."), or a sentence that shows its subtraction ("a saving of 120 (1,450 - 1,330)").
- Cost: the text reads as written to a reviewer who might object, not to a reader who needs the point; working in a sentence makes the reader redo the calculation.
- Fine when: the limit changes what the reader should conclude or do; that one stays, once, at the claim. A worked example in a tutorial shows its working on purpose.
- Fix: keep the limits the decision depends on, in one place; cut the rest. Give the result in the sentence and move the working to a table or appendix.
- Evidence: documented; "does not establish" and "should be treated as X rather than Y" were nearly absent from encyclopedia text before mid-2026 (see corrective-framing disclaimers below).

## 2. Performed voice

Phrases that perform sincerity, wit or expertise in place of content.

### Performed insight and narrated candor (`performed-insight`, `narrated-candor`)
- Looks like: "Sit with that for a moment.", "Here's where it gets interesting.", "That's not nothing.", "Turns out,", "That's the part nobody mentions.", "The real story is", "Let me be upfront:", "Instead of burying this, I'll just say it:".
- Cost: cues the reader to be impressed or to trust before giving them the content; the sentence about honesty is not the caveat.
- Fine when: it sits inside a quotation, or the sentence names what is surprising and why. A disclosure (a limit, a conflict of interest, an uncertainty) is content and stays; only the announcement around it goes.
- Fix: delete the cue and keep the fact or caveat it introduced: "Let me be upfront: the sample was small" becomes "The sample was small."

### Self-labelled significance (found by reading)
- Looks like: "That final step is the bold one.", "This is the part that counts.", "Here is the key insight."
- Cost: the author grades their own sentence instead of letting it carry weight.
- Fine when: a teaching text points a learner to the step that matters and says why.
- Fix: delete the label; if the point is the key one, put it first or make it concrete.

### Fake-casual props (found by reading)
- Looks like: stage directions (*checks notes*, *sighs*), "yes, really", "hot take:", "PSA:", "unpopular opinion:", a verdict one-liner closing each paragraph ("Brutal."), a self-question volley ("Is it worth it? Absolutely.").
- Cost: borrows an informal voice from other writers; a casual register the author never uses is its own fingerprint.
- Fine when: the author's samples use them, or a platform convention (a thread's "PSA").
- Fix: delete the prop; keep the claim in the author's register. Do not add casualness the author lacks.
- Evidence: opinion.

### Infomercial and fake-candid hooks (found by reading)
- Looks like: "What if I told you...", "You won't believe", "I'll be honest with you,", "Nobody tells you this, but".
- Cost: a pitch voice in prose that should inform; the secret is usually ordinary.
- Fine when: marketing copy by design.
- Fix: state the finding.
- Evidence: opinion.

### Stock reaction and social endorsement framing (found by reading)
- Looks like: "This one's worth your attention.", "This blew my mind.", "Every founder should read this."
- Cost: a vote of confidence with no reason.
- Fine when: a recommendation between people who know each other, with the reason given.
- Fix: say why in one sentence, or cut.
- Evidence: opinion.

## 3. Contrast and reveal templates

Sentence shapes that stage a point by denying something nobody said.

### Denied-then-asserted contrast (`not-just`, `about-x-about-y`, `denied-then-asserted`, `split-denial`)
- Looks like: "It's not just a tool, it's a movement." "This isn't about speed; it's about trust." "Not because it was cheap. Because it worked." "Y rather than X."
- Cost: invents an opponent, then defeats them. It sounds deep and says less than the plain claim.
- Fine when: someone really asserted the denied half and the text says who or what measured it, the sentence is a literal correction of a claim someone made, or two measured options are being compared.
- Fix: state the second half directly, with its evidence. Keep both propositions: a stated value judgment ("about trust") and a limitation the pair leaves open survive the simplification. If the denied half was a real misreading, name it once. A literal correction stays as written.
- Evidence: measured, but split by form. "Rather than" was 4.3 times as common in model replies as in human ones across seven models; "not just X but Y" ran about 3 times in a large vendor corpus and rose more than fourfold in corporate communications from 2023 to 2025 (a business-press report). The exact form "it's not X, it's Y" came out below the human rate on short forum replies, though it is concentrated in the newest GPT-class model's output. Treat the family as a quality problem across all models and as a weak origin signal in short replies.

### Corrective-framing disclaimers (found by reading)
- Looks like: "should be treated as X rather than Y", "does not establish", "should be distinguished from", "not necessarily", "is not simply".
- Cost: the text corrects a mistake no one made, in a hedged official voice.
- Fine when: a real misreading is named, or a Limitations section states what a result cannot show.
- Fix: state the intended meaning once; keep a limit only if the evidence calls for it.
- Evidence: documented as a mid-2026 pattern (near absent before July 2026 in encyclopedia text); measured as 12 times the human rate on one model family in 2026.

### Comparison frames and avoided trade-offs (found by reading)
- Looks like: "less like a tool and more like a colleague", "more than a platform, it is...", "without sacrificing X", "without requiring Y", "without losing Z".
- Cost: promises one benefit with no cost; the comparison reaches for a metaphor where a spec belongs.
- Fine when: the trade-off was tested and the text gives the figure.
- Fix: state the benefit and any cost with numbers; drop the metaphor.
- Evidence: measured (the "less like a ... and more like" frame ran about 105 times the human rate on one family; "without losing/sacrificing/compromising" about 3 to 22 times on several).

### Negation chains and drumbeats (`negation-chain`)
- Looks like: "No setup, no waiting, no fuss." "It didn't ask. It didn't wait." "No bag, no things, no armor, just me."
- Cost: describes by absence and borrows a staccato beat to sound decisive.
- Fine when: compact microcopy beside a button ("Free to start. No card required."), or a list of real exclusions.
- Fix: say what actually happens, in order, from the source.
- Evidence: documented in fiction and marketing; short fragments were more common in human forum replies than in model replies (measured), so a fragment run alone is not an origin sign.

### Staged reveals, colon reveals and self-answered questions (`staged-reveal`, `colon-reveal`, `self-answered-question`, `self-answered-fragment`)
- Looks like: "Here's the thing:", "The kicker:", "Plot twist:", "The best part?", "One word: speed.", "What if I told you the cache was the problem?" (also a scenario opener), "The result? Faster builds.", "Why does this matter? Because...", "What changed? Nothing."
- Cost: manufactures suspense around ordinary information. The setup adds words and delays the point; the reveal is rarely a surprise.
- Fine when: a genuine question to the reader ("Do you want the short version or the long one? I can do either."), a real label or list introducer ("Result: 42 ms", "Steps to reproduce:", "Pro tip:" in a tutorial), an FAQ or interview, or a question a reader would really ask whose answer is new information ("Who owns the rollout? Nobody yet.").
- Fix: delete the setup and state the point as a plain sentence ("It runs offline."). Keep a colon that introduces a checkable list or value. The setup is framing; the claim after it stays.

### Crowd foil and teaser contrast (`crowd-foil`)
- Looks like: "While everyone else debated, we shipped." "Most people think X. They're wrong."
- Cost: makes an unsupported claim about unnamed others, and the teaser form withholds the point.
- Fine when: the rivals or the contrasting position are named and sourced.
- Fix: state what the author did, with the fact the source supports; drop the crowd.

### Mirror slogans (`less-more`)
- Looks like: "Less noise, more signal", "Think different, build better".
- Cost: symmetry stands in for content.
- Fine when: the slogan is the author's own and a brand line.
- Fix: replace with the specific change.
- Evidence: measured on one model family ("less X, more Y" comparisons ran about 80 times the human rate in 2026).

### Repeated punchline shapes (found by reading)
- Looks like: three paragraphs each ending on the same set-up-and-reversal beat; a concession ("Sure, it has flaws") followed each time by a dismissal; a run of stacked rhetorical questions with no answers.
- Cost: the device repeats until it reads as a template, not a choice.
- Fine when: one instance in a piece that is comic or theatrical by design.
- Fix: keep the strongest; state the rest as plain facts.
- Evidence: opinion.
