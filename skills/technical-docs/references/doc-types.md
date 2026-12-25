Load when: choosing a documentation type, building a tutorial, how-to guide, reference page or explanation, untangling a page that mixes types, finding which reference file holds the parts of a given artifact, or planning how pages link.

# Documentation types

Adapted from the Diátaxis framework (Daniele Procida and contributors, CC-BY-SA 4.0); see the attribution in SKILL.md.

## Contents

- Classify with the compass
- Where mixing happens
- Tutorial
- How-to guide
- Reference
- Explanation
- Pick a type and parts for any artifact
- Mixed-page repair, quickly
- A request that mixes types

## Classify with the compass

Two questions place any piece of content. Apply them loosely and at any scale: a whole site, a page, a paragraph, a sentence.

1. Does this help the reader **do** something or **know** something?
2. Is the reader **studying** (building a skill) or **working** (a real task in front of them)?

| | Studying | Working |
|---|---|---|
| **Doing** | Tutorial | How-to guide |
| **Knowing** | Explanation | Reference |

Reader signals to listen for:

| The request sounds like | Type |
|---|---|
| "I'm new, teach me", "get started", "first project" | Tutorial |
| "How do I rotate the key", "set up X with Y", "fix error Z" | How-to |
| "What does `--force` do", "list the config keys", "endpoint schema" | Reference |
| "Why does it work this way", "when should I choose A over B", "how does it fit together" | Explanation |

Two caveats:

- A tutorial is defined by the reader's relationship to the subject, not their seniority. A senior engineer learning a new tool still needs a tutorial; they just move through it fast.
- Exactly four types cover what a practitioner needs. If content seems to fit none, it usually belongs to a fifth artifact (README, changelog, PR body) or is two types fused together.

## Where mixing happens

Each pair of neighbours shares one axis, so each pair blurs:

| Pair | Shared axis | Typical leak |
|---|---|---|
| Tutorial and how-to | Both guide action | A how-to written as a friendly lesson; a tutorial full of real-world options |
| How-to and reference | Both serve work | Option tables pasted into steps; steps pasted into reference entries |
| Reference and explanation | Both hold knowledge | Design arguments inside a parameter description |
| Tutorial and explanation | Both serve study | A lesson that stops to lecture |

The worst collapse is tutorial into how-to. The fix for every leak is the same: keep each page anchored to a single mode, move out-of-mode text to the page whose reader needs it, and replace the cut passage with a link. Keep design rationale, trade-offs and authorial opinions inside explanation sections rather than embedding them inside reference entries or procedural steps.

Allowed inline: one sentence that prevents an error ("Run this with `--dry-run` first; a rollback locks the table"). Move out: a paragraph of history, a comparison of designs, a full parameter list.

Taking explanation out of a tutorial often exposes a spot where the learner was expected to work something out alone. That is a gap in the lesson, not a style issue; fill it with an action and an expected result.

## Tutorial

**Reader**: new to this, wants to gain skill, will follow where led. **Job**: a guided experience that ends with something working and the learner feeling capable.

Build it like this:

1. Name the outcome in one concrete sentence near the top (for example, what the learner will have running by the end). Say what will be built, not what the learner will "understand" or "learn"; point out in passing what the learner should notice. The wording is yours; no fixed opening formula, and the author's person ("we", "you") and register stay. State the learning goal as a real outcome (what they can now do), not an abstraction.
2. Choose a bounded exercise that finishes in one sitting and yields something real. The exercise is meaningful (a visible achievement), completable, logical in sequence, and complete enough to touch every tool and concept the lesson promises.
3. Fix the environment: exact tool versions, a starting repo or files, and a way to reset if a step fails.
4. Write one path. Offer no "or use X instead", no database menus. Required platform branches are the only forks, and they are labeled.
5. Give every step an action and a result. Use ordered imperatives: "First, run ...", "Now open ...". After a step, show the output the learner should see; if the command is silent, say silence is success.
6. Show results early and often. Even the smallest step produces something the learner can interpret. Link cause to effect.
7. Warn before surprises ("this prints about a hundred lines of log") and name a known wrong-turn sign ("if the output lacks `listening on :8080`, the server did not start; recheck step 3").
8. Stay concrete: this file, this command, this output. Let general ideas emerge from specifics; park theory behind a link.
9. Spell out embodied basics a learner cannot guess: which terminal, where to type, how long to wait.
10. Close by describing what the learner has accomplished, then link to the next how-to, the reference and the explanation. If the learner gave a vague goal or none, ask before writing; a vague mission is worse than none.

