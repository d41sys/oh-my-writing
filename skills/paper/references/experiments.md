Load when: listing gaps at step 4 of `/paper`, or running approved experiments at step 6.

# Experiments step

The result files in a repository are usually what the author ran to convince themselves. A reviewer asks for more. Name the missing evidence before drafting, when it can still be produced, instead of apologising for it in a limitations section.

## What a reviewer will ask for

Read the evidence map claim by claim and ask each question that applies:

| Question | Typical addition |
|---|---|
| Is the difference larger than run-to-run noise? | More seeds (five or more when the claim is about a small gap or about variance), an interval or a test |
| Is one unusual run carrying the result? | More seeds, and the per-run values shown |
| Is the baseline as strong and as well tuned as the method? | Tune both with the same budget, or sweep the one setting that matters most |
| Which part of the method produces the gain? | An ablation for each added component |
| Does it hold beyond one setting? | A second dataset, model size or task |
| What happens during training, not only at the end? | Logged curves, when the claim is about stability, speed or dynamics |
| How sensitive is it to the main hyperparameter? | A sweep over that one value |
| Is there a simpler explanation? | The control that separates the two explanations |

Skip a question that does not bear on any claim. Three additions that each settle a claim are worth more than ten that fill a table.

## Propose

Add a table to the storyline, most valuable first:

| Addition | Claim it serves | Result that would support the claim | Result that would weaken it | Cost |
|---|---|---|---|---|

- Cost comes from the author's logs or README when they give a run time. Otherwise say the cost is unknown and that one timed run, once permitted, will settle it. State the hardware.
- Mark each one must, should or nice. A "must" is one without which the main claim cannot be made at the strength the author wants.
- Say what the paper can claim with none of them. The author chooses with that in view.

## Before running

1. Check the interview answer: permission to run, the time budget, the hardware. No permission means no runs.
2. Write `paper/work/protocol.md` before any new result exists: the exact commands, seeds, what is compared, the metric, and which outcome counts as support. An analysis chosen after seeing the numbers is labelled exploratory in the paper.
3. Use the project's own environment. If it is missing, an isolated throwaway environment is acceptable; changing the project's environment or installing into it is not, without the author's word.
4. Reproduce one existing number first, and time it. If the author's result cannot be reproduced within run-to-run noise, stop and tell the author: every later claim rests on those files. If the measured time puts the approved list over budget, run the list in priority order and say what will not fit.

## Running

- Write outputs under `paper/work/runs/`, never over the author's result files. Each run records its command, seed, code revision, library versions, hardware and wall time.
- Keep every run, including failed and surprising ones. Report every seed.
- Stop at the time budget and report what finished.
- Code inside the repository is run as the author wrote it. A bug found on the way is reported, not silently fixed; if a fix is needed for the experiment, say what was changed.

## After running

- Update the evidence map and the figures from the new files.
- If the results support the approved story, continue.
- If they contradict it, stop and show the author the storyline rebuilt around what the evidence now says. A paper is organised around its strongest true finding, and that may no longer be the one planned.

## When nothing may be run

Each gap becomes a limit stated once, in the limitations section, and the claim is narrowed to what the existing files support. The reply lists the experiments as the fastest way to a stronger paper.
