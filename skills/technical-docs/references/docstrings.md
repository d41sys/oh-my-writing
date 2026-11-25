Load when: writing, generating or reviewing docstrings and doc comments in source code (Python, Go, Rust, TypeScript, Java, C#, C and others), API-reference comments, or deprecation markers in code.

# Docstrings and doc comments

Evidence: the language rules below come from each language's official documentation or the main community style guide. Where two guides differ, follow the one the repo already uses. The wording rules in [style rules](style-rules.md) apply inside comments too.

## Contents

- What a doc comment holds
- Comment-wording rules that hold across languages
- Per-language conventions
- Deprecation in code
- Reviewing existing comments

## What a doc comment holds

A doc comment on a public item states the contract; it does not retell the body.

| Part | When | Notes |
|---|---|---|
| Summary sentence | Always | One sentence on its own line; says what the item does or is, not how. |
| Details | When behaviour is not obvious from name and signature | Units, ranges, defaults, ordering, idempotency, side effects, who owns a returned object, thread-safety, blocking. |
| Parameters | When names and types leave something open | Meaning, allowed values, the unit; skip a parameter whose name says it all only if the rest of the file does the same. |
| Return value | When not obvious | What it is, and the empty or failure case ("`None` if the key is absent"). |
| Errors | Every error the caller can reasonably handle | The condition, not the stack. Skip errors that signal a misuse of the API. |
| Example | Public entry points | A short snippet that runs; in languages that run examples as tests, keep it passing. |
| See also | When a related item changes the choice | A link, not a paragraph. |
| Deprecation | When replaced | Replacement named, version, removal plan. |

A private helper needs a comment only for a non-obvious why. Do not add a comment that repeats the name ("Gets the name" on `get_name`).

## Comment-wording rules that hold across languages

1. The first sentence stands alone: tools show it in lists and tooltips. Put the subject in the name, not the sentence ("Returns the page count." for a method, not "This method returns...").
2. Function and method summaries use a verb in the style the language prefers: third person in Java, C# and the Google API style ("Gets", "Returns"); imperative in Python (PEP 257: "Return", not "Returns") and in rustdoc's Rust convention of a short statement. Pick one per repo.
3. Describe a boolean by its true case: "True if the cache is warm." For a boolean parameter: "Whether to follow redirects. Default: true."
4. State defaults with a fixed prefix (`Default:`) and units in the same sentence as the value.
5. Name each error with its trigger: "Raises ValueError if `n` is negative."
6. A decorated or wrapped function documents the behaviour after the decorator, not the inner function's.
7. Document types in one place only: the type system if the language has one; the comment if it does not.
8. Use the markup the doc generator reads, and only that markup (Markdown in rustdoc, Go doc syntax, reStructuredText in Sphinx). No headings or tables in a one-paragraph comment.
9. Do not leave TODO or FIXME as documentation; either fix or file an issue and link it.

## Per-language conventions

| Language | Format | Core rules | Source |
|---|---|---|---|
| Python | `"""triple double quotes"""` in the first statement | Summary on one line ending with a period; blank line; details. Imperative mood. Do not repeat the signature. A module or script docstring states its purpose, and for a script it also works as the usage message. A class docstring lists public methods and attributes. | PEP 257 |
| Python, Google style | Sections `Args:`, `Returns:`, `Yields:`, `Raises:` | Summary line within 80 characters; describe each argument as `name: text`; omit types already in annotations; document attributes in an `Attributes:` section; properties read like attributes. | Google Python style guide |
| Python, NumPy style | Underlined section headings | Order: short summary, deprecation warning, extended summary, Parameters, Returns, Yields, Receives, Other Parameters, Raises, Warns, Warnings, See Also, Notes, References, Examples. Types go in the heading line (`name : type`). | numpydoc |
| Python, Sphinx style | Field lists | `:param name: text`, `:type name:`, `:returns:`, `:rtype:`, `:raises Exc: text`. Pick this only when the project builds with Sphinx fields. | Sphinx docs |
| Go | `//` comment directly above the declaration, no blank line between | Full sentences. Start with the declared name ("Reader reads..."). The package comment starts "Package name ...". Document every exported name. A paragraph that starts "Deprecated:" marks deprecation. Code goes in an indented block, links as `[Name]`. | go.dev/doc/comment |
| Rust | `///` for items, `//!` for the enclosing crate or module | First line is a short summary; then details; then sections `# Examples`, `# Panics`, `# Errors`, `# Safety` where they apply. Code blocks run as doctests by default, so keep them compiling. Markdown. | rustdoc book |
| TypeScript | `/** ... */` with TSDoc tags | `@param name - description` (hyphen after the name), `@returns`, `@remarks`, `@example`, `@deprecated`, `@throws`. Do not put types in tags; TypeScript already has them. | tsdoc.org |
| JavaScript | JSDoc | Same tag names, but types go in braces: `@param {string} name - text`. Use only when there is no TypeScript. | JSDoc |
| Java | `/** ... */` Javadoc | First sentence is the summary. `@param`, `@return`, `@throws`, `@see`, `@since`, `@deprecated`, `{@link}`. JDK 23 added Markdown doc comments with `///` (JEP 467); use them only if the project targets JDK 23 or later and its tooling supports them. | Javadoc, JEP 467 |
| C# | `///` XML | `<summary>` is the minimum; add `<param name>`, `<returns>`, `<exception cref>`, `<remarks>`, `<example>`, `<see cref>`, `<inheritdoc/>` for overrides. Complete sentences. | Microsoft XML docs |
| C and C++ | Doxygen | `\brief` or the first sentence, `\param`, `\return`; follow the project's existing Doxygen style (`@` or `\`). | Doxygen manual |
| REST resource definitions | Comments in the API description | First sentence omits the subject; explain units, ranges, defaults, side effects and what happens on repeated calls; CommonMark only, no headings or tables; deprecated fields start "Deprecated:" and name the alternative. | Google AIP-192, OpenAPI |

As of November 2026 these were the current documented forms; check the project's tool version before using a newer feature such as Markdown doc comments.

## Deprecation in code

Mark the item in the language's own mechanism and in the comment, so both tools and readers see it.

| Language | Mechanism |
|---|---|
| Python | `warnings.warn(..., DeprecationWarning, stacklevel=2)` or the `warnings.deprecated` decorator (Python 3.13 and later); name the replacement in the message |
| Java | `@Deprecated(since=..., forRemoval=...)` plus `@deprecated` in the Javadoc |
| TypeScript | `@deprecated` tag with the replacement |
| Rust | `#[deprecated(since = "...", note = "use X")]` |
| Go | A paragraph starting "Deprecated:" |
| C# | `[Obsolete("Use X.")]` |
| HTTP API | `deprecated: true` in the API description, plus the `Deprecation` and `Sunset` headers ([reference and API](reference-and-api.md#deprecation-of-an-api)) |

Every deprecation notice answers four things: what is deprecated, what to use instead, since which version, and when it will be removed (or that no date is set). Record the same fact in the changelog under Deprecated; see [release and decisions](release-and-decisions.md).

## Reviewing existing comments

When asked to review comments or docstrings (not to write them), check each against the code and report in four groups:

- **Inaccurate**: contradicts the code, or a parameter or return description is wrong.
- **Stale**: refers to removed behaviour, renamed things or old versions.
- **Incomplete**: complex logic, side effects, edge cases or public contracts are not explained.
- **Low-value**: restates the code, will rot quickly, or is a TODO or FIXME with no owner. Suggest deleting it, not rewording it.

Quote the line for each finding and fix only what was asked. A review is an author-facing findings list, so markers and notes to the author may stay in it. A comment or docstring you write is reader-facing: no markers, no TODO.