Goal check: success means the learner gained skill, not that the artifact exists. If they stop halfway, they should still have gained something.

Reliability is the bar. Every promised result must appear for every reader, so test in a clean environment and, when possible, with someone who has not seen the draft. Budget regular maintenance: one product change can ripple through the whole lesson.

Seed data teaches too: realistic names instead of "Test Client", one record per interesting state, records that show relationships.

## How-to guide

**Reader**: knows the basics, has a goal, owns their own system. **Job**: get one job done correctly, adaptably.

1. Title it "How to <goal>" and frame it around the user's goal, not around what a tool can do. One guide answers one question; two goals mean two guides.
2. Open with one or two sentences: the problem and what the guide delivers ("This guide shows you how to ...").
3. List prerequisites and required state. Do not reteach how to use the tools.
4. Write steps in dependency order; group related changes; reduce context switching; make each step verifiable. Steps may be thinking and decisions ("choose the replica count based on read load"), not only keystrokes.
5. Handle real variations with conditional imperatives: "If you run a replica, set `role=replica` and skip to step 5."
6. Add the realistic failure cases next to the step where they occur: symptom, likely cause, check, fix.
7. Point to reference for every full option list instead of repeating it; point to explanation when a choice needs background.
8. Start and end at meaningful points. A how-to need not run end to end; it must adapt to the reader's setup.
9. Prefer one default path with a narrow escape hatch to a menu of alternatives.

Skeleton: title, intro sentence, prerequisites table (requirement, version, how to check) with one command that verifies them all and what it should print, numbered steps (each headed or led by a verb; action, one-clause reason if non-obvious, command, expected output), verification, troubleshooting, related links. Show real trimmed output at checkpoints, not "you should see output". After an error-prone step, list the causes people actually hit, each as symptom, likely cause, check, fix; take them from issues, logs or your own run, not from guesses. Add "last verified on <version>" only when someone will keep it current; add time and difficulty only when they are measured.

Fragility sets freedom. When many approaches work, give guidance and reasons. When one preferred pattern exists, give a template with parameters. When an operation is fragile or order-bound, give the exact commands.

## Reference

**Reader**: mid-task, wants a precise fact fast, never reads front to back. **Job**: state the machinery completely and consistently.

See [reference and API](reference-and-api.md) for entry layouts. Core rules:

- Describe, do not instruct, teach, persuade or argue. Neutral voice, no marketing adjectives.
- Mirror the structure of the thing described (API routes, module tree, command tree, schema), so gaps are visible to maintainers and lookup is predictable. Mirror without forcing: do not bend the page into an awkward shape just to match.
- Use one layout for every entry. Readers must find types, defaults, constraints and errors in the same place every time.
- State rules as plain constraints: "Required. Cannot be combined with `--stdin`. Invalid when `mode=raw`."
- Include a short, copy-runnable example per entry to show syntax and shape, not an end-to-end journey.
- Generated reference (from OpenAPI, type stubs, docstrings) keeps facts accurate but is not a whole docs set; tutorials, how-tos and explanation are still needed.
- Keep it in sync on every release. Accuracy, completeness and consistency are separate checks; a page can pass one and fail the others.

## Explanation

**Reader**: away from the keyboard, wants to understand. **Job**: build a durable mental model.

1. Anchor on a real or imagined "why" question; it bounds the topic. Titles read naturally after an implicit "About ...".
2. Give context: history, constraints, the forces that shaped the design.
3. Compare alternatives and state trade-offs: "Optimistic concurrency gives higher write throughput under low contention but costs retries under heavy conflict."
4. Open up the internals ("a client request reaches the router, which ...") so behaviour stops looking arbitrary.
5. Ground each point with a specific example and its implication; avoid floating abstractions.
6. Weave connections to related ideas, analogies and neighbouring systems.
7. Allow reasoned opinion and multiple viewpoints, labeled as such.
8. Keep it bounded: no step-by-step procedures, no parameter tables; link to how-to and reference.

