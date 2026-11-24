Load when: the workflow step that needs this detail.

# Reference title

A reference file holds detail the agent needs for one step: a catalog, the rules of one document type, a format. It is loaded only when `SKILL.md` links to it, so it can be long without costing every request.

- Start with a "Load when:" line.
- Past 100 lines, add a `## Contents` list that matches the `##` headings exactly.
- Link to it from `SKILL.md`; a file nothing links to is never read.
