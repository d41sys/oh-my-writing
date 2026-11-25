Load when: the document is under a named venue, journal or platform and the review or reply must use its form, scale, criteria or limits; or you must quote a response length, new-results or model-use rule.

# Venue and platform rules

Checked against the venues' own pages in November 2026. Review cycles change every year: a row is true of the cycle named, not of the venue in general. Before quoting a limit or a scale to the user, confirm the venue's current call or reviewer page. If you cannot reach it, say "as of November 2026, cycle X" and mark it unconfirmed. Scales are labelled by year because a venue can renumber them. This file holds rules only; how to use criteria is in [calibration](calibration.md), and how to build the reply is in [responding to reviews](responding-to-reviews.md).

## Contents

- 1. Machine-learning conference forms and scales
- 2. Systems, HCI and AI-conference processes
- 3. Journals, platforms and publication ethics
- 4. Author-response limits by venue
- 5. Model-use rules for reviewers

## 1. Machine-learning conference forms and scales

| Venue (cycle) | Criteria and scales | Rules a reviewer or author must know |
|---|---|---|
| NeurIPS 2026 | Quality, Clarity, Significance, Originality, each 1 to 4 (excellent, good, fair, poor). Overall 1 to 6: Strong Accept, Accept, Borderline accept, Borderline reject, Reject, Strong Reject; the two borderline scores are for sparing use. Confidence 1 to 5. 3 to 5 questions for the authors, each with the answer that would move the score. | Contribution types (General, Theory, Use-Inspired, Concept & Feasibility, Negative Results) are chosen by the authors and read through the same four criteria differently: Theory needs correct results under sensible assumptions, no experiments; Use-Inspired needs a real use case and a design that fits it; Concept & Feasibility has a higher bar on significance and originality but claims still need support; Negative Results must rest on analysis and be surprising. No acceptance-rate quota. A "no" on the paper checklist is not grounds for rejection; honest limitations are to be rewarded; minor formatting slips are not penalised. Accepted papers' reviews are published. |
| ICML 2026 | Main track: Soundness, Presentation, Significance, Originality, each 1 to 4. Overall 1 to 6: Strong Accept, Accept, Weak accept, Weak reject, Reject, Strong Reject; the two weak ratings for sparing use. Confidence 1 to 5. Key Questions for Authors (about 3 to 5, numbered, each with how the answer would change the evaluation). Final Justification after the rebuttal: did the reply address the main concerns. | Judge soundness and impact separately. Weaknesses must be substantiated, not vague. Position-paper track has its own form with a mandatory Alternative Views section. |
| ICLR 2026 | Structured review: summary; strengths and weaknesses; recommendation with key reasons; supporting arguments; questions; extra feedback explicitly outside the decision. Numeric scale: the official 2026 labels were not recovered. The 2024 scale was 1, 3, 5, 6, 8, 10 (strong reject, reject not good enough, marginally below, marginally above, accept good paper, strong accept); a third-party note says 2026 uses 0, 2, 4, 6, 8, 10. Do not print 2026 anchor wording; label any scale with its year. | Limited extra experiments are fair game; no state-of-the-art result is not a ground for rejection; work from the previous two months is contemporaneous; work only on arXiv need not be compared. Reviewers disclose model use. The 2026 retrospective reports hallucinated references leading to desk rejection and treats a poor model-written review as a code-of-ethics breach to report to the area chair, with evidence. |
| ACL Rolling Review (October 2026 guidelines) | Paper Summary; Summary of Strengths; Summary of Weaknesses (numbered so authors can answer each); Comments, Suggestions, Typos; Confidence 1 to 5. Soundness 1 to 5 in half steps (Excellent, Strong, Acceptable, Poor, Major Issues). Excitement 1 to 5 (Highly Exciting to Not Exciting; subjective). Overall: 5 consider for award, 4 conference, 3 Findings, 2 resubmit next cycle, 1.5 resubmit after next cycle, 1 do not resubmit; Findings are judged mainly on soundness and reproducibility. Also reproducibility, datasets, software (1 to 5) and ethics flags. | See the invalid-weakness list in [triage](triage.md) section 3; ARR tells reviewers that these are not weaknesses by themselves. Skim first without the results; do not search for the preprint; ask the most important clarification first. |
| CVPR 2026 | Detailed written review required; one-phrase bullets are not enough. | Reviewers should not ask for substantial new experiments or penalise their absence; short, generic, wrong or model-written reviews are called highly irresponsible; do not reject only for a missing arXiv comparison; honest limitations count in the paper's favour; no accept or reject quota. |
| AAAI-26 (October 2025 cycle; confirm the current one) | Recommendation is not taken from averaging scores. Reviewers should mark which requested revisions are essential and which are nice to have, and word comments impersonally. | Phase 1 included a model-written review with no ratings, and authors could answer it. Complaints about an unprofessional or model-written review go in the rebuttal as factual errors, not as complaints about tone. |

