Load when: building the storyline (step 4) or drafting sections (step 6) of `/paper`.

# Paper spine (empirical ML and CS)

These are defaults for conference papers with experiments. The venue's own instructions win. Depart from a default for a reason the author can state.

## Contents

- The story
- Pick the argument
- Claims
- Page budget
- Abstract
- Introduction
- Figure 1
- Background and related work
- Method
- Experiments and results
- Limitations and conclusion
- Prose
- Checklist items
- Template and layout

## The story

Write these six lines into the storyline before any outline. If one cannot be written, the paper is not ready and the verdict says which line is missing.

1. **Gap.** What is not known or not possible today, shown by the closest earlier work.
2. **Question.** The one question that gap raises.
3. **Idea or finding.** The answer this work gives, in one sentence a reader could dispute. This is the contribution.
4. **Consequence.** What must be true if the answer is right, and so what the experiments test.
5. **Evidence.** The result that decides it, with its number.
6. **Implication.** What a reader should now do or believe differently.

Tests for the storyline:

- The contribution fits in one sentence. Two unrelated contributions are two papers.
- The story is built around the strongest thing the evidence shows, which is not always what the project set out to show. When the results cannot carry the planned story, rebuild the story; do not defend the plan.
- A reader who sees only the title, abstract, Figure 1 and the first page can repeat the contribution.

## Pick the argument

Most papers make one of a few arguments. Each needs every part of its case; a paper that makes two of three parts reads as unfinished even when the reader cannot say why.

| Kind of paper | The reader must come to believe | It fails when |
|---|---|---|
| A method that wins on an accepted benchmark | The comparison is fair, the margin is larger than run-to-run noise, and there is a reason the method works | Baselines are weak or untuned, one run, no ablation |
| A dataset or benchmark | It is needed, it was built soundly, and it shows something existing ones do not | Current methods behave the same on it as elsewhere |
| A different way to approach a task | The old and new ways really differ, one instance of the new way works, and it makes something possible | The one instance is sold as the best method |
| A simple baseline that matches complex methods | The complexity has a cost, the simple approach is close or better, and there is a reason it was overlooked | The baseline got more tuning than the methods |
| One view that covers several methods | Each method is a case of the view, and the view pays off in practice | A well-known method does not fit |
| A system that removes named obstacles | Each obstacle is real, each fix answers one obstacle, and together they move the larger goal | One change is credited with solving everything |
| An empirical finding or analysis | The question is open and matters, the answer is supported, and it changes what people should do | One setting is generalised to all |
| A replication or negative result | What the original claim was, that the attempt was careful, and what differs | Nothing shows the setup can produce a positive result |

Write the kind into the storyline. If the work fits none, state the argument in three parts in the same form and check the draft against them.

## Claims

- One main claim and up to two supporting ones, each a sentence a reader could dispute, all on one theme. Material that serves no claim goes to the appendix or out.
- Fit each claim to its evidence once, when it is written: one case shown ("there is a setting where"), shown across settings ("across the five datasets"), suggestive ("the results are consistent with"), or bounded ("for models under this size"). The wording table is in `evidence-grounded-writing`. A claim scoped this way is then stated without further hedging.
- Say what is new and what is not. Name the closest earlier work from the literature step and the difference in one sentence.

## Page budget

Take the page limit from the venue's current call, and record the link and date in `brief.md`. Give every section a share before drafting, summing to the limit. Defaults for an empirical paper, as shares of the counted pages:

| Section | Share |
|---|---|
| Introduction, with Figure 1 | 12 to 15% |
| Related work | 10 to 12% |
| Method or setup | 20 to 25% |
| Experiments and analysis | 35 to 40% |
| Limitations and conclusion | 8 to 10% |

A short paper keeps the same order with related work folded into the introduction. Details, extra tables and proofs go to an appendix, which most venues do not count.

## Abstract

Five sentences, in this order:

1. What was done or found.
2. Why it is hard or why it matters.
3. How, in terms a specialist can picture.
4. The evidence.
5. The strongest number, with its setting.

Do not open with the importance of the field.

## Introduction

Follows its share of the page budget; about a page at conference length. The method starts by page two or three.

The first paragraph is specific to this paper. An opening that could begin any paper in the field is deleted.

1. What was achieved and why it matters, a little fuller than the abstract.
2. The approach, and how it differs from the nearest earlier work.
3. The evidence: what kinds the paper brings, and what a reader should not expect to find.
4. The contribution list: two to four items, one line each, each pointing at a section.

