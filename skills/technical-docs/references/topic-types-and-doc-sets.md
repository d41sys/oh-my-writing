Load when: the page is a concept page, quickstart, troubleshooting page, FAQ, runbook, glossary or landing page; or you are planning, restructuring or maintaining the navigation and ownership of a whole docs set.

# Topic types and docs sets

The four modes in [doc types](doc-types.md) cover what a reader needs. Real docs sets also use smaller topic types that map onto those modes. Evidence: topic types come from the GitLab documentation style guide and Red Hat's modular documentation guide (published house standards); runbook rules from the AWS Well-Architected operations guidance (as of November 2026). The FAQ and glossary rules are practitioner convention, not measurement.

## Contents

- Topic types at a glance
- Concept page
- Task page and title forms
- Quickstart
- Troubleshooting page
- FAQ
- Runbook
- Glossary and landing pages
- Modular assembly
- Docs architecture and navigation
- Onboarding map

## Topic types at a glance

| Type | Mode it serves | Title | Must contain | Must not contain |
|---|---|---|---|---|
| Concept | Explanation | Noun phrase ("Rate limits") | What it is, why it exists, when it matters, links to tasks | Steps, parameter tables |
| Task | How-to | Verb phrase or "How to ..." | Goal sentence, prerequisites, numbered steps, result | Background paragraphs |
| Reference | Reference | Noun phrase | Complete facts in one layout | Teaching, selling |
| Quickstart | Tutorial, short | "Quickstart: <outcome>" | One path to a first success, expected output, next links | Options, theory |
| Troubleshooting | How-to | The symptom or the exact error text | Symptom, cause, fix, how to verify | Generic advice |
| FAQ | Mixed (links out) | "Frequently asked questions" or per product area | Real questions with a short answer and a link | New material that no other page holds |
| Runbook | How-to for operators | The situation or alert name | Trigger, access, checked steps, rollback, escalation | Design discussion |
| Glossary | Reference | "Glossary" | Term and one-sentence definition | Procedures |

Avoid generic titles such as "Overview", "Introduction", "How it works" or "Limitations": say what the page is about ("Billing cycle" rather than "Overview").

## Concept page

Reader: wants a working mental model of one thing before acting. Build: a first sentence that defines the thing; why it exists or the problem it solves; how it works in a few paragraphs, with one diagram if the structure is graph-shaped; when to use it and when not; related tasks and reference as links. No numbered procedure. One concept per page; if two ideas share a page, split.

## Task page and title forms

