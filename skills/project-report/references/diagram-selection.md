Load when: deciding whether a report needs diagrams, which type answers which question, how to brief the drawing skill, how to check a drawn figure, or what to do when it is not installed.

# Diagram selection and hand-off to diagram-design

Diagrams in a report exist to answer a reader's question faster than prose. The drawing itself is done by the separate `diagram-design` skill (MIT, by its own author). This file covers what this skill owns: whether to draw, which type to ask for, the quality rules a figure must meet, what to hand over, and what to do when it is not installed.

## Contents

- Should this be a diagram?
- Which diagram answers which question
- Tables, charts and diagrams
- Risk matrices and heatmaps
- Schedules and timelines
- Diagram quality rules
- The brief you hand over
- Style gate and non-interactive runs
- After drawing
- Fallback when diagram-design is not installed

## Should this be a diagram?

Ask in order. Stop at the first "no".

1. Which reader question does it answer? Write it as a question ("Which milestones are late, and what do they block?"). The message must fit in a few sentences; if it does not, the diagram tries to say too much. No question, no diagram.
2. Would one sentence or a table answer it as well? Four budget lines, a list of owners, a before/after of attributes: table. A schedule with dependencies, a flow with handoffs, a spread of values over time: diagram.
3. Are the facts in the ledger, with sources? A diagram cannot contain anything the text could not cite.
4. Does it fit the budget of the type (about nine nodes, twelve connectors, two accent elements for most types)? If not, split into overview plus detail, or cut.

Default: two to five diagrams per report. One per major section at most. Decorative diagrams (logos, abstract flows with no data, a "methodology" picture) are out.

## Which diagram answers which question

Choose by the dominant reader question, not by decoration. Ask for the type's name as `diagram-design` calls it, and check its type guide (its SKILL.md visual-type table and the `references/type-*.md` file) before committing.

