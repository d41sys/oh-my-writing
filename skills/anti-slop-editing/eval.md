# anti-slop-editing eval

Answer each check pass or fail. Fix every failure before returning.

## Mode and scope

1. Did you work in the mode the request calls for (`rewrite` when a text that is stiff throughout should sound natural, `edit` when it is mostly fine or signed off), and say so when you assumed it?
2. In `detect` mode, is the source text left unrewritten and byte-identical (any saved report written to a separate file), and free of an authorship verdict? Does each finding quote its whole pattern (both halves of a staged contrast) rather than a fragment?
3. Did every change stay inside the scope the user authorized? In `edit` mode, are untouched paragraphs exactly as they were, and is each change better than the source wording rather than only different? In `rewrite` mode, is any sentence still the old stiff one with a few words removed (say it aloud: would this author say it to this reader)? Read as its reader would, does the edited text still run in whole sentences, with the source's paragraph breaks, every figure next to what it measures, and each request the author made of the reader still there in plain words?
4. If the text needed no justified edit, did you say so and return it unchanged instead of making cosmetic changes?

## Findings quality

5. Does every finding quote the exact span, name the pattern, and say what it costs the reader?
6. Did you check each candidate against its exception (technical sense, genre norm, deliberate rhetoric, author habit) before calling it a finding?
7. Are findings ranked by impact and grouped by shared cause, with weak single hits left out or labelled as judgment calls?
8. Did you avoid padding the report with "scanned, nothing found" categories or invented concerns?
9. Did you leave alone the habits the author shows in their own text or sample (dashes, fragments, hedges, asides, bold)?
10. Did you avoid treating a count (dashes, bullets, bold, word hits) as a target to reach? If the user named a house rule that forbids a mark, is that mark gone from the edited prose (a `--ban` scan exits 0, or the report says it was checked by reading), while quotes, code and URLs keep theirs?
11. Did you leave a genuine question to the reader, a real label ("Result: 42 ms", "Steps to reproduce:") and an FAQ alone, and cut only staging such as "The best part?", "Here's the thing:", "Plot twist:" or a question answered at once?

## Preservation

12. Do all claims, scope words, numbers with units, names, dates and conditions in the source still appear in the output, unless a justified finding or a requested change removed them? Did a specific benefit, reason, admission, limit or denial inside the puffery survive as one plain clause beside its fact? And did nothing generic come back in plainer words (a value statement, a slogan, "always happy to help", a closing paragraph that sums up the changes)?
13. Are negations, certainty levels and hedges the same as in the source, with no hedge deleted that the claim needs and none added?
14. Are causal links, ordering, ranking and attribution unchanged, including after any merged or split sentences?
15. Are quotes, citations, code, inline code, URLs, paths, frontmatter and data tables byte-identical, unless the user asked to change them?
16. Did you add nothing new: no fact, number, quote, source, experience, reaction, opinion, stake or confidence that the source or the user did not provide?
17. Where a fix needed a missing fact, did you leave the original span or cut it (listed in What changed), without inventing a value and without a marker in the edited text, and put the question in the reply as an `[ASK AUTHOR: ...]` or `[VERIFY: ...]` line, one for each unsupported claim that was cut (listing the cut in What changed does not count as asking)?
18. Did you delete without a question only framing that asserts nothing checkable (a staged setup, "a testament to", a bare value claim), keep the fact such framing rode on, and list each removed span in What changed?
19. Did you run the two-way check (what was lost, what was added) and tie every changed span to a finding or a requested change?
20. In `edit` and `rewrite` mode, is the edited text free of gap markers (`[ASK AUTHOR]`, `[VERIFY]`, `[UNTESTED]`), notes to the author, process narration ("I removed", "as requested") and `[source: ...]` tags, with gaps left as written or cut, and every question in the reply (also in `open-questions.md` beside a saved file)? Exception: the user asked for a draft to edit.

## Voice and no new fingerprint

21. Would the author still recognize their voice, with register, rhythm and quirks intact?
22. Did you avoid swapping stock words for other stock words, adding staccato fragments, forced slang or invented asides?
23. Did you vary your fixes so the edit does not repeat one new formula?

## Honesty of the report

24. Does the What changed list match the delivered text, with no phrase listed as removed that is still present?
25. Does the report say which checks did not run, labelling reading-only checks as model-only, call a clean script run "no mechanical errors" rather than "meaning verified", and report "scanner clean, structure not clean" whenever `slop_scan.py` returns zero candidates while structural tells remain (bold run-in headings in letters, generic or mismatched mission, one-aphorism-per-paragraph rhythm, tidy templated closer), without padding the report with process claims the reader cannot use?
26. Are residuals (kept, protected, source-blocked, pass limit, still vague after the edit) listed with a one-line reason each?
27. Did you stay within two editing passes, and state how many were used and why you stopped?
28. Is the edit in the language of the draft? For Vietnamese text, did you skip the English word lists and say that lexical lists do not transfer?
29. Did the output avoid any claim or hint about who wrote the text?

## Reads like a person

30. Does the output avoid adding what the audit removes: no new headings, lists, bold, signposting or repeated caveats, no point stated twice, and the author's person and register kept? In `detect`, does the reply answer what was asked in plain sentences, without a severity scheme, an editing plan or a summary the user did not need?
30a. Read each paragraph aloud: does any run of sentences state fact after fact without saying how one bears on the next? Is each relation the source contains said, with no cause, contrast, consequence or observation that the source does not contain, no clause that restates its own sentence, no link word on a sentence that only adds, and no sentence swollen to three ideas? When the passage came from a longer document, was the missing reason looked for there, and can each one brought in be pointed to?
31. Does the edited text open with what changed or what the reader must do, with no sentence kept that only states the conclusion of the next one or describes the thing without saying anything about it, and with every scope fact the source states (who, for what, limits) still present as a plain statement? Did you add no greeting or sign-off the source lacked?
32. When a stock lead-in ("Studies show that") stood beside a citation, did you drop the lead-in and leave the citation byte-identical?
33. In `detect`, when the user asked only what sounds off, does every finding name the problem and its cost without rewrite instructions, and are plain slips (a comma splice, a doubled word, two figures that measure different things set side by side) reported as ordinary findings?
34. For a small or local request, does the answer list just the edited lines, each with a short reason, and leave out the full audit and the full text, with one line naming any serious problem found elsewhere and left unfixed?

## Final read

Read the result once as the author. Would they accept every change, find nothing of theirs missing, and see nothing they did not say? If any answer is no, go back and fix it.
