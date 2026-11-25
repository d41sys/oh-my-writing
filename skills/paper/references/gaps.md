Load when: listing gaps at step 3 of `/paper`, or putting them in the storyline at step 4.

# Gaps a reviewer will raise

The result files in a repository are usually what the author ran to convince themselves. A reviewer asks for more. Name the missing evidence before drafting, while the author can still produce it, instead of apologising for it in a limitations section.

## What a reviewer will ask for

Read the evidence map claim by claim and ask each question that applies:

| Question | What would answer it |
|---|---|
| Is the difference larger than run-to-run noise? | More seeds (five or more when the claim is about a small gap or about variance), an interval or a test |
| Is one unusual run carrying the result? | More seeds, and the per-run values shown |
| Is the baseline as strong and as well tuned as the method? | Both tuned with the same budget, or a sweep of the one setting that matters most |
| Which part of the method produces the gain? | An ablation for each added component |
| Does it hold beyond one setting? | A second dataset, model size or task |
| What happens during training, not only at the end? | Logged curves, when the claim is about stability, speed or dynamics |
| How sensitive is it to the main hyperparameter? | A sweep over that one value |
| Is there a simpler explanation? | The control that separates the two explanations |

Skip a question that does not bear on any claim. Three gaps that each decide a claim matter more than ten that would only fill a table.

## Putting a gap to the author

In the storyline, list the gaps most serious first:

| Gap | Claim it limits | What the paper can say without it |
|---|---|---|

- Mark each one must, should or nice. A "must" is a gap without which the main claim cannot be made at the strength the author wants.
- The author decides each: supply the result, narrow the claim, or state the limit. Do not run the author's code to fill a gap.
- A result the author supplies later enters the evidence map with its file before any sentence uses it.

## In the paper

A gap the author leaves open becomes a limit stated once, in the limitations section, and the claim is worded to what the existing files support. The reply lists the open gaps as the shortest route to a stronger paper.