A task page is a how-to guide ([doc types](doc-types.md#how-to-guide)). The default title for a standalone guide is "How to <goal>". Many docs sets title tasks with a bare verb phrase ("Rotate an API key"); when the set already does, follow it, and keep the title a verb plus the object, not "Rotating keys" or "Key rotation". Within a page, a heading for a task starts with a verb, and a heading for a concept is a noun phrase.

Parts, in order: one sentence stating the goal; **Prerequisites** (plural heading, even for one item); numbered steps ([style rules](style-rules.md#procedures)); the result or a **Verification** step; links to troubleshooting and next tasks.

## Quickstart

Reader: knows the domain, wants the shortest path to first success with this product. Differences from a tutorial: a quickstart does not set out to teach concepts and may skip the explanation of why; it assumes more. Differences from a README quick start: it lives on its own page and can carry setup that the README must keep short.

Build: state the outcome and the time it takes only if measured; list prerequisites; one fixed path with the minimum steps; show the expected output; end with "Next steps" links to the tutorial, how-tos and reference. Every command is run on a clean environment.

## Troubleshooting page

Build each entry as its own heading:

1. **Title**: the exact error message, or the symptom in the reader's words. Reader searches for the message, so it appears verbatim in the heading or the first line.
2. **Cause**: one or two sentences on why it happens.
3. **Fix**: numbered steps. When a fix does not exist yet, label it "Workaround" and say what it does not solve and where the permanent fix is tracked; a "Resolution" fixes the cause.
4. **Verify**: what the reader sees when it works.

Rules: put troubleshooting last in a page; when a page holds five or more entries, give it a separate troubleshooting page and link it from the task. Order by how often people hit the problem. Take entries from issues, support threads and your own run, not from guesses. Delete an entry when the product no longer produces the error. Link to the reference for the error code instead of repeating its table.

## FAQ

Use only when the same question keeps arriving and no single page owns the answer. Write each question as the reader would ask it. Answer in the first sentence, then link to the page that owns the detail. Do not use an FAQ to hold facts that have no other home: if an answer needs steps, write a how-to and link to it. Prune entries whose answer moved. A short tool or feature page can instead use four parts: what the tool does, the moment to pick it up, the usual questions, and the sign that it is working.

## Runbook

A runbook is a procedure an operator follows under pressure, often at night. It must work without the author present.

| Part | Content |
|---|---|
| Title | The situation or alert name, exactly as the alert shows it |
| Purpose and trigger | What triggers this runbook; what the impact is |
| Owner | The team that maintains the runbook, and the date it was last reviewed |
| Access | Systems, roles and permissions needed before starting |
| Check | Commands that confirm the situation is what the runbook assumes, with expected output |
| Steps | Numbered; each with the command, the expected result, and what to do if the result differs |
| Verify | How to confirm recovery |
| Rollback | How to undo each risky step, or a plain statement that it cannot be undone |
| Escalation | Who to contact next and when; the contact list comes from the owner, never invented |
| Related | Dashboards, the matching reference, the incident template |

Rules: a runbook has a defined outcome; list tools and permissions up front; include error handling and when to escalate; keep it in a central, versioned place; have someone other than the author run it as a trial; mark destructive steps clearly and put the check before them; automate steps that are stable and keep the runbook as the description of what the automation does. A blameless post-mortem is a different document (`report-writing`).

## Glossary and landing pages

- **Glossary**: alphabetical; term, then a one-sentence definition that does not use the term; one meaning per entry; link from first use in the docs. Use the same name in the product, UI and docs; if they differ, list the alias.
- **Landing or index page**: a short list of sections, each with one line saying who it is for and what it holds, grouped by task or by product area. No content copied from the pages it links. Do not title it "Overview".

## Modular assembly

A modular docs set builds guides from reusable modules: concept modules, procedure modules and reference modules. Rules (Red Hat's modular documentation guide):

- A module covers one topic and does not contain other modules; an assembly (a guide or chapter) combines them in a fixed order.
- A procedure module has: intro sentence, Prerequisites, Procedure, Verification, and optionally Troubleshooting and Additional resources.
- A concept or reference module has no procedure.
- A module's text works wherever it is reused: avoid "above", "the previous section" and links that assume a place in a guide.

## Docs architecture and navigation

- **Readers jump.** Experienced users enter at reference, drop into a how-to for an edge case, and read explanation when evaluating a trade-off. Every page must stand alone and link to its neighbours.
- **Every page links outward by type**: a how-to links to the reference for its options and the explanation for its concepts; a tutorial links onward to how-tos; reference links to the how-tos that use it.
- **Do not plan a four-folder skeleton and fill it later.** Empty category pages and "TODO" stubs are broken promises. Improve what exists, and let structure form when accumulated edits demand a heading.
- **Complete, not finished.** Whatever is published must be accurate, useful and coherent now, even though the set keeps growing.
- **Fix docs in small loops.** Pick one page; ask what need it serves and whether its form matches; choose one change (add, delete, move, rephrase); make it; repeat. Do not throw away a messy docs set to start over.
- **Inventory before creating.** List the existing surfaces (README, architecture docs, decision records, runbooks, changelog, generated docs), map each to a role, and reuse them. When a role is missing, propose the smallest new section and ask before adding a new top-level file.
- **One owner per fact.** The fact lives in one place; other pages link to it. A docs set needs a place for rules and conventions, a map of what exists and who owns it, current status and blockers, and durable history and decisions. Keep each in one file and link between them: rules do not hold live status, the map does not become a dashboard, and history does not repeat every commit.
- **Instruction files for coding agents stay short.** An `AGENTS.md` or similar file lists setup, test, style and PR commands and points to the map; it does not copy the docs.
- **History is append-only.** Correct a stale claim with a dated correction, not a silent rewrite. For removed paths, keep a short table (path, why removed, replacement) while recreating them is still a risk. A removed feature's page is archived and marked, not silently deleted.
- **Progressive disclosure.** A main page gives the overview; deep detail sits one link away, not in chains that cause partial reads.
- **Do not claim docs are read automatically** unless a real mechanism loads them; otherwise say which page to read first.
- **Short reference sheets and cheat sheets** may drop surrounding prose; scannability wins. The four-mode model does not fit contract-first or regulatory specifications that must be reviewed and published as one baseline.
- **Update the page the change affects**: see [docs quality](docs-quality.md#keeping-docs-current).

## Onboarding map

For a codebase new joiners must navigate, a one-page map (a "codemap") beats a long tour. Parts: the date it was generated or checked; the entry points (the file that starts the app, the routing file, the job runner); a table of modules (path, responsibility, depends on); the main data flows in a line or two each; where the tests and config live. Regenerate or recheck it when the structure changes, and say its date. A walkthrough ([README and PR](readme-and-pr.md#code-walkthroughs-narrated-tours-of-code)) covers one path in depth; the map covers the whole in breadth.
