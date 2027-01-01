# Adding a skill or a command

How to add a new skill (for example a domain such as law or grant writing) or a new command (a guided pipeline such as `/paper`). `tests/_meta` checks every rule on this page that a script can check, and CI runs it on each pull request.

## Skill or command?

| You want | Add | Example |
|---|---|---|
| The agent to write one kind of document well whenever it is asked | A **skill**: knowledge and a workflow for one kind of writing | `report-writing`, `career-documents` |
| A user to type one word and be led from raw material to a finished document | A **command**: an interview, two stops for the author, and a table that assigns each step to a skill | `/paper`, `/report` |

A command holds no writing knowledge of its own beyond what its document needs (the paper spine in `/paper`). If the knowledge would help an ordinary request too, it belongs in a skill and the command calls that skill.

## Before you start

A new skill or command needs three things. Put them in the pull request description.

1. **An observed failure.** A real request, the material you gave, what came back, and what was wrong. "It would be nice to have" is not enough: with no failure to fix, a skill mostly repeats what the model already does and still costs context each time it loads.
2. **A gap.** Show that none of the existing skills covers it. Read their `When to use` and `Not for` lines first; an extra reference file in an existing skill is often the better change.
3. **Expertise.** The rules come from someone who does this writing, or from published guidance you name in `README.md` Acknowledgments. Do not paste text from other skill packs or guides; write the idea in your own words.

## Add a skill

1. Copy the template and rename it. The folder name is the skill name: lowercase letters, digits and hyphens.

   ```bash
   cp -r templates/skill-template skills/contract-drafting
   ```

2. Edit `SKILL.md`.
   - Set `name` to the folder name and `metadata.version` to `"0.1.0"`.
   - Write the `description`: start with "Use when", name task classes and the words a user would say, and end with what it is not for. At most 1024 characters.
   - Fill the sections the template gives: `When to use`, `Inputs`, `Workflow`, `Rules`, `Output`, `Reference files`.
   - Write only what a capable model gets wrong without being told. Give the reason for each rule.
   - Keep the language rule from the template: the pack writes English and Vietnamese only, and the output follows the language the author names, then the draft, then the request, never the language of the topic. Say which of the skill's checks are English-only. Do not add guidance for other languages or for platforms that publish in them.
   - Keep it under 500 lines and about 5,000 tokens. Between 1,500 and 3,500 tokens is typical.
3. Move detail into `references/`. Each file opens with a "Load when:" line and is linked from the workflow step that needs it. Past 100 lines it needs a `## Contents` list that matches its `##` headings.
4. Add `scripts/` only for mechanical work (counting, diffing, extracting). Python standard library only, with tests in `tests/<skill-name>/`.
5. Write `eval.md`: numbered pass or fail checks the agent runs on its own output before returning.
6. Fill `agents/openai.yaml` (the name and one-line description Codex shows).
7. Add benchmark cases in `evals/cases/<skill-name>/`: at least three tuned cases and three `heldout-*` cases you never tune against. See "Add a benchmark case" in `CONTRIBUTING.md`.
8. Add the skill to the table in `README.md` and the section list in `docs/USAGE.md`.

### Domain skills (law, medicine, finance)

- State the limit in `Rules`: the skill supports drafting; it does not give a legal, medical or financial conclusion, and it does not confirm that a document meets a regulation.
- Jurisdiction, date and version matter. A rule that depends on them says which one it assumes and tells the agent to ask.
- Citations to statutes, cases, guidelines or standards follow the pack's rule: only sources the author supplied, otherwise `[VERIFY: ...]`.

## Add a command

1. Copy the template and rename it to the word the user will type.

   ```bash
   cp -r templates/command-template skills/grant
   ```

2. Edit `SKILL.md`.
   - Keep `metadata.kind: command`.
   - Write the `description` so it triggers only when the command is named: "Use when the user's message contains /grant or $grant, or asks by name for the guided grant command, and at no other time." End it with "Not for a request made without the command, even for a whole …" and name the skill that handles the plain request. A description that leads with what the command builds gets loaded on ordinary requests.
   - Fill the `Pipeline` table: one row per step, the skill that does the work in backticks, and the two stops (`wait for answers`, `wait for approval`).
   - Write one `Workflow` item per row: what to hand the skill and what to take back.
   - Keep the paragraph under the table that tells the agent to write one line per step to `steps.md`. A test requires it, because without the log a skipped check or review leaves no trace.
   - Leave the `Interview` section exactly as it is. Every command shares it, and a test compares it with the template.
3. Write `references/interview.md`: eight to twelve questions. For each one give where a proposal comes from and which step uses the answer. One question fixes the language (English or Vietnamese). The command settles most of them from the material and sends the author at most five, so rank the ones only the author can answer under "Ask first". List what is never proposed because only the author can know it.
4. Write `eval.md` and fill `agents/openai.yaml`, keeping `allow_implicit_invocation: false`.
5. Run the command once on real material and attach the transcript to the pull request: the questions it asked, the storyline, and the draft.
6. Add the command to the tables in `README.md` and `docs/USAGE.md`.

To change the shared interview protocol, edit it in `templates/command-template/SKILL.md` and copy the section into every command in the same pull request.

## Check before you open a pull request

```bash
for d in skills/*/; do uvx --from 'git+https://github.com/agentskills/agentskills.git#subdirectory=skills-ref' skills-ref validate "$d"; done
for t in tests/*/; do uv run --with pytest --with pyyaml --with numpy --with matplotlib python -m pytest "$t" -q -p no:cacheprovider; done
python3 evals/grade.py --validate
```

| Check | Enforced by |
|---|---|
| Frontmatter keys, name equals folder, description has "Use when" and fits 1024 characters | `skills-ref`, `tests/_meta` |
| `metadata.version` is `"x.y.z"` and was bumped when the skill changed | `tests/_meta` (CI sets the base commit) |
| `SKILL.md` under 500 lines with `When to use` and `Workflow` | `tests/_meta` |
| Every reference file is linked from `SKILL.md`; long ones have a matching `Contents` list | `tests/_meta` |
| No text from the benchmark cases, no names of source projects | `tests/_meta` |
| A command names only skills that exist, has both stops, and carries the shared interview | `tests/_meta` |
| Scripts have tests | `tests/_meta` |
| Benchmark cases are well formed | `evals/grade.py --validate` |

What reviewers look at and no script checks: the observed failure, whether a rule is general or a fix for one case, and whether the skill beats no skill on its held-out cases.
