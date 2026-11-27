# Pre-registration: v-writingbench-fresh

Written on 27 November 2026, before any WritingBench run of the revised skills and before the in-house gate results were read. The rules below decide what the runs mean; they do not change after the results are known.

## What is tested

The revisions made after the first two WritingBench runs (25 and 27 November): structured-drafting 1.16.0, evidence-grounded-writing 1.16.0, report-writing 1.22.0 (commits 31728a6, 3716bfa, 7d35065). A request that asks for example cases gets typical cases introduced as examples, a stated length is a target, and two descriptions now cover drafting from a written request alone. `variant-pre` is the skills at ca5388e, the state both earlier runs used.

## Runs

0. **In-house gate.** Cases structured-drafting/*, evidence-grounded-writing/*, report-writing/*, post-writing/*, reader/*, style/* (41). Conditions skill and variant-pre, one repetition, writer gpt-5.6-luna on omp. Output `inhouse-luna`.
1. **Run A, fresh requests.** `writingbench.py prepare --seed 11 --exclude-seed 7 --per-domain 10`: 60 requests, none of them in the earlier sample. Conditions baseline, skill, variant-pre. Writer gpt-6-luna, judge claude-haiku-5-5. Output `wb-fresh-luna`.
2. **Run B, fresh requests.** The same 60 and conditions. Writer claude-haiku-5-5, judge claude-haiku-4-5. Output `wb-fresh-haiku`.
3. **Run C, old requests.** The seed-7 sample of the 27 November run: its finished runs are kept, its skill runs are relabelled variant-pre, and only the revised skill condition runs again. Writer claude-haiku-5-5, judge claude-haiku-4-5. Output `wb-old-haiku`.

## Decision rules

All intervals are the 95% bootstrap intervals `writingbench.py score` reports, on requests both sides finished.

1. **Gate (decides whether runs 1 to 3 go ahead).** In run 0 the skill condition passes no more than two cases fewer than variant-pre, and passes post-writing/launch-post-story-requested-none-given if variant-pre does. One repetition per case is about as noisy as that margin, so a miss is not a verdict: the outputs of the cases that changed are read, and the runs go ahead only if none of the failures comes from the revised rules.
2. **H1, overall gain (decides what the site may claim).** Run A, skill minus baseline over all scored requests. A gain is claimed only if the interval's lower end is above zero.
3. **H2, gain when used (the planned version of the split first seen after run 1).** Run A, skill minus baseline on the requests where the skill condition opened one of our skills. Lower end above zero: "scored higher on the requests where it opened a skill". Upper end below zero: "scored lower on those requests". Otherwise: no claim. The subset is chosen by the skill arm's own behaviour, so either result describes those requests and is not an effect of opening the skill.
4. **H3, the revision helped.** Run A, skill minus variant-pre. Lower end above zero: the revision helped. Upper end below zero: it hurt, and is rolled back.
5. **H4, the description changes made a small model open the skills.** Run B, the number of requests on which skill opened one of our skills is at least 10 higher than for variant-pre. Otherwise the description change is reported as having no effect.
6. **No regression on the old requests.** Run C, skill minus variant-pre: the interval's upper end is not below zero.

## What does not count

- More than 10% host errors in any condition of a run makes that run inconclusive; it is resumed, not read.
- Domain-level means (10 requests each) are reported but decide nothing.
- Run C reuses requests the revision was designed on, so it can show a regression but not a gain.
