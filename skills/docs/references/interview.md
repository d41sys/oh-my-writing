Load when: running step 2 of `/docs`, or filling `brief.md`.

# /docs interview

Ten questions. Each row gives the question, where a proposal usually comes from, and the step that uses the answer.

## The reader

| # | Question | Propose from | Used by |
|---|---|---|---|
| 1 | Who is the reader (new user, integrator, contributor, operator), and what do they already know? | Package metadata, the kind of interface, existing docs | Doc plan; review step |
| 2 | What is the first thing that reader is trying to get done? | The main entry point, the examples, the tests | Tutorial or quick start |
| 3 | Which pages do you want: README, tutorial, how-to guides, reference, explanation, changelog, migration guide? | What exists and what is missing | Doc plan |

## The code

| # | Question | Propose from | Used by |
|---|---|---|---|
| 4 | Which parts are public and stable, and which are internal, experimental or about to change? | Exports, naming, deprecation notes, version number | What is documented and what is left out |
| 5 | Which commands may I run here to check the docs (install, tests, the examples)? Any that must not be run? | Build files and scripts. Never assumed to be allowed | Verify step |
| 6 | Which platforms, language versions and dependencies are supported? | Package metadata, CI configuration | Prerequisites |
| 7 | Are there known pitfalls, common errors or questions users keep asking? | Issue templates, comments, error messages in the code | How-to guides; troubleshooting |

## The frame

| # | Question | Propose from | Used by |
|---|---|---|---|
| 8 | Where do the docs live, in what format (Markdown in the repository, a docs site, generated reference), and in which language (English or Vietnamese)? | An existing `docs/` folder or site configuration; the language of the existing pages | File paths; markup; language |
| 9 | Is there a style guide, or existing pages whose terms and tone the new ones should match? | Existing docs, a contributing guide | Wording step |
| 10 | Is this for a release? Which version, and what changed since the last one? | Changelog, tags, recent commits | Changelog; migration guide |

## Ask first

When more than five are open, these come first:

1. Which commands may be run (5). Always asked, even when the answer looks obvious.
2. Which parts are public and stable, when the code does not say (4).
3. Who the reader is, when the code serves more than one (1).
4. Which pages (3), and which version when this is for a release (10).

## Asking

A question with a proposal reads like this:

> 5. Commands I may run (proposed from `pyproject.toml` and `Makefile`): `pip install -e .`, `pytest -q`, and the three scripts in `examples/`. I will not run `make publish`. Confirm, or tell me which to skip?

Keep each proposal to three lines. An assumption takes one.

## Never proposed

- Permission to run a command.
- That an interface is stable.
- Supported platforms that no file names.
