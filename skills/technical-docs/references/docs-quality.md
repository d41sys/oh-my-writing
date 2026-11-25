Load when: reviewing a docs set for accuracy and freshness, setting up checks for links, examples or style, deciding when docs must change with code, or making docs readable by coding agents.

# Docs quality and upkeep

Evidence: the quality dimensions come from the Diátaxis framework; the process rules from the Write the Docs guide to docs as code and its documentation principles; the tool behaviours from each tool's own documentation (checked November 2026). Tools named here are examples; use the project's own.

## Contents

- What quality means
- Docs as code
- Keeping docs current
- Automated checks
- Human checks
- Docs for coding agents

## What quality means

| Check | Question |
|---|---|
| Accuracy | Does each statement match the current behaviour? |
| Completeness | Is every promised item present (all parameters, all errors, all steps)? |
| Consistency | Are names, layout and wording the same everywhere? |
| Usefulness | Does it serve the reader's actual job? |
| Precision | Are limits, units, versions and conditions exact? |

These are separate: a page can be accurate and incomplete, or complete and out of date. They are the functional checks and can be tested. Whether a page reads well and fits the reader's flow (its deeper quality) depends on passing them first and is a judgement; do not claim it as a test result. Incorrect docs do more harm than missing docs, because readers trust them; delete or flag a page you cannot verify.

## Docs as code

Keep docs in plain-text markup in version control next to the code, change them through the same review process, build and test them in CI, and publish from the pipeline. Consequences:

- A change that alters behaviour updates its docs in the same PR; reviewers check both.
- Docs have owners and issues like code.
- Broken builds block publishing, so broken links and failing examples are caught before readers see them.
- Generated reference sits beside hand-written pages and is marked as generated ([reference and API](reference-and-api.md#build-from-source-of-truth)).

## Keeping docs current

Update docs in the same change for: a new or removed feature, a changed route or API, a dependency or runtime change, an architecture change, and a setup or install change. Cosmetic fixes and internal refactors do not need a docs change.

Staleness pass, on a schedule:

1. List pages not touched for a long time (for example 90 days).
2. Compare each against source changes since.
3. For each page report Updated (what changed), Flagged (why and how stale) or Skipped (why).
4. Never overwrite hand-written content; keep generated sections inside their markers.

A last-updated or last-verified line is worth including only if someone will keep it true; a wrong date is worse than none. Pages that depend on a platform limit, price or venue rule carry "as of <month year>" in the sentence and are rechecked at that cadence.

When updating an existing page: read it, compare with the current code, show what differs, apply the update, and keep the author's wording elsewhere.

## Automated checks

| Check | What it does | Notes |
|---|---|---|
| Strict docs build | Fails the build on unresolved references and bad cross-links (Sphinx with warnings as errors, MkDocs strict mode) | First line of defence; fast. |
| Link check | Crawls Markdown, HTML and other files, reports dead links and mail addresses (lychee, markdown-link-check) | Run on every PR for internal links and on a schedule for external ones. Allow-list hosts that block bots; do not let external flakiness fail PRs. Check anchors too. |
| Markdown lint | Structural rules: heading levels step by one (markdownlint MD001), consistent list and heading style, fence languages | Configure to the repo's style; a rule that fights the house style is disabled in the config, not worked around. |
| Prose lint | Style rules as code: banned words, passive voice, terminology, capitalisation (Vale with a style package) | Warnings for taste, errors for terminology and inclusive-language rules. Review the style package; defaults can be noisy. |
| Spelling | Dictionary check with a project word list | Add product and code terms to the list, not to prose. |
| Example tests | Runs the code shown in the docs | Python `doctest` or pytest doctest mode; Go `Example` functions with an `// Output:` comment; Rust doc comments compile and run as tests by default; or extract fenced blocks and run them in CI. Mark a block that cannot run (a language tag or attribute), and say in the page when a command was not run. |
| API description lint | Validates the OpenAPI document against the spec and house rules; compares examples to schemas | Keeps reference and implementation in step. |
| Snippet freshness | Compare the versions in docs with the lock files and release tags | Fails when a pinned version in docs is older than the supported range. |

Run the cheap checks (build, markdown lint, internal links, examples) on every PR; run external-link and freshness checks nightly or weekly.

## Human checks

- A second person who did not write the page follows it from a clean machine, saying where they hesitate. A tutorial is only reliable after this.
- Read the first screen alone: does it say what the page is, who it is for, what to do first?
- Check against the source, not against your own memory: every path, flag, field, status code and version.
- Review as one reader state at a time (doing, working, looking up, understanding); a page that fails two is mixed ([doc types](doc-types.md#where-mixing-happens)).
- For code comments, use the four findings groups in [docstrings](docstrings.md#reviewing-existing-comments).
- For prose, [style rules](style-rules.md) is the single list.

## Docs for coding agents

Agents read the same pages, but without scrolling or visual cues. Make them easy to parse:

- Put the summary and the first action in the opening lines; use descriptive headings; keep one fact per place with links, so a partial read does not give a wrong answer.
- Prefer Markdown text over content hidden in images, tabs or scripts. Give code blocks language tags and keep commands copyable.
- `AGENTS.md`: a README for agents. List setup, build, test and lint commands, code style, and PR conventions. Keep it short; link to the docs instead of copying them.
- `llms.txt`: a proposal (not a formal standard; the version current in November 2026 was updated in August 2026) for a Markdown file at the site root that tells a language model where the good pages are. Its only required element is an H1 with the project name; then an optional blockquote summary, optional prose, and H2 sections with link lists (one Markdown link per line, then a colon and a note); a section named "Optional" marks links that can be skipped when context is short. Publish a plain-Markdown version of a page by adding `.md` to its URL or by sending a `Link` header, if the site's stack allows. Add it only if you will keep it current.
- State versions and dates on pages that change often, so an agent can tell stale from current.
