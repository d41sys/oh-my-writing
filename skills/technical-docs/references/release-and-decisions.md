Load when: writing a changelog, release notes, a version bump rationale, a deprecation notice, a migration or upgrade guide, an ADR, a design doc, an RFC or a proposal for a technical change.

# Releases, deprecations and decision records

Evidence: Semantic Versioning 2.0.0, RFC 9745 and RFC 8594 are specifications. Keep a Changelog 1.1.0 and the ADR templates are widely adopted conventions, not standards. Release-note tense and ADR section lists are house styles of individual projects; where they conflict, follow the repo. Versions and dates below were checked in November 2026: Keep a Changelog 1.1.0, SemVer 2.0.0 and MADR 4.0.0 are current.

## Contents

- Changelog
- Versioning
- Release notes
- Deprecation notices
- Migration and upgrade guides
- Decision records (ADRs)
- Design docs and RFCs

## Changelog

A changelog is a curated, dated list for people deciding whether to upgrade. It is not a commit log. This skill owns changelogs and release notes; a launch post that argues why the release matters is `post-writing`.

Format (Keep a Changelog):

| Rule | Detail |
|---|---|
| File | `CHANGELOG.md` at the repo root, one section per release, newest first |
| Top section | `Unreleased`, collecting changes until the next release; rename it on release |
| Version heading | `## [2.1.0] - 2026-03-28`; ISO 8601 date; version as the tag spells it |
| Categories | Added, Changed, Deprecated, Removed, Fixed, Security. Use only those present in the release; pick the set once per project (New / Improved / Fixed / Breaking is an acceptable plainer set) |
| Entry | One line, one change, user-visible effect, reference in brackets (`(#238)`) |
| Pulled release | Keep the section and add `[YANKED]` after the date, with a reason |
| Links | A footer gives a compare link per version (`[2.1.0]: https://.../compare/v2.0.0...v2.1.0`) |
| Versioning note | State once at the top whether releases follow SemVer |

Method:

1. **Collect** merged PR titles, descriptions and linked issues; they explain why better than commit lines. Read changed files when a title hides the user effect. Include only what ships and works now; anything behind a flag or in internal beta waits.
2. **Filter only true internal noise**: typo fixes in private comments, internal refactors with no behaviour change, CI tweaks, and merge commits. Do **not** silently drop `chore` or `docs` entries that inform upgrading users (such as dependency updates users notice, clarified configuration or tooling notes, or a migration guide); keep those in a short Docs, Maintenance or Other bullet.
3. **Translate to user impact.** Customer-line test: can you fill "You can now ___" or "___ no longer ___" (or does it clarify support, configuration or upgrade steps)? If not, the change is internal noise and gets no entry. One active sentence per change; for a fix, name the symptom and the condition ("Fixed a crash when file paths contain non-ASCII characters").
4. **Breaking entries carry two things**: exactly what changed and what the user does about it ("Header format changes from `Bearer sk-...` to `Bearer gw-...`; regenerate tokens in Developer settings").
5. **Honest numbers.** Figures only from the PR or a benchmark; never invented adoption or customer outcomes. If the PR says "phase 1", the entry says so.
6. **Quiet releases** (internal only) get one sentence, not empty headings.
7. **Deprecations and removals** are listed in their own categories, in the release that announces them and the release that removes them.

Retention checklist (verify against the commit log and author notes before saving):

- **Issue and PR references**: keep every linked issue or PR reference (`Closes #...`, `(#...)`) on its matching entry instead of stripping it during rewriting.
- **User-relevant `chore` and `docs` items**: retain documentation additions (such as migration guides or clarified settings) and maintenance notes that affect support or tooling; cut only purely internal chatter.
- **Partial-coverage and planned-support qualifiers**: preserve qualifiers such as `"yet"`, `"currently"` and `"not yet supported"` so a present limitation is neither overstated as full support nor hardened into a permanent refusal.
- **Platform test-coverage gaps**: treat statements about which operating systems or architectures were tested and which were not tested as reader-facing compatibility facts that belong in the release notes (for example in a short Testing or Compatibility note), never as internal process notes to move out of the page.
- **Breaking and default-behaviour changes**: pair every breaking change or altered default with the exact flag, environment variable or step that restores the previous behaviour or completes migration.

Do not: paste commit subjects, hide a deprecation inside Changed, use ambiguous dates (`03/04/26`), mix formats between releases, or rewrite a released section silently (correct it with a dated note).

## Versioning

SemVer 2.0.0 numbers a release `MAJOR.MINOR.PATCH`.