Do not scatter explanation in small parcels across other pages. Give it a home (a Concepts, Background or Discussion section) and link from the steps that need it.

Architecture docs are explanation plus a map. Skeleton: one-paragraph overview, stack table (layer, technology, version), annotated directory tree two levels deep, key flows traced step by step (request, middleware, handler, store, response), configuration, deployment. Pick the diagram type by what it shows; see [reference and API](reference-and-api.md#diagrams).

Decision records are a short explanation: context, options considered, decision, consequences. Write one only when the choice would be costly to undo, would puzzle a later reader, and came from a real trade-off. Skeleton and rules: [release and decisions](release-and-decisions.md#decision-records-adrs).

## Pick a type and parts for any artifact

Decide the page type first, then load the file that holds its required parts.

| Artifact | Behaves like | Required parts (short) | Details |
|---|---|---|---|
| Tutorial, how-to, reference, explanation | The four modes | See the sections above | This file |
| Concept page, quickstart, troubleshooting page, FAQ, runbook, glossary, landing page | Mode-specific topic types | Per type: title form, parts, what to keep out | [topic types](topic-types-and-doc-sets.md) |
| README | A front door into all four modes | What it is, why, quick start, install, links | [README and PR](readme-and-pr.md#readme) |
| CONTRIBUTING, SECURITY, CODE_OF_CONDUCT, SUPPORT | Policy pages | Owner-supplied facts only | [README and PR](readme-and-pr.md#community-health-files) |
| Code walkthrough | Explanation anchored to real files | Reader, path, anchored steps, close | [README and PR](readme-and-pr.md#code-walkthroughs-narrated-tours-of-code) |
| Pull request description | Review aid | Summary, changes, evidence, risk | [README and PR](readme-and-pr.md#pull-request-descriptions) |
| Commit message | One-change record | Subject, why-body, footers | [README and PR](readme-and-pr.md#commit-messages) |
| Changelog, release notes | Dated reference | Categories per release, user-visible entries | [release and decisions](release-and-decisions.md#changelog) |
| Migration or upgrade guide, deprecation notice | How-to with before/after | Scope, breaks, steps, rollback, timeline | [release and decisions](release-and-decisions.md#migration-and-upgrade-guides) |
| ADR, design doc, RFC | Explanation of a decision or proposal | Context, options, decision, consequences | [release and decisions](release-and-decisions.md#decision-records-adrs) |
| API, CLI, config, library reference, man page | Reference | One layout per entry, errors, examples | [reference and API](reference-and-api.md) |
| Docstrings and code comments | Inline reference | Summary, contract, errors | [docstrings](docstrings.md) |
| Wording of any page | Rules | Voice, procedures, placeholders, accessibility | [style rules](style-rules.md) |
| Docs-set upkeep, checks, agent-facing files | Process | Freshness, link and example tests | [docs quality](docs-quality.md) |

Navigation and ownership across a whole docs set (links by type, one owner per fact, progressive disclosure, no empty skeletons) are in [topic types](topic-types-and-doc-sets.md#docs-architecture-and-navigation).

## Mixed-page repair, quickly

1. Highlight each paragraph with its reader state (do, finish, look up, understand).
2. Keep the dominant state; the rest moves or becomes a link.
3. Create a destination page only when the moved content is substantial and real; otherwise delete it.
4. Add links both ways.
5. Recheck the moved-out page's first line still states its own type's job.

## A request that mixes types

When a user asks for one document that spans types ("a tutorial that also documents every endpoint"), decide before writing:

1. Name the primary reader state (here: a newcomer learning by doing) and write that page to its contract. It uses only the endpoints the lesson needs.
2. Put the remaining material in its own page of the right type (here: a reference page listing every endpoint in one layout) and link to it from the spot in the tutorial where the reader would ask "what else can I call?". Link back from the reference.
3. Tell the user what you split and why, in the reply, naming each file ("the guide is `getting-started.md`; the separate reference page `configuration.md` lists every key"), so the change is visible and reversible. The page text itself does not narrate the split.
4. If the user explicitly wants a single file, keep one document but separate the parts under their own H2 sections, label each with its type, and make the reference part self-contained. Say it is a compromise.
5. Create the second page only when it has real content from the source; never a stub.
