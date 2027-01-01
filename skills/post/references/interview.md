Load when: running step 2 of `/post`, or filling `brief.md`.

# /post interview

Ten questions. Each row gives the question, where a proposal usually comes from, and the step that uses the answer.

## The point

| # | Question | Propose from | Used by |
|---|---|---|---|
| 1 | Who is the reader, what do they already know, and what brought them here? | The channel, the product's users, the request | Storyline; review step |
| 2 | What is the one sentence the reader should be able to repeat afterwards? | The strongest result or change in the material | Storyline; every cut |
| 3 | What should the reader do next, if anything? Give the exact link or action. | A link in the request. Otherwise open | Closing lines |

## The material

| # | Question | Propose from | Used by |
|---|---|---|---|
| 4 | Which real things can the post stand on: numbers, a log, a screenshot, a quote, an episode with a date? | The artifact list from step 1 | Openings; proof in the body |
| 5 | What happened to you here that the files do not show: what went wrong, what surprised you, what you changed your mind about? | Never proposed | Story beats |
| 6 | What is the status of anything announced (planned, beta, shipped), and what must stay out or under embargo? | Changelog, release notes | Claim check; what is omitted |

## The frame

| # | Question | Propose from | Used by |
|---|---|---|---|
| 7 | Which channel or channels, what length, and which language (English or Vietnamese)? | The request | Shape and size; language; versions step |
| 8 | Which two or three pieces you wrote should this sound like? Is there a post by someone else whose form you like? | Writing by the author in the material | `author-voice` |
| 9 | Any fixed title, terms, product names or phrases to use or avoid? | README, earlier posts | Title; wording pass |
| 10 | What kind of piece is it: how-to, argument, story, announcement, explainer, comparison? | The takeaway and the material | Section order |

## Ask first

When more than five are open, these come first:

1. What happened that the files do not show (5). Always asked.
2. The sentence the reader should repeat, when the material supports more than one (2).
3. The status of anything announced, and what stays out (6).
4. The next step and its link, when the request gives none (3).
5. The channel, when it is not named (7).

## Asking

A question with a proposal reads like this:

> 2. Takeaway (proposed from `CHANGELOG.md` and the benchmark table): "Cold starts dropped from 4 s to 0.9 s after we stopped loading plugins at boot." Confirm, or give me the sentence you want repeated?

Keep each proposal to three lines. An assumption takes one.

## Never proposed

- An experience, opinion or feeling of the author.
- A call to action, link or offer.
- A quote from a customer or colleague that no file contains.