| Bump | When |
|---|---|
| Major | An incompatible change to the declared public API |
| Minor | New backward-compatible functionality; also a release that marks public API deprecated |
| Patch | Backward-compatible bug fixes only |

Other rules to apply when writing about versions:

- A version, once released, never changes; a correction is a new version.
- `0.y.z` is initial development: anything may change. Do not promise stability there.
- Pre-release: `1.0.0-rc.1` ranks below `1.0.0`. Build metadata (`+build.5`) is ignored when comparing versions.
- A public API must be declared (docs, a type surface) before a version number means anything. Classify a change by what callers observe: a changed default or a tightened limit is a behaviour change even when no signature moved.
- Removing something that was deprecated is a major change; the deprecation itself needs at least a minor release first.
- If the project uses calendar versions or another scheme, say so in the README and changelog; do not apply SemVer wording to it.

Conventional Commits map onto SemVer: `fix` is a patch, `feat` a minor, and a `!` after the type or a `BREAKING CHANGE:` footer a major. Release tools read these to build the next version and its changelog sections; the output is a draft, so edit it to meet the rules above.

## Release notes

Release notes are the per-release message to users; the changelog is the permanent list. A short project may use one file for both.

Order: a one-paragraph summary when the release is large; then **Breaking changes or Action required** (first, because those readers stop here), then New, Improved, Deprecated, Fixed, Security, Known issues; then upgrade pointers and thanks.