Findings from the venues' own experiments, as context for how much weight a score deserves: [calibration](calibration.md) section 6.

## 2. Systems, HCI and AI-conference processes

| Venue (cycle) | Criteria and process |
|---|---|
| OSDI '26 | Novelty, significance, interest, clarity, relevance, correctness. Research track and a new Operational Systems track. No author-response period; a conditional-accept outcome replaces revise-and-resubmit. Aims for at least 20% acceptance. Reviewers are told to mark down padded papers. 12-page limit; a submission of about six pages or fewer is unlikely to be fully considered. |
| NSDI '27 | Prescreen on the introduction (at most 3 pages) for scope, accessibility and track fit. Tracks: Research, Frontiers (bold ideas; an incomplete evaluation can be accepted) and Operational. One-shot revision: a list of the issues, a highlighted diff and the same reviewers. |
| SOSP 2026 | Same six criteria as OSDI. The author response is for correcting factual errors or answering reviewers' questions only. |
| CHI 2026 | Revise-and-resubmit. Each paper has a first and a second area chair plus two external reviewers. Recommendations: A, ARR, RR, RRX, X. Any RR or better gets about five weeks to resubmit with changes highlighted and a response letter; the same reviewers then re-review and the outcome is accept with minor revisions or reject. |

## 3. Journals, platforms and publication ethics

| Source (as of November 2026) | What it fixes |
|---|---|
| TMLR | Two questions: are the claims supported by accurate, convincing evidence, and would some of the audience find it interesting and is it clearly communicated. Novelty and state-of-the-art are not required. A claim-evidence gap may be fixed by shrinking the claim. Each criterion gets a yes or no, and requested changes are marked critical or strengthening. Reviews are due in two weeks (four for papers over 12 pages). |
| eLife assessment | Significance terms: Landmark, Fundamental, Important, Valuable, Useful. Strength-of-evidence terms: Exceptional, Compelling, Convincing, Solid, Incomplete, Inadequate. |
| Nature | A report exists mainly to give the editor what is needed to decide. Put all scientific feedback in the comments to authors; confidential comments to the editor must not contradict them. Suggested headings: key results; validity; originality and significance; data and methods; statistics and uncertainty (error bars defined); conclusions; suggested improvements; references; clarity; limits of the reviewer's expertise. Reviewers must not upload manuscripts to generative AI tools and must declare any AI support. |
| PLOS ONE | Original research (negative results accepted) not published elsewhere; technical standard and enough detail; conclusions supported by the data without overstatement; intelligible standard English. Novelty and impact are not judged. |
| COPE reviewer guidelines (version 2, 2017; page last reviewed September 2017) | Give an unbiased, constructive critique; keep the manuscript confidential and do not use it for advantage; declare conflicts (do not review work from your own institution or a recent mentor, mentee, close collaborator or joint grant holder, within about three years); answer an invitation promptly and accept only if you can meet the date. |
| Reviewer conduct drawn from journal ethics guidance | Anchor each comment to a location, give the reason and the least costly remedy, and mark optional items. Do not request citations that mainly benefit the reviewer. Keep ordinary criticism out of the confidential channel. Do not score or rank the people behind the work. |