Keep out: a survey of earlier work (it has its own section), future work, and any description of earlier work its authors would reject.

## Figure 1

Many readers look at Figure 1 before any prose. It shows the main idea or the main result, reads without the text, and its caption states the takeaway. Plan it first and place it on the first or second page.

## Background and related work

- Background holds only what passes three tests: needed to follow the paper, not new here, not known to most readers. The rest goes to an appendix.
- Related work comes from the literature step: two to four paragraphs, one per group, organised by approach or by question and never paper by paper. Each paragraph says what that line of work established and ends with how this paper differs.
- A related-work section with no citations, or with a placeholder, is not a draft. If the search could not be run, the section is built from the author's papers and the reply says the search is outstanding.
- Credit earlier work fully. A paper strong enough to publish does not need earlier work made smaller.

## Method

- A reader who accepts the problem and trusts the experiments can reimplement the idea from this section.
- Write the design and the reason for each choice: why this model, this comparison, this control. A list of what the code calls, in the order it calls them, is not a method section.
- Present the final design. Alternatives that were tried go to an appendix with the evidence for the choice.
- Implementation details (library, exact defaults, hardware, run time) take one paragraph at the end or go to the appendix.
- Define each symbol once.

## Experiments and results

Open the section with one sentence on what the experiments show together. Then, for each experiment:

1. The claim it tests.
2. The setup, in enough detail for an expert to rerun it; full detail in an appendix.
3. The result, pointing at the exact row, column or line of the figure or table.
4. What the result means for the claim.

Standards to meet or to state as limitations:

- Baselines are the strongest available and tuned with the same budget as the method.
- Each added component has an ablation.
- The number of runs is stated, and so is what the error bars are (standard deviation, standard error, interval).
- Splits and metrics are the same for every method compared.
- Hand-picked qualitative examples are labelled as such, with randomly drawn ones beside them.
- An analysis chosen after seeing the results is labelled as such.

Re-read each description of a figure against the data. A sentence that misdescribes its own plot is a common reviewer finding.

## Limitations and conclusion

- Limitations get their own section: assumptions, settings not tested, what the evidence does not show, where the method fails. It is shorter than the results. Future work is written here, as a limit of this work.
- The conclusion is two or three sentences: what was shown and why it matters. It adds no claim and no new caveat.

## Prose

- Lead each paragraph with its point; the first sentences of the paragraphs, read in order, tell the story.
- State what a figure or table shows before pointing at it, and say it again in the caption. Do not leave the reader to find the finding in the numbers.
- A claim that was scoped when written is then stated plainly. Cut stock qualifiers ("it should be noted", "to some extent", "may potentially"), and cut sentences that deny claims the paper never made.
- Order results by the argument, not by the order the experiments were run. A control or ablation sits beside the claim it tests.
- Give the number with its unit and comparison ("2.7 points above the tuned baseline"), not "significantly better".

## Checklist items

Venues commonly ask authors to answer these. Map each to an answer in `brief.md` or to an open question. Use the venue's current form; this list is a prompt, not the form.

- Do the claims in the abstract and introduction match the results and their scope?
- Is there a limitations section?
- Are assumptions stated and proofs complete, for any theory?
- Can the main results be reproduced from the paper, code or data?
- Are training details, splits and hyperparameter selection given?
- Are error bars reported and defined?
- Is the compute stated (hardware, time per run, total)?
- Are licences of existing code, data and models named, and new assets documented?
- Are societal impact, misuse safeguards, human subjects and AI-assistance statements covered where they apply?

## Template and layout

- Use the venue's official author kit for the current year, fetched from the venue's site or supplied by the author. Compile it unchanged first, then replace its content. Never edit the style file. With no venue chosen, use the kit of the venue the author named as most likely, and say so.
- Citation commands follow the template (`\citep` and `\citet` with natbib; `\cite` for numeric styles). Do not mix them.
- `main.tex` loads the venue template and inputs `sections/01-introduction.tex` and so on, in reading order.
- `refs.bib` holds only cited entries, each fetched as the literature step describes.
- Figures live in `figures/` as vector files, with the script or spec that made each one beside it.
- Labels use `sec:`, `fig:` and `tab:` prefixes. Every figure and table is referenced in the text.
- Edit `.tex` files with a script that performs literal string replacement (for example, Python), never `sed` with backslash escapes (`\v`, `\n`, `\t`), which silently corrupt LaTeX commands or whitespace.
- After every compile, verify the output PDF exists, and after any spacing or layout adjustment, render and visually inspect the affected page or crop to catch overlapping lines or uneven spacing.