Style choices that differ by project (choose the repo's; if none, use the default):

| Choice | Variants | Default |
|---|---|---|
| Tense | Past ("Fixed a crash...", Kubernetes style); present ("The CLI now exits with code 2...", Bazel style) | Present for what the product does now; past for the act of fixing |
| Shape of an entry | "You can now ..." addressed to the reader; or noun phrase | "You can now ..." for features; plain fact for fixes |
| Code in a note | Show only the new form, not the old | After-form only; old form belongs in the migration guide |
| Voice | No "we" | Third person or "you" |
| Why | One clause saying why when it is not obvious | Include for breaking and behaviour changes |
| Links | To the docs page and the PR | Docs link for any change that needs more than one sentence |

Rules:

- User-visible changes only; each entry stands alone.
- Do not invent future timelines or promises ("will be removed soon"); give a recorded removal version or leave the timeline out. Preserve current-limitation qualifiers from the source ("not yet supported", "currently covers X only", "does not cover Y yet") so readers know the exact boundary of the release.
- Security entries give the advisory ID, affected and fixed versions, and the severity; no exploit detail before a fix ships.
- Generated notes (GitHub `.github/release.yml` mapping PR labels to categories, or a release tool) are a first draft: filter, reword to user impact, and reorder with breaking changes first.
- Release status is evidence-based: say rc, beta or GA as recorded; do not announce availability, URLs or pricing that nobody has recorded.
- Recurring status digests lead with outcomes (what is live), group by theme, link PRs, and add Needs attention and Up next only when they exist.

## Deprecation notices

A deprecation notice answers: what is deprecated, what replaces it, since which version, when it is removed (or that no date is set), and how to migrate. Say it in every place a reader may meet the old thing:

| Place | Form |
|---|---|
| Code | Language marker plus replacement ([docstrings](docstrings.md#deprecation-in-code)) |
| API | `deprecated` flag in the API description and the HTTP headers ([reference and API](reference-and-api.md#deprecation-of-an-api)) |
| Docs page | A banner at the top of the page, linking to the replacement page |
| Changelog | An entry under Deprecated now, and under Removed when it goes |
| Migration guide | The before/after for the replacement |

How long to wait before removal is a policy choice the project owns: take it from the repo's stated policy. Opinionated guides suggest months of overlap for public APIs; do not invent a number the project has not stated.

## Migration and upgrade guides

A migration guide is a how-to for moving between versions, with a precise before/after. It is one of the few documents where narrating change is correct.

1. State scope in the first lines: from which version to which, who needs it, who does not.
2. List what breaks, ordered by how many users it hits. Each item: old behaviour, new behaviour, one clause of why, the action.
3. Show before and after code or config side by side, run against both versions.
4. Give the order of operations when it matters (back up, upgrade, migrate data, flip the flag), with a checkpoint after each risky step: what to run, what to see.
5. Give a rollback path, or say plainly that there is none.
6. Name the deprecation timeline: when the old form warns and when it is removed.
7. For a wide refactor, describe expand then contract: add the new form beside the old, migrate callers in batches, remove the old form last.
8. If a codemod or automated check exists, name its command and what it does not cover.
9. Link the changelog entry and the reference for the new interface.

## Decision records (ADRs)

An ADR is a short explanation of one decision: why this was chosen over the alternatives, written for the engineer who asks "why is it like this?" a year later.

Write one only when all three hold: the choice is hard to reverse, a later reader would be surprised without context, and it was a real trade-off among genuine alternatives. Typical cases: a database, message bus, auth or deployment choice with real lock-in; an integration pattern between parts of the system; a boundary or scope decision, including an explicit "no"; a deliberate deviation from the obvious path, with the reason so nobody "fixes" it. Skip easy-to-reverse, unsurprising or no-alternative choices.

Minimal skeleton (the original short form):

1. **Title**: `ADR-NNN: <the decision, stated as a sentence>`.
2. **Status and date**: Proposed, Accepted, Rejected, Deprecated, or Superseded by ADR-NNN, with the date. Add deciders only when the author names them.
3. **Context**: forces, constraints, and the incident, metric or request that triggered it. Facts only.
4. **Options considered**: each real alternative with a one-line trade-off.
5. **Decision**: what was chosen, in one or two sentences.
6. **Consequences**: positive and negative, honestly. Quantify only with numbers the source gives. Name what becomes harder.

Fuller template (MADR 4.0.0), use when the repo uses it: optional front matter (`status`, `date`, `decision-makers`, `consulted`, `informed`); then Context and Problem Statement, Decision Drivers, Considered Options, Decision Outcome (chosen option and justification), Consequences, Confirmation (how compliance will be checked: a test, a review, a fitness function), Pros and Cons of the Options, More Information. Sections other than the problem statement, options and outcome may be omitted.

Rules:

- The reasoning is the author's. If the thread, code or notes do not show which alternatives were weighed or why one won, the record says so ("The notes do not say which alternatives were weighed.") or omits that section, and the reply asks `[ASK AUTHOR: ...]`. Do not construct a convincing history.
- Append-only: when the decision changes, write a new ADR and mark the old one Superseded (and link both ways). Correct a factual mistake with a dated correction line.
- One decision per record. Number in the order created; name files `NNNN-short-title.md`; keep an index table (number, title, status, date) in the folder's README.
- Keep it to about one page. Procedures go to a how-to, parameters to reference, a multi-option analysis for stakeholders to a decision report (`report-writing`).
- ADRs are team records; the authors' "we" is normal. Follow the repo's person.

## Design docs and RFCs

A design doc proposes a solution before it is built and invites review; an RFC is a design doc with a project-wide review and acceptance process; an ADR records the decision afterwards. Write one when the design has real trade-offs, crosses teams, or is costly to change. Skip it when the solution is obvious or the work is routine; a one-to-three page mini design doc fits a small change.

Section sets in common use; follow the template of the repo's process, else take the Google-style set:

| Template | Sections |
|---|---|
| Design doc (general) | Context and scope; Goals and non-goals; The design; Alternatives considered; Cross-cutting concerns (security, privacy, observability, rollout) |
| Rust RFC | Summary; Motivation; Guide-level explanation; Reference-level explanation; Drawbacks; Rationale and alternatives; Prior art; Unresolved questions; Future possibilities |
| Kubernetes KEP | Summary; Motivation; Goals; Non-goals; Proposal; Risks and mitigations; Design details; Test plan; Graduation criteria; Upgrade and downgrade; Production readiness; Drawbacks; Alternatives |
| Python PEP | Abstract; Motivation; Rationale; Specification; Backwards compatibility; Security implications; How to teach this; Reference implementation; Rejected ideas; Open issues |
| Architecture description (arc42) | Twelve fixed sections from introduction and goals to glossary, including context, building blocks, runtime view, deployment, cross-cutting concepts, decisions, risks |
| Architecture diagrams (C4) | Four zoom levels: system context, containers, components, code; draw only the levels the reader needs |

Writing rules:

- **Goals and non-goals**: a non-goal is something a reader might reasonably expect that the design deliberately does not do; "the system will not crash" is not a non-goal.
- **Alternatives**: name each real option, its cost, and why it lost. A design with no alternatives says "no alternatives were considered" only if that is true, and the reply flags it.
- **Show the trade-off**, not only the choice; put numbers only where the source has them.
- **Open questions** are listed in the doc as questions with an owner, as part of a living draft; a published or accepted doc has none.
- **Status**: Draft, In review, Accepted, Implemented, Superseded or Rejected, with a date. After acceptance, mark the doc historical when the implementation diverges, or update it; a stale design doc is worse than none.
- Length: large designs run roughly ten to twenty pages; trim detail the implementation will fix anyway.
