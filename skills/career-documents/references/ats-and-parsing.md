Load when: the user asks about ATS, keywords, "will a robot reject this", file type, layout for online portals, or how long a recruiter looks at a résumé; also before making any claim about how screening software behaves.

# ATS, screening and parse-safe format

Applicant tracking systems are the portals employers use to collect and sort applications. Most circulating advice about them is folklore. Tag every claim you pass on with one of four labels and never present a lower label as a higher one.

| Tag | Meaning |
| --- | --- |
| [official] | stated by the vendor's own documentation or blog, or by a government or academic study |
| [survey] | a survey or study run by a vendor that sells résumé services, or a small sample; treat as direction, not fact |
| [advice] | career-office or practitioner guidance that no vendor confirms; plausible, low cost to follow |
| [myth] | no primary source, or contradicted by one; do not repeat |

## Contents

- 1. What is evidenced
- 2. What is advice or myth
- 3. How to talk to the user about ATS
- 4. Human reading time
- 5. Parse-safe format and file handling
- 6. Keywords without stuffing

## 1. What is evidenced

Status as of November 2026. Vendors change features, so say "as of" when you quote them.

| Claim | Tag | Use |
| --- | --- | --- |
| In Greenhouse, applications land in a recruiter queue and people review them in the order received; recruiters can filter or search it | [official] (vendor blog, Jan 2025) | Write for a human reader first |
| Auto-reject and auto-advance are rules a recruiter sets (for example a "no" to a work-authorization question). The software does not invent them | [official] (same) | Answer every yes/no question truthfully; do not guess to clear a gate |
| Greenhouse states its AI does not score or rank applicants and that no "magic keywords" are needed | [official] (same) | Do not promise a score or a pass mark |
| Greenhouse keyword search needs an exact string match with the text in the application; recruiters set terms as required (all must match) or preferred (any may match). Boolean operators depend on the subscription | [official] (vendor help center) | Use the posting's exact wording for tools, certifications and titles where it is true |
| Workday states its AI is not designed to auto-reject and gives match information to hiring teams | [official] (vendor statement, Apr 2026) | Same: no guaranteed pass |
| Lever employers can set rule-based filters on years of experience, education, certification or location | [official] (vendor documentation) | Make required years, degrees, licences and locations findable in the text |
| More than nine in ten employers in a large US/UK/German study use their recruiting system to filter or rank first; most treat a gap in full-time work as a reason to exclude; 88 to 94 percent of employers surveyed said qualified people are screened out for not matching the job description exactly | [official] (Harvard Business School and Accenture "Hidden Workers" study, Sept 2021, over 8,000 workers and 2,250 executives) | Rigid filters are real. Show required items plainly; address a gap with dates rather than hiding it |
| In a 25-recruiter survey, 23 reported no auto-reject for format or design, 2 had content-based auto-reject configured, all used knockout questions, and 44 percent of their systems offered match scores of which only 8 percent were used to reject | [survey] (vendor-run, small, Nov 2025) | Layout is probably not the main risk; knockout answers and missing required items are |
| Same survey: recruiters ranked skimmable structure (92%), relevant experience (88%), natural keyword use (76%), short bullets (72%), simple format (68%), one to two pages (64%) and measurable results (52%) as what helps | [survey] | Consistent with the advice in the other references; not a measurement of outcomes |
| Same survey: applying early helped according to 52 percent, made little difference according to 36 percent | [survey] | Mention timing only as a mild nudge |

## 2. What is advice or myth

| Claim | Tag | Treatment |
| --- | --- | --- |
| Columns, tables, text boxes, headers and footers confuse parsers; design-tool templates parse badly | [advice] (university career offices; no vendor page confirms) | Keep for portal versions because it costs nothing, and say it is precaution, not a known rule |
| A parser may skip contact details placed only in a page header or footer | [advice] | Put contact details in the body |
| Standard headings (Experience, Education, Skills) read better than creative ones | [advice] | Use them in portal versions |
| Text-based PDF or word-processor file is the safest upload; scanned images are not | [advice] | Follow the posting first; else text-based PDF or the format the portal names |
| "75 percent of résumés are rejected by an ATS" | [myth] (no primary source; repeatedly traced to an unsourced vendor claim) | Do not quote |
| "Score above 80 percent to pass" or any numeric "ATS score" | [myth] for pass thresholds; a third-party checker's number is that tool's own, not the employer's | Never invent one; if a real tool produced a number, name the tool and say it is not what the employer sees |
| Keyword stuffing, white text or hidden keywords beat the filter | [myth], and a risk if a human or tool spots it | Do not do it |
| Recruiters spend about six seconds on a résumé | [survey] (eye-tracking studies in 2012 and 2018 by a résumé-services company; 7.4 seconds in 2018) | See section 4 |