## 4. Author-response limits by venue

As of November 2026. Always confirm against the current author instructions; limits shift between years.

| Venue (cycle) | Format and limits | New material |
|---|---|---|
| NeurIPS 2026 | Rebuttal per review in the submission system, 10,000 characters each; no links; no file uploads; no paper revision. A three-phase discussion follows. | New results may be given, but decisions rest on the original submission. |
| ICML 2026 | Rebuttal, then reviewer follow-up, then author follow-up; each round 5,000 characters. Reviewers must record a final justification. | Authors must not inject prompts for model reviewers. |
| ICLR 2026 | Replies are public comments, each with a word limit, and there is no cap on how many. Authors may revise the paper during the discussion (about 11 November to 3 December 2025); the main text limit rises from 9 to 10 pages; a PDF diff is available. | Revisions and limited extra experiments allowed. |
| ACL Rolling Review | A single general reply covering every review, plus one reply per review; 5,000 characters each; text only, no external links (a violation can mean desk rejection). Area chairs are not obliged to read past about two author replies per reviewer thread. | Minor add-ons that answer a reviewer's question (a new ablation, setting or baseline) are fine; unsolicited new results or evidence of large new work are not. Asking politely for a score change is acceptable; pressing is not. |
| CVPR 2026 | One-page anonymous PDF; longer responses are not reviewed; no external links. | Authors should not add new contributions or unrequested results; reviewers disregard them. |
| AAAI-26 (October 2025 cycle) | One rebuttal of at most 2,500 characters for all reviews together; URLs are not allowed and a response containing them may be withheld. | No new results even when requested; explaining why an experiment is unnecessary is allowed. |
| SOSP 2026 | Factual corrections and answers to reviewer questions; under 500 words strongly encouraged, no hard limit. | No new experiments, data or additional work, and no promises. |
| OSDI '26 | No response period. | |
| NSDI '27 | A one-shot revision with a list of the issues addressed, a highlighted diff and the same reviewers. | Revised paper. |
| CHI 2026 | Response letter plus highlighted revision, for papers rated RR or better; round two is accept with minor revisions or reject. | Revised paper. |
| Journals (typical) | Point-by-point letter with the full review text, a short summary of changes first, location of every change; a confidential cover letter to the editor when needed. See [responding to reviews](responding-to-reviews.md). | Revised manuscript. |

## 5. Model-use rules for reviewers

As of November 2026. The reviewer remains responsible for the whole review under every policy below.

| Venue | Rule |
|---|---|
| ICML 2026 | Two policies. Policy A: no model use for reviewing. Policy B: a model may help understand the paper and related work and polish the text of the review, and submissions may go to privacy-compliant tools (no training on logged data, limited retention); a model must not be asked for strengths and weaknesses, key points, an outline, or the review itself. Reviewers and authors declare their policy, and papers are matched to compatible reviewers. |
| NeurIPS 2026 | Submission content must not go to any unsanctioned model. Each reviewer may use only the sanctioned model supplied through the submission system, and only on papers where that is allowed (part of a 2026 experiment). Authors may not use prompt injection; text tuned to please a model reviewer is a known grey area that reviewers using a sanctioned tool should keep in mind. |
| ICLR 2026 | Reviewers must disclose model use; authors disclose significant model use. |
| CVPR 2026 | Model-written reviews are treated as highly irresponsible. |
| Nature | Do not upload manuscripts to generative AI tools; declare any AI support. |

An agent asked to draft a referee report on someone else's unpublished work first checks the venue's policy; the accountable human reads, verifies and signs the report.
