# docs eval

Answer each check pass or fail. Fix every failure before returning.

## Interview and plan

1. Was every question either proposed with its source or marked open, and was nothing guessed for an open one?
2. Was permission to run commands asked for, and was nothing run outside it?
3. Does `brief.md` mark each answer confirmed, corrected, assumed or open?
4. Was the doc plan shown and approved before any page was written (or, with nobody to ask, are the assumptions listed first in the reply)?

## Pages

5. Is every flag, default, path, endpoint and version on the pages found in the repository?
6. For every command, sample or output not run in this session, is unverified output omitted or described plainly in reader language as not run, with its `[UNTESTED]` line recorded in `docs/open-questions.md` and the reply rather than inside the page?
7. Are reader-facing pages free of `[UNTESTED]`, `[ASK AUTHOR]` and `[VERIFY]` markers and notes to the author (unless the author asked for a draft to edit)?
8. Does each page keep to one type?
9. Are code blocks, commands and output unchanged by the wording pass?
10. Are the pages free of secrets, internal hosts and home-directory paths?
11. Were pages the author did not name left as they were?

## Reply

12. Does the reply list the commands run, `[UNTESTED]` entries for commands not run, the assumed answers and what was left undocumented, matching `docs/open-questions.md`?