## 3. How to talk to the user about ATS

1. Say what is known: a human or a rule set reads the result, rules can be strict, and the cheap protections are accurate required items, exact wording and honest answers to yes/no questions.
2. Say what is unknown: how a particular employer's portal parses a file. Offer the plain-text test (section 5) and, when the user can, a trial upload to the real portal.
3. Do not tell the user to reduce a strong human-readable design to plain text for every send. Use a parse-safe version for portals and a designed one for direct sends when design is part of the field (creative roles).
4. Never report a "match percentage" or "ATS score" as a prediction. A count of must-haves met is a conversation aid only.
5. Do not suggest answering a screening question in whatever way clears it. The candidate answers truthfully; if the truthful answer fails the gate, the options are another role, a direct contact or an explanation in the letter.

## 4. Human reading time

- Eye-tracking work (a résumé-services company, 2018, a repeat of a 2012 study) found recruiters spent about 7 seconds on a first look and fixated mainly on name, current title and employer, current dates, previous title and employer, previous dates and education. Clear visual hierarchy was rated far better than a self-made layout. Vendor-run, small sample: a design target, not a law.
- Official guidance gives similar targets: USAJOBS advises that a reviewer should see main credentials within 10 to 15 seconds; Canada's Job Bank says a reader may decide within about 30 seconds.
- Consequence: top third of page one carries name, current role and the strongest recent proof; dates and titles line up so the eye can run down them; dense paragraphs go.
- Recruiters in the same survey were put off by heavy design because it is slow to scan, so decoration costs more than it earns.

## 5. Parse-safe format and file handling

Behavior varies by vendor. Favor clean structure over chasing quirks, and verify on the target portal when possible. Treat items 2 to 4 as precaution [advice].

1. **File:** follow the posting. Otherwise a word-processor file or a text-based PDF exported from a word processor for portals; a PDF for direct email to a person. Avoid scanned images and design-tool exports. File name: candidate name and role.
2. **Layout for portal versions:** single column; no text boxes, layout tables, icons, photos, charts or skill bars; essential contact data in the body; standard bullet characters; plain horizontal rules at most.
3. **Fonts and spacing:** common fonts at about 10 to 12 points; name largest; consistent date placement; margins roughly half an inch to an inch; fix a half-empty page with relevant true content, not wide margins.
4. **Headings:** standard names (Experience, Education, Skills, Summary, Projects, Certifications).
5. **Consistency:** one date format; past tense for ended roles and present for the current one; bold only for names, titles and headings.
6. **Plain-text test:** copy the text into a plain editor. Reading order should hold and no section should vanish. Report problems as current state plus recommended change.
7. **Letter match:** same header and font family for the cover letter.
8. **References:** on a separate page, offered when asked, not on the résumé (region rules in the conventions reference).
9. **Special portals:** USAJOBS and similar government systems have their own limits; see the conventions reference. Follow the portal's stated file size, type and length over this list.

## 6. Keywords without stuffing

1. Take terms from the posting, from people in the target role and from industry sources, then keep only those the candidate can honestly claim.
2. Match the posting's spelling for exact-match tools: use the posting's form of a tool name, a certification title or a job title when it describes the same thing ("MS Project" if the posting says that). Add the long and short forms of an acronym once.
3. Put each central term in its natural home: summary, skills list, and inside a bullet that shows use. Repeating across these places is normal; piling terms into a block is stuffing.
4. A term the candidate cannot discuss is fabrication, however useful for search.
5. Weight is a hint: a term repeated several times or listed under "required" likely matters more, but a human reader decides.