| Reader question | Type to ask for | Typical ledger facts |
|---|---|---|
| What is the schedule, what is late, what overlaps? | Gantt (tasks and phases on a timeline) | task, start, end, status, owner |
| What happened when? A handful of dated events | Timeline | dated events with status |
| How is the system built, and what connects to what? | Architecture (one snapshot) | components, connections, owners |
| What changed in the design between two states? | Architecture delta; IT current-state for the legacy landscape alone | before and after components |
| Where does the software or service run? | Deployment | zones, hosts, artefacts |
| What data moves between which parts, and who handles each step? | Data flow | steps, roles, data items |
| How does work move between teams? | Swimlane (handoffs) or Process (multi-actor with data) | steps, actors, handoffs |
| What are the decision rules? | Flowchart | conditions, outcomes |
| In what order do parties exchange messages or calls? | Sequence | actors, messages, order |
| What states can one thing be in, and what moves it? | State machine | states, transitions, guards |
| What is the data model? | ER / data model | entities, fields, relationships |
| How did a measure move or compare? | Bar chart (categories), Line chart (time, or two states as a slopegraph) | the series with units and dates |
| How do two measures relate? | Scatter plot | pairs of values |
| Where did the money or effort go? | Sankey (flow splits), Treemap (parts of a whole), Waterfall (a start total bridged to an end total, such as a budget bridge) | amounts that sum, from the ledger |
| Which items fall out at each stage? | Pyramid / funnel | counts per stage |
| Why did something go wrong? | Fishbone (causes by category, only when documents list causes) | stated causes |
| Which risks matter most? | Quadrant or Heatmap, only under [the conditions below](#risk-matrices-and-heatmaps) | each risk with the two ratings the documents give |
| What is in progress, blocked or waiting? | Kanban | items with state |
| Who owns what? | Org chart | roles and reporting lines |
| What depends on what? | Dependency graph | items and dependencies |
| What is grouped inside what? | Nested (containment) or Layer stack (levels) | layers, contents |
| What goes into which release? | Story map | items, releases |

Every row needs facts a document states. A flow, dependency, owner or sequence that you infer is not a ledger fact and is not drawn.

## Tables, charts and diagrams

| Use | When |
|---|---|
| table | the reader looks up individual values or needs exact numbers; one set of items with the same fields; up to about six budget lines; owners; before/after of attributes; risk lists without ratings; sources |
| chart | the message is in the shape of the data (trend, outlier, rank, share) or a whole set of values is compared |
| diagram | the message is structure: order, dependency, flow, ownership, hierarchy, connection |
| sentence | one fact or one comparison |

Chart by relationship (a government analysis guide): distribution, ranking, magnitude and deviation from a target are bars or dot plots; change over time is a line; correlation is a scatter; part-to-whole is a bar, a treemap or a pie of at most five parts; flow is a Sankey. A well-built table is often as strong as a chart: when in doubt, table.

## Risk matrices and heatmaps

A likelihood-by-impact grid looks precise and is not. A mathematical study of risk matrices found that typical ones rank correctly only a small fraction of random pairs of risks, give the same rating to quantitatively very different risks, can rate a smaller risk above a larger one, and depend on subjective category boundaries that different users read differently (Cox, 2008, a journal article in risk analysis). So:

- Draw a quadrant or heatmap only when the documents give both ratings for each risk on a scale they define. Use those categories and labels as written.
- Never add a rating, a product score or a colour band the documents did not give; never compute "risk score = likelihood times impact" and rank by it.
- Several risks in one cell are listed in that cell, not stacked into a count.
- A matrix does not replace the risk table (description, impact, status, owner, mitigation); it adds position.
- If one rating is missing, or the scales differ across risks, use the table alone.

## Schedules and timelines

- A Gantt needs dated tasks (start and end, or a duration with a start). Dates absent for most tasks: a milestone table.
- Show baseline and actual or forecast together only when both are documented: one bar with a marker for the planned end, or two bars. Slips are shown by both dates.
- Mark an "as of" line at the date the evidence ends. It is not the report date. Everything after it is plan, drawn as plan (outlined or dashed, labelled "planned").
- Status goes in the label and the shape, never in colour alone: done, in progress, planned, at risk, not recorded.
- Milestones are markers with their names; dependencies are arrows only where a document states them; a critical path is drawn only when a document names it (computing one is a claim the records did not make).
- Keep a Gantt to about fourteen rows; split by phase or workstream beyond that.
- For five or fewer dated events, a timeline or a sentence is enough.

## Diagram quality rules

| # | Rule | Why or source |
|---|---|---|
| 1 | One message per figure, stated in the caption's first sentence | a chart whose message does not fit a few sentences needs splitting (government chart guidance) |
| 2 | Title, scope and key: the caption says what, where and when; a legend explains any colour, line style or shape that carries meaning | a diagram review checklist for software architecture asks for title, type, scope and key |
| 3 | Every element carries a name; every connector means one thing (labelled, or defined in the key); acronyms are spelled out at first use | same checklist; a funder's guidance asks for stand-alone documents with acronyms spelled out |
| 4 | Label directly; use a legend only when direct labels do not fit, and then match its order to the chart | a legend makes the reader match colours (government guidance) |
| 5 | Colour is never the only carrier of meaning: add a label, shape or pattern; keep contrast high | accessibility criterion on use of colour (WCAG 1.4.1) |
| 6 | Bars start at zero with an unbroken axis; no 3D, shadow, texture or decorative markers; use lines rather than bars for more than one time series; a pie only for at most five parts that sum to a meaningful whole | government chart guidance |
| 7 | Every figure has a text alternative: the diagram's `<title>` names it; its `<desc>` states the answer with the dates and figures drawn. A complex figure gets a short name and a long description, and the sentence before it says what to look at | WCAG 1.1.1 and the W3C guidance on complex images; the build prints `<desc>` in `report.md` |
| 8 | Title and source sit in the report text (the caption and source line), not baked into the image; annotations may sit inside it | WCAG 1.4.5 (images of text); the build does this by construction |
| 9 | A figure is about as wide as the text column, never much wider or narrower; labels stay legible at print size | government guidance; see the size note in [the brief](#the-brief-you-hand-over) |
| 10 | The same status and the same colour mean the same thing in every figure and in the text | one reader, one vocabulary |
| 11 | Within budget: about nine nodes, twelve connectors, one or two accented elements, no motion | `diagram-design` complexity budget |
| 12 | Values and labels equal the ledger and the text; nothing inferred | this skill's ledger rule |

House rule, differing from conventional chart guidance: conventional guidance keeps light axes and a handful of gridlines. This skill asks for direct value labels and no numeric ticks, because a tick value (a rounded 50 or 200) is a number no document gave. When a chart has too many marks to label, use a table.

## The brief you hand over

One brief per diagram, from [the diagram brief template](../assets/diagram-brief-template.md). The brief is the full instruction; `diagram-design` does not see the report.

- Visual type (and the pattern, if its pattern table routes there).
- Size: draw at the width the page prints, so labels are not shrunk. The text column of a printed page is about 673 CSS px on A4 (695 on Letter), and the builder never enlarges a diagram past its drawn width. `doc-inline` (960x600) prints at about 70%, so its 12-unit node names print near 6 pt and its 8-unit arrow labels near 4 pt; `doc-wide` (1280x720) prints at about half. Prefer a canvas near 680 units wide (`fit`, content laid out to about 600 units) for flows and architectures of up to about eight nodes; keep `doc-inline` for a schedule or a chart that needs the width, with short labels and few nodes, and never `doc-wide` unless the schedule cannot be split. State the width in the brief. Do not use presentation or social presets. The build prints a note when a figure will print below 75% scale.
- Audience: `executive` for a steering report, `mixed` by default, `engineer` for an architecture appendix. It changes wording, not node count.
- Variant: minimal light (default), because the report page is light.
- Exact labels and values, copied from the ledger, with units and dates. Tell it not to add nodes, values or arrows. Also tell it to print no scale numbers: a bar or line chart carries its values as direct labels with a zero baseline and no numeric axis ticks or gridline numbers (a rounded tick such as 50 or 200 is a number no document gave), and a timeline ticks on month names or on dates from the ledger, never a regular grid of day numbers. A timeline's span begins and ends on ledger dates or whole month names; the title, caption and description name that span by its first and last dated event ("from the pilot start on 9 February to the audit on 14 May"), never by an axis bound no document states ("from 1 January"). Do not number steps unless a document does.
- Which one or two elements are the focal point (the late milestone, the over-budget line), because the type spends its accent colour on those.
- What must be drawn as plan, at risk or unconfirmed, and how (outline, dashed, label).
- A description sentence for the `<desc>`: the answer the figure gives, with the figures drawn.
- Slug and output path: `diagrams/<slug>.html`. Lower-case words and hyphens.
- No motion. Static only.

## Style gate and non-interactive runs

`diagram-design` checks, before the first diagram in a project, whether its style guide is still the shipped default and asks how to style it. Follow it:

- Interactive: let it ask, once. Reuse the answer for every diagram in the report.
- Non-interactive, or the author said "just do it": use a project `.diagram-design` marker if one resolves; otherwise keep the default style. Say in the reply which was used, and that the author can restyle by naming a brand or a profile.
- Every diagram in one report uses the same style. Do not mix variants.
- It also asks you to state the plan (type, size, cuts) before drawing. When the author is reachable, show the whole diagram plan once for all diagrams, not one by one. When not, proceed and note the assumptions.

For offline or locked-down delivery ask for its system-font option. The report build can also drop the web font link with `--fonts system`.

## After drawing

1. Run its `scripts/self_check.py <file>` on each diagram (accessible SVG contract, single-file safety, content inside the viewBox). Fix what it reports in the diagram, not in the report.
2. Open each file once if a browser is available.
3. Compare every label and number to the ledger and the report text. `build_report.py --ledger work/ledger.md` lists numbers inside diagram labels that the ledger does not contain (it also flags bare scale or grid numbers); it cannot judge dates written as words or names, so read those. Words that name a status (done, planned, at risk) must match the ledger's status for that row.
4. Keep the diagram's own `<title>` and `<desc>`: the report uses them as the accessible name, and the portable `report.md` prints the `<desc>` under the figure as its text description. Check that the `<desc>` says what the figure shows in a sentence or two, with the dates and figures drawn (the ledger's, no others), so a reader of the plain text gets the same answer the picture gives.
5. Check the quality rules above against the drawn file, not against the brief.

## Fallback when diagram-design is not installed

Check, in order: the list of available skills, `~/.agents/skills/diagram-design`, `~/.claude/skills/diagram-design`. If none:

1. Put one Mermaid block per planned diagram in the report source, at the place the figure belongs, with caption, source and slug in the fence line. See [assembly](assembly.md#mermaid-fallback). The portable `report.md` keeps the block fenced, so Markdown viewers that render Mermaid draw it and everyone else reads it as text.
2. Choose the Mermaid type that matches the plan: `gantt`, `flowchart`, `sequenceDiagram`, `stateDiagram-v2`, `pie`, `quadrantChart`, `timeline`, `xychart-beta` for bars and lines, `sankey-beta`, `kanban`. Use only ledger facts and keep node text short.
3. Mermaid cautions (as of Mermaid 12, rendering notes reviewed October 2026):
   - types with a `-beta` suffix still render but can change; hosts differ in version and support, so a diagram that renders in one viewer may not in another;
   - accessible title and description metadata are emitted for flowchart, sequence, state, gantt, pie, quadrant and xy charts, but not for timeline, kanban, sankey, block or mindmap: the caption line must then carry the description;
   - a `gantt` critical-path tag is a manual label, not a computed path: use it only where a document names the critical items;
   - the older `%%{init: ...}%%` directive is deprecated; leave styling to the host.
4. Tell the author in one line: "Diagrams are Mermaid source; install the `diagram-design` skill and re-run for designed diagrams."
5. `build_report.py` shows each Mermaid block as labelled source in a numbered figure. It does not render it.

Never hand-draw a replacement SVG in this skill. A weak ad-hoc diagram is worse than a clear table.
