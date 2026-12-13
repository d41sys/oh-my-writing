Load when: writing API, CLI, configuration, script or library reference; documenting errors or deprecating an API; generating or updating docs from source files; applying markdown, table, code-fence, callout or diagram conventions.

# Reference, API and markdown conventions

Docstring and comment wording: [docstrings](docstrings.md). Prose rules: [style rules](style-rules.md). Evidence: OpenAPI, the RFCs, POSIX and the man-pages manual are specifications or official documents; the CLI help guidance and the pagination and versioning advice are practitioner conventions and are marked as such.

## Contents

- Principles for reference pages
- Build from source of truth
- HTTP API entry
- Errors
- Deprecation of an API
- CLI, script and man pages
- Configuration reference
- Library reference
- Markdown conventions
- Diagrams
- Pre-delivery checks for reference work

## Principles for reference pages

- The reader scans mid-task. Put the fact first, in the same place in every entry.
- Short sentences, active voice, no ambiguity. When clarity, completeness and elegance conflict, choose in that order.
- Describe; do not teach, sell or defend. Link to a how-to or explanation instead.
- State constraints as rules: "Required. Cannot be combined with `--stdin`."
- Lists for enumerations ("Sub-commands: `init`, `build`, `serve`"); tables for fields.
- One default, plus a narrow escape hatch, instead of a menu of equal options.
- Give every numeric value a reason or a source (a default of 30 seconds says why, or links to where).
- Avoid wording tied to a date ("before March 2025 ..."). Describe the current method; put legacy behaviour in a collapsed "Older versions" block.
- Specific beats hedged. "Often" and "sometimes" belong in reference only when the real behaviour is conditional; then state the condition.
- Mirror the structure of the thing described (route tree, command tree, module tree, schema) so gaps are visible and lookup is predictable.
- Accuracy, completeness and consistency are separate checks ([docs quality](docs-quality.md#what-quality-means)).

## Build from source of truth

1. Extract facts from code, not recall: package scripts for the command list, example env files for environment variables, route definitions or an OpenAPI file for endpoints, exports for the public API, container files for infrastructure.
2. Take versions from package or lock files.
3. Copy response shapes from types or schemas, or from a real response.
4. Generate what can be generated. Wrap generated sections in markers (for example `<!-- AUTO-GENERATED -->` and `<!-- /AUTO-GENERATED -->`), update only inside them, and preserve hand-written prose around them. Generated reference keeps facts accurate but is not a whole docs set; tutorials, how-tos and explanation are still needed.
5. When updating an existing page: read it, compare it with the current code, show the user what differs, apply updates while keeping hand-written notes. Never silently overwrite custom content.
6. Validate: files and paths exist, links resolve, examples run, snippets compile. Add or change an example only when it can be validated; otherwise leave it out of the page and list it as `[UNTESTED]` in the reply.
7. Document what exists. Do not list planned endpoints or undocumented tables as if finished. A doubtful entry is left out of the page, or the page says what the source does not show; the `[VERIFY: ...]` line goes in the reply.
8. After a pass, report per page in the reply (an author-facing report, so markers may appear there): Updated (what changed), Flagged (why, how stale), or Skipped (why).

## HTTP API entry

If the project has an OpenAPI description, it is the source of truth for the page (as of November 2026 the latest release is 3.2.1, published 10 September 2026; use the version the file declares in its `openapi` field). Its fields map onto the entry: `summary` is the short operation title and `description` the longer text (CommonMark allowed); `operationId` is unique across the API and case-sensitive; a parameter is identified by its name and location (`path`, `query`, `header`, `cookie`), path parameters are always required; `deprecated` marks an operation, parameter or schema; `example` and `examples` cannot both be set on one object; tags group operations; `externalDocs` links to prose.

Order the page: Base URLs, Authentication (method, where the credential goes, scopes), conventions that apply to every endpoint (pagination, rate limits, versioning, error format, idempotency), then endpoints grouped by resource. For each endpoint use the same layout:

1. **Heading**: method and path, for example `POST /v1/documents/convert`.
2. **Summary**: one neutral sentence stating the operation.
3. **Auth**: required scope or "none".
4. **Request**: table of fields.

   | Field | Type | Required | Description |
   |---|---|---|---|
   | `format` | string | yes | Target format. One of `pdf`, `html`. |
   | `timeout` | integer | no | Seconds. Default 30. Range 1 to 120. |

5. **Example request**: a complete, runnable call with realistic values and the headers it needs. No real secrets.
6. **Response**: success status and an exact payload, plus a field table when fields are non-obvious.
7. **Errors**: each status the endpoint can return and its trigger (see Errors below).
8. **Behaviour notes**, only where they apply: whether repeating the call is safe (idempotency), whether the operation is asynchronous and how to poll, side effects.

Shared conventions to document once, at the top:

| Topic | State |
|---|---|
| Pagination | The parameters (`limit`, `cursor` or `page`), the maximum page size, the default, and how the client knows it reached the end. Cursor-based paging stays stable while data changes; offset paging is simpler but can skip or repeat rows (practitioner guidance). |
| Rate limits | The limit and window, the headers the API returns, the status when exceeded (429) and the retry hint (`Retry-After`). |
| Versioning | Where the version appears (path, header or date), what counts as a breaking change, how changes are announced. Additive changes (new optional field, new endpoint) are non-breaking only if clients are told to ignore unknown fields; removing or renaming a field, changing a type, or making an optional input required is breaking. |
| Request IDs and idempotency keys | Header names and retention. |
| Timestamps and encodings | Format (ISO 8601 UTC), numeric precision, character set. |
| Webhooks | Event names, payload shape, delivery and retry behaviour, how to verify the signature. |

Request and response schemas must agree exactly with the implementation, and every listed error code needs a meaning. Never print examples that cannot run or that leave out required authentication. If a task needs several endpoints in sequence, write a how-to and link to each entry.

## Errors

Document errors in one place and link from each endpoint.

- **Status table**: each status code the API returns, its meaning, the usual cause, and whether the client should retry (5xx and 429 often yes; 4xx other than 429 usually no).
- **Error body**: show one example. Where the API follows RFC 9457 (problem details, media type `application/problem+json`), describe the members `type` (a URI identifying the problem kind), `title`, `status`, `detail` and `instance`, plus any extension members; give each `type` its own entry with cause and fix.
- **Machine-readable code**: list each stable code (a `code` or `type` value); say that clients must match the code, not the message text, which can change.
- **Link**: when the error body carries a documentation URL, say which page it points to.

## Deprecation of an API

A deprecation entry states what is deprecated (endpoint, field, parameter or version), what replaces it, since when, when it stops working, and what the API does after removal. Mark it in three places:

1. The API description (`deprecated: true`) and the reference page, with a banner that links the replacement.
2. HTTP response headers, so clients can detect it: `Deprecation` (RFC 9745, a date written as `@` and Unix seconds, for example `@1688169599`) and `Sunset` (RFC 8594, an HTTP date). The sunset date must not precede the deprecation date. Link headers with relations `deprecation` and `sunset` can point at the documentation.
3. The changelog, under Deprecated now and Removed later ([release and decisions](release-and-decisions.md#deprecation-notices)).

The notice period is the project's policy; do not invent one. Some API design guides recommend several months for public APIs and a small number of simultaneously supported versions; treat that as opinion.

## CLI, script and man pages

CLI or script entry:

1. Name and one-line description.
2. **Usage**: syntax line(s) in a `text` fence.
3. **Arguments and options**: table with name, type, default, description. Put options shared by every command in one table at the top instead of repeating them. List only what the parser defines: read the argument-parser code or run `--help`, and never add a flag that sounds natural. Mark which options are required, and give the short form beside the long form.
4. **Examples**: basic, with options, verbose; each with a short comment and a sample output block. Run them; an example that was not run is left out of the page and listed as `[UNTESTED]` in the reply.
5. **Streams, side effects and caveats**: what is read from files or standard input, what goes to standard output and what to standard error, which files are created, appended to or overwritten silently by default, and what happens when an output option is omitted. Inspect the implementation for real destructive or silent edge cases — opening an output path in write/truncate mode before reading the input (making identical input and output paths erase the file), encoding/BOM or line-ending assumptions (for example UTF-8 without BOM stripping or CRLF-only replacement), and unguarded I/O failures — and document every behaviour actually present in the code under Caveats or Behaviour without inventing any behaviour absent from the source.
6. **Exit codes**: state each code the code returns together with what causes it ("exit code 0 on success; exit code 1 if the input file cannot be opened"), and say which failures are not turned into a code (an unguarded write or decode error raising a traceback instead). A reader scripting the tool needs the cause beside the number.
7. **Errors**: the message format, with an example, if it is machine-readable.
8. **Environment and files**: environment variables the tool reads and config files it loads, with the precedence the code implements (commonly flags, then environment, then files, then defaults; state it only if the code does that).

Syntax notation: `[ ]` marks optional, `|` separates mutually exclusive choices, `...` marks a repeatable item, a placeholder word stands for a value you supply. That is the POSIX utility convention. Explain the notation once per page, and give a concrete example next to any line that uses it, because a copied syntax line does not run.

Help text and docs must agree. Practitioner guidance for the `--help` output of a tool: show concise help when run with no arguments if the command needs some; support `-h` and `--help`; lead with examples; group options; link to the web docs; when a user mistypes a command, suggest the correction rather than running it. Write the reference page from the real `--help` output, or generate one from the other.

Man pages (man-pages(7) section order): NAME, SYNOPSIS, DESCRIPTION, OPTIONS, EXIT STATUS, RETURN VALUE (library functions), ERRORS, ENVIRONMENT, FILES, STANDARDS, HISTORY, NOTES, CAVEATS, BUGS, EXAMPLES, SEE ALSO. Keep NAME to one line of the form `name - description`; omit sections that do not apply.

In running prose, show a command with no prompt so readers can copy it. When input and output share one block, prefix the input lines with `$` so they can be told apart; better, put output in its own `text` block.

## Configuration reference

Group keys as the config file groups them; for each key give type, default, allowed values or range, effect, and the version it appeared in if relevant. Mark deprecated keys and which keys are required. For tuning parameters and heuristics, say what the value controls, the bounds in which it is safe, and where the number came from when the source shows it. When the reason for a default is not in the source, leave the reason out of the page rather than inventing one, and ask `[ASK AUTHOR: why this default?]` in the reply.

For environment variables, an example env file is the source: one table row per variable with required or optional, default, purpose and where it is read. Show placeholder values, never real secrets.

## Library reference

Mirror the public module layout. For each public symbol give: signature, one-sentence purpose, parameters (name, type, meaning, default), return value, errors raised, remarks on side effects or thread-safety when they apply, one short example, and a see-also link. Take the first draft from the docstrings and types, then add what they leave out ([docstrings](docstrings.md)).

## Markdown conventions

This section is the single owner of Markdown conventions for the writing skills; other skills point here and add only their own genre rules.

- **Headings**: exactly one H1; no skipped levels; sentence case unless a proper noun; descriptive ("Authentication flow", not "Details"). One idea per heading. A task heading starts with a bare verb; a concept heading is a noun phrase; do not start a heading with an -ing word. No links in headings; avoid code font and numbering unless the heading is a literal name. Do not stack a heading directly under another; put an intro sentence between. Avoid H5 and deeper; restructure. A renamed heading breaks inbound anchors, so search for links before renaming.
- **Emphasis**: bold for key terms and real emphasis, sparingly (about two or three terms per paragraph at most); never whole sentences; do not stack bold and italic on one span. In procedures, bold is reserved for UI labels ([style rules](style-rules.md#ui-text)). Inline code for commands, file names, config values, environment variables. Strikethrough only marks deprecated content.
- **Lists**: numbered only for ordered steps; checkboxes only when tracking completion; parallel grammar within a list; at most two levels of nesting; items short (promote paragraph-length items to subsections). End items with a period only if they are full sentences. Lead into a list with a short sentence.
- **Code fences**: always a language tag (`bash`, `json`, `python`, `text` for plain output). Keep each snippet focused on one point and about 80 columns wide. Mark omitted code with a comment in that language, not a bare `...`. Show the expected output in a separate `text` fence.
- **Tables**: a header row; about five columns at most; short cells; left-align text, right-align numbers; no merged cells. Introduce each table with a sentence. Use tables for reference data and comparisons (items with attributes), not narrative; use a list when items have only a name and a sentence.
- **Links and citations**: link text names the destination, never "click here", "here" or a bare URL. Relative paths inside the repo, full `https://` URLs outside. "For more information, see [title]" is the plain pointer form. Link the first relevant mention, not every mention. When a URL repeats, use reference-style links. Test every link before delivery. For an outside claim (a benchmark, a limit, a version's behaviour), link or footnote the source with its full URL; an absolute such as "supports every diagram type" needs a source that names the renderer and version, otherwise soften it or mark `[VERIFY: ...]`. Never invent a reference.
- **Callouts**: one to three lines in a blockquote with a bold label (`> **Warning:** ...`). Do not nest them. On GitHub (as of November 2026) the alert syntax `> [!NOTE]`, `> [!TIP]`, `> [!IMPORTANT]`, `> [!WARNING]` and `> [!CAUTION]` renders as a styled callout; use it only when the page is read on GitHub, because other renderers show a plain blockquote with the marker text. Use one or two alerts per page. Note is context a skimmer should still see; Tip is optional advice; Important is a requirement for success; Warning is a risk of trouble; Caution is a risk of harm or data loss.
- **Images**: next to the text they illustrate, with descriptive alt text and an italic caption (*Figure N: ...*); relative paths. Take screenshots from the running product, not mock-ups. GitHub supports a `<picture>` element for light and dark variants.
- **Collapsible detail**: `<details>` with a descriptive `<summary>` and a blank line after it so markdown inside renders. Use it for verbose logs, alternatives and optional deep dives, not to hide required steps.
- **Whitespace**: blank lines around headings, code fences, tables and blockquotes; tight list items; no trailing spaces; horizontal rules only after title metadata or before a references block.
- **Footnotes and diagrams on GitHub**: footnotes use `[^name]`; a fenced block tagged `mermaid` renders as a diagram. Both are host features; check the target renders them.
- **Emoji**: none in technical docs by default. Exception: a changelog may use them as category markers if the project already does. Never in the H1, code, link text or table cells.
- **Accessibility and language**: see [style rules](style-rules.md#accessibility).
- **Freshness**: add a last-updated line only if someone will maintain it.
- **Polish pass**: spelling, parallel list grammar, no trailing spaces, no double blank runs; spot-check rendering in a light and a dark theme.

## Diagrams

Use a diagram when structure beats prose: flows, sequences, lifecycles, data models, architectures. Use a screenshot or photo for a real interface.

| Content | Diagram type |
|---|---|
| Process with decisions | flowchart |
| Who calls whom, in time order | sequence diagram |
| Lifecycle of one object | state diagram |
| Data model | entity-relationship |
| Schedule or roadmap | timeline or Gantt |
| Classes or modules | class diagram |
| System context and containers | architecture or C4 style |

Guidelines:

- Choose the most specific type; do not default to a flowchart.
- Keep it small: about ten nodes flat; group by subgraph up to about twenty; beyond about thirty, split into an overview plus detail diagrams.
- One main flow direction. Short active labels (three to six words). Semantic identifiers (`run_lint`, not `A`).
- Meaning must survive without colour: shape and label first.
- Add an accessible title and a one- or two-sentence description where the renderer supports it; otherwise add a visible text description under the figure.
- For a before/after pair, draw both with the same layout and direction.
- Check the renderer on the real destination (probe its version if the host allows). Some hosts and terminals show raw source; if so, keep a rendered image with a text description alongside the source, and keep both together.
- Use host theme defaults and reusable classes, not inline init directives; never loosen a renderer's security setting just to make a diagram draw.
- Name the same entity the same way in every diagram of a set, keep related diagrams in neighbouring sections, and write one bridging sentence that names nodes shared between them. Place each diagram next to the prose it illustrates.
- Sequence diagrams: about four or five participants; solid arrows for requests, dashed for responses; use the alternative, parallel and loop blocks for branches. Plain `sequenceDiagram` beats plugin-only syntax.
- Label example or protocol sketches as illustrative, not complete implementations.

## Pre-delivery checks for reference work

1. Every path, flag, field and status code appears in the source.
2. Every example was run, or is left out of the page and listed as `[UNTESTED]` in the reply. The page body holds no markers.
3. Versions are stated and come from files.
4. Layout is identical across entries of the same kind.
5. No instruction, selling or design argument inside a reference entry; links instead.
6. Generated sections are marked; hand-written text is intact.
7. Every error and every deprecated item has its entry; no entry names something that no longer exists.
