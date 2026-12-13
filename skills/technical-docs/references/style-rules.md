Load when: drafting or reviewing the wording of technical prose: voice, tense, person, procedures and steps, code in running text, placeholders, UI labels, numbers and dates, accessibility, inclusive language, or text that will be translated.

# Style rules for technical prose

Each rule lives here once. Markdown mechanics (headings, lists, tables, links, fences) are in [reference and API](reference-and-api.md#markdown-conventions); docstring wording is in [docstrings](docstrings.md). Evidence: rules from the Google developer style guide and the Microsoft writing style guide are vendor standards used by large doc teams; they are conventions, not measurements.

## Contents

- Which rule wins
- Voice, person and tense
- Sentence-level clarity
- Words to cut or replace
- Procedures
- Code in running text
- Placeholders
- UI text
- Numbers, dates and units
- Accessibility
- Inclusive language
- Writing for translation

## Which rule wins

1. The project's own style guide or the existing pages.
2. A vendor guide the project names (Google, Microsoft, Red Hat).
3. This file.
4. A dictionary for spelling and hyphenation.

When the repo contradicts a rule here, follow the repo and say so in the reply. Consistency inside one docs set beats any single rule.

## Voice, person and tense

| Rule | Detail |
|---|---|
| Register | Friendly and direct, like a knowledgeable colleague; no hype, no jokes that need cultural context. |
| Person | Address the reader as "you". Avoid "we" for the product team in reference text, and avoid "the user" when "you" works. |
| Voice | Active by default. Passive only when the actor is unknown or irrelevant ("The file is created on first run"), or when the object is the point. |
| Tense | Present tense for behaviour ("The command returns a list"). "Will" only for a real future event. |
| Mood | Imperative for instructions. Drop "you should" and "you can" when an imperative works; keep "you can" for a real option. |
| Sentence length | Aim under about 25 words; one idea per sentence. A long sentence gets split, not trimmed. |
| Lead | Put the condition or goal before the action ("To change the port, set `PORT`."). Put the main point in the first sentence of each paragraph. |
| Terms | One name per concept for the whole docs set; do not alternate "folder" and "directory". Define a term at first use or link to the glossary. |

Release notes and commit subjects have their own tense rule: see [release and decisions](release-and-decisions.md).

## Sentence-level clarity

Apply these syntax checks so readers across different first languages parse technical rules on the first pass:

- **Place limiting modifiers right beside the word they govern.** Put `only`, `not`, `at least` and similar restrictors directly before the exact phrase they limit ("accepts only UTF-8 files", not "only accepts UTF-8 files").
- **Pair sentence-initial demonstratives with a concrete noun.** Do not start a sentence with a bare `This`, `That`, `These` or `Which` pointing vaguely to an entire prior clause; name the referent ("This flag overrides...", "That truncation occurs...") or restate the subject directly.
- **Use plain plurals instead of slashes or `(s)` forms.** Write "files" or "one or more files" rather than `file(s)` or `file/files`, and pick one clear word instead of ambiguous slash pairs.
- **Put the condition before the instruction.** Lead conditional steps with the trigger or requirement ("If the target file exists, pass `--force`." rather than "Pass `--force` if the target file exists.") so readers who do not meet the condition can skip straight past it.

## Words to cut or replace

| Avoid | Why | Use |
|---|---|---|
| simple, easy, just, quick, obviously, of course, trivial | Judges the reader; false for someone stuck | Say what is needed ("Requires one command") |
| please (in steps), kindly | Adds length; instructions are not requests | The bare imperative |
| in order to, utilize, leverage, prior to | Longer than the common word | to, use, before |
| etc., and so on | Hides a list the reader may need | The full list, or "for example" plus a link |
| should (for a hard requirement) | Ambiguous | "must" for required, "can" for optional |
| and/or, e.g. / i.e. | Ambiguous or often misused | Pick one; "for example", "that is" |
| future promises ("will soon support") | Docs describe the current product (keep factual current-boundary qualifiers like "not yet supported" in release notes) | Delete invented timelines; roadmap lives elsewhere |
| "the following" with no noun | Vague | "the following values" |
| Marketing adjectives (powerful, seamless, robust) | Not checkable | A fact or a number |

Keep "properly", "correctly" and "as expected" out of steps unless the next words say what proper looks like.

## Procedures

1. Introduce the procedure with one sentence that says its goal. A section that is only steps still gets that sentence.
2. Number steps when order matters; use bullets for unordered actions.
3. One action per step. A step that needs two actions is two steps, or one step with a sub-step.
4. Start each step with the imperative verb. Put the place or condition first only when it changes meaning ("In the project root, run ...").
5. Order inside a step: action, then the command, then an explanation of any placeholders, then sample output, then what the result means.
6. Say "Optional:" at the start of a step the reader may skip, not "(Optional)" at the end.
7. Do not write "run the following command" or "enter the following"; the command is the next block. Say "Run:" or fold the verb into the sentence.
8. No directional words for location ("above", "below", "to the right"); name the element or link to it. Screen readers and reflowed pages break them.
9. Show one best way, not three. Mention an alternative only when the first path fails for a real class of reader.
10. Sub-steps: lowercase letters, then lowercase roman numerals. Keep nesting to two levels.
11. More than about 12 steps in one procedure is too long: split at a natural checkpoint, or move the repeated part to its own page.
12. Do not teach keyboard shortcuts as the only path; if you show one, name the menu route too.
13. End with how the reader knows it worked (output, a status, a visible result) when the success state is not obvious.

## Code in running text

Use code font for all of these, and for nothing else:

| Item | Example |
|---|---|
| Commands, flags, subcommands | `git rebase`, `--force` |
| File, directory and path names that are literal | `package.json`, `src/` |
| Environment variables, config keys | `DATABASE_URL`, `retries` |
| Literal values the reader types or sees | `true`, `"admin"` |
| Class, function, method, module and type names | `Client.connect()` |
| HTTP methods, status codes and headers | `POST`, `404`, `Retry-After` |
| Output the reader should match | `Listening on :8080` |

Rules:

- Do not put a link, a heading marker or bold around a span of code font unless the code itself is the link target.
- Add the parentheses to a function name only when the call form matters.
- Use a code block for any multi-line command, any value the reader copies, and any output they compare against.
- A product or feature name is not code font; an identifier inside the product is.

## Placeholders

- Write placeholders in UPPER_SNAKE_CASE with a meaningful noun (`PROJECT_ID`, not `X` or `your-project-id-here`). Angle brackets are acceptable when the project already uses them; never mix the two styles on one page.
- No possessives in a placeholder ("MY_KEY"). Use the plain noun.
- Directly after the block, list each one: "Replace the following:" then a bullet per placeholder, each with a description and the allowed values or where to find it.
- A placeholder that looks like a real value (a plausible API key) gets mistaken for one; make it obviously fake or a clear label.
- Sample output that has changeable parts gets a follow-up sentence ("The output includes the following values:") naming what each part means.
- Use the same placeholder for the same thing across the whole docs set.

## UI text

- Bold the label of a button, menu, field, tab or dialog exactly as the interface spells it, including its capitalization.
- Do not turn a label into a verb ("Click **Settings**", not "Settings the project").
- Write a menu path as bold items joined by a greater-than sign: **File** > **Export**.
- Use the verbs the platform uses: select a list item or checkbox, click a button or link, enter text in a field, open a menu.
- Name the UI element's type only when a label alone is ambiguous.
- Take a screenshot only when text cannot say it; a screenshot dates quickly and does not translate. Always add alt text.
- Quote an on-screen message exactly; put a long one in a block.

## Numbers, dates and units

| Rule | Detail |
|---|---|
| Counts | Spell out zero to nine in prose; numerals from 10. Always numerals for versions, measurements, percentages, ports, status codes and when the number is a technical value. |
| Number plus unit | Numeral, a space, the unit symbol (`30 s`, `5 MB`); keep the symbol set consistent. |
| Ranges | State inclusive or exclusive bounds ("1 to 120, inclusive"). |
| Dates | Unambiguous form: ISO `2026-11-25` in technical text, or the month spelled out. No `11/12/26`. |
| Time | State the time zone or UTC. Avoid relative terms ("yesterday", "recently", "new") in pages that outlive the week. |
| Versions | Exact, from the source files: `3.11.4`, not "recent". Ranges as `>=3.10, <4`. |
| Large numbers | Thousands separators or a defined style used consistently; do not mix `1,000` and `1000`. |
| Approximate values | Say "about" and give the source or the reason ("about 30 seconds, the default read timeout"). |

## Accessibility

| Check | Rule |
|---|---|
| Alt text | Every informative image has alt text that says what it shows and why; a decorative image gets empty alt. Do not start with "Image of". |
| Text in images | No instructions or code in an image; put them in text. |
| Headings | One H1, no skipped levels; headings reflect the real structure so screen-reader navigation works. |
| Links | Text names the destination; never "here" or a bare URL as text. |
| Tables | Header row, no merged cells, no layout tables; a table that is hard to read linearly becomes a list. |
| Colour | Never the only carrier of meaning; contrast is sufficient in light and dark themes. |
| Language | Mark the language of non-English passages; keep line spacing and font to the host's defaults. |
| Media | Captions or a transcript for video and audio. |
| Keyboard | Describe keyboard-reachable routes as well as mouse paths. |

Benchmark: WCAG 2.2 level AA (W3C Recommendation) is the common bar for published documentation sites.

## Inclusive language

- Avoid gendered wording for a generic person: use "they", "you", or rewrite in the plural.
- Avoid ableist and violent metaphors where a plain term exists: "sanity check" becomes "confidence check"; "kill" a process may stay when it is the literal command name.
- Prefer neutral technical terms: allowlist/denylist for whitelist/blacklist; primary/replica or main/follower for master/slave; leave a literal identifier as-is when the API still uses it and explain the term once.
- Do not use idioms tied to one region, sport, war or religion.
- Do not stereotype by region, age, ability or education in examples; use varied, ordinary names and avoid real people and real companies as examples.
- Describe a person's condition only when it is relevant, and describe the person first.
- Where a product constant contains a non-inclusive word you cannot change, write around it in prose and show the literal only in code.

## Writing for translation

Text that is translated, machine-translated or read by non-native speakers follows these:

1. Short, single-clause sentences; avoid more than one subordinate clause.
2. Include the optional "that" in "Make sure that ...", and repeat the article and noun so the grammar stays visible.
3. Avoid idioms, phrasal verbs with several meanings, contractions that hide a verb ("it's" can be "it is" or "it has"), and humour.
4. Keep terms consistent; do not vary the noun for style.
5. Do not build a sentence from fragments the translator receives separately; a UI string with a variable in the middle is one string.
6. Avoid a noun stack of three or more nouns ("project access policy settings page").
7. Leave room for expansion in tables and diagrams; translated text is often noticeably longer.
8. Date, number and currency formats follow the target locale unless a literal is required.
9. ASD-STE100 (Issue 9, a controlled-vocabulary standard with 53 writing rules, maintained for aerospace maintenance text) is a model for a strict controlled style; adopt it only when a contract or process requires it.
