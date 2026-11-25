Load when: fitting a post to a named channel, checking a character or media limit, or checking what a platform's own rules allow before drafting.

# Platform limits and rules

Every figure below was read on the platform's own help, documentation or policy page on 25 November 2026, unless its status column says otherwise. Limits change without notice and differ by account tier, app version and region, so a number is a planning value: put a margin under it, and when a draft sits within about 10% of a limit, list `[VERIFY: limit in the current editor]` in the reply. Never put that marker in the post.

Status marks: **Official** = read on the platform's page today. **Press** = reported by a news outlet quoting the platform. **Unconfirmed** = only third-party pages state it; do not rely on it. **Vendor data** = the vendor's own analysis, not independent.

Ranking claims (best posting hour, link penalty, ideal hashtag count, reply timing) are not in this file. The platforms do not publish weights, and third-party claims contradict each other and expire. One exception is recorded below: X has published ranking code without its weights. Write for the reader and fit the display limit.

## Contents

- Limits: short-text feeds and image feeds
- Limits: LinkedIn formats
- Limits: blogging, newsletter and publishing platforms
- Limits: video platforms and forums
- Limits: transport (email clients and SMS)
- Documented rules and norms by platform
- Feed craft shared by every platform
- Not confirmed today

## Limits: short-text feeds and image feeds

| Surface | Text limit | Links and media | Tags and formatting | Status |
|---|---|---|---|---|
| X, standard post | 280 characters; a link always counts 23; emoji and CJK count 2 each; attached media counts 0 | Up to 4 media items (photos, GIF or video) | Hashtags count as text; no cap documented | Official |
| X, longer post | 25,000 (desktop, per the Premium page) or 4,000 (iOS and Android, per the how-to page); the two pages disagree, so write for 4,000 if mobile readers matter | As standard | Subscriber feature to write; everyone can read. Edit window 1 hour, subscribers only. Articles are also a subscriber feature | Official |
| Threads | 500 characters; in the API, emoji count by UTF-8 bytes, so emoji-heavy text fits fewer | At most 5 unique links per post (API rejects more since 22 Dec 2025); first URL becomes the link preview; carousel of 2 to 20 images or videos | Topic tag 1 to 50 characters, no periods or ampersands | Official |
| Threads, text attachment | Up to 10,000 characters attached to a post, plus a link; announced 4 Sep 2025 | The main post can link to the full piece | Attached text can carry style formatting and emoji | Official |
| Bluesky | 300 graphemes (and 3,000 bytes) | Links need rich-text facets (clients usually add them); link card built from the page's og:title, og:description and og:image; embeds are images, video, gallery or link card; alt text is a field per image | Up to 8 extra tags (64 graphemes each) besides tags in the text; no markup | Official (schema) |
| Mastodon | 500 characters by default; each server sets its own, so check the instance | Link counts 23; shorteners discouraged; 4 images (16 MB each) or 1 video (99 MB); poll of up to 4 options of 25 characters | Hashtags: letters, digits, underscore, not digits only; content warning collapses the body behind a summary line; alt text field per media | Official |
| Instagram caption | Feed shows only the first 3 lines before "More"; the 2,200-character cap is Unconfirmed | Link behaviour in captions Unconfirmed | 5 hashtags per post or Reel, announced 18 Dec 2025 | Press for the cap, Official for the 3 lines |
| Facebook post | No official ceiling found; the often-quoted 63,206 is Unconfirmed | Link preview taken from the page | Hashtags carry no documented role | Unconfirmed |

## Limits: LinkedIn formats

| Surface | Limit | Notes | Status |
|---|---|---|---|
| Post | 3,000 characters; past that, LinkedIn points to an article | A post carries one link or one image, not both; drafts and scheduling exist; the "see more" cut-off is not published | Official |
| Document post | 100 MB and 300 pages; PPT, PPTX, DOC, DOCX or PDF | Videos and animation in a document turn into still images; viewers can download it as a PDF; the file cannot be changed after upload, only its description; give it a title; keep hyperlinks secure; one page size throughout | Official |
| Poll | Question 140 characters; option 30 characters; 4 options on desktop and Android, 5 on iOS | Cannot be edited or reopened; may not ask for sensitive personal data | Official |
| Video | 15 minutes, 5 GB, 2 to 3 seconds minimum, aspect ratio between 1:2.4 and 2.4:1 | Keep key text away from the edges (safe zones) | Official |
| Article | No authoring on the mobile app; cover image or video, inline media, links, code blocks, embeds, quotes, lists | SEO title is cut after 60 characters; SEO description of 140 to 160 characters suggested | Official |
| Newsletter edition | Subscribers get push, in-app and email notice on publish | Suggested logo 300 x 300, cover 1920 x 1080; keep the chosen cadence | Official |

## Limits: blogging, newsletter and publishing platforms

| Platform | Documented facts | Status |
|---|---|---|
| Own blog or site | A page title has no length limit, but Google truncates the title link to the device width; the snippet comes from the page or the meta description, whichever fits the query better. A canonical link tells search engines which copy to rank: a redirect and `rel="canonical"` are strong signals, a sitemap entry is weak | Official |
| Medium | A post of 150 words or less is classed as shortform, shown only on profile and publication feeds and not in curated or digest distribution. Title and subtitle can be set separately for the preview card and the page. The import tool backdates the post and adds a canonical link; import only what you have the right to publish | Official |
| DEV | At most 4 tags; front matter keys `title`, `tags`, `canonical_url`, `cover_image` (1000 x 420 works best); the title already acts as the H1, so start body headings at H2; alt text goes in the image brackets; embeds use `{% embed URL %}`; RSS import can mark the source as canonical | Official |
| Hashnode | Official docs did not load today; check the editor | Unconfirmed |
| Substack | Gmail clips an email over about 102 KB, and links, images and the publication's header and footer text count toward that size; the editor warns. No word limit, but a post over 1,000,000 characters cannot be saved. Title test: needs 200 or more subscribers; suggested split 50% for 1 hour, then the winner goes to the rest | Official |
| beehiiv | Email subject defaults to the post title and preview text to the subtitle; both editable; A/B subject tests on paid plans | Official |
| Ghost | Email subject defaults to the post title; editable in the preview step; send a test to yourself first | Official |
| Kit | Up to 5 subject lines per A/B test | Official |
| Mailchimp | Its own analysis of customer sends recommends at most 9 words and 60 characters, at most 3 punctuation marks and at most 1 emoji in a subject line | Vendor data |

## Limits: video platforms and forums

| Surface | Documented facts | Status |
|---|---|---|
| YouTube title | 100 characters; some characters are not allowed | Official |
| YouTube description | 5,000 characters; the first lines show before "Show more"; each video should have its own description; 1 to 2 main phrases in title and description | Official |
| YouTube hashtags | The 3 judged most engaging appear above the title; more than 60 hashtags makes YouTube ignore all of them, and unrelated hashtags can lead to removal. (Older notes saying 15 are wrong.) Tags in the metadata play a minimal role | Official |
| YouTube chapters | Timestamps in the description: first at 00:00, at least 3, each section at least 10 seconds | Official |
| YouTube Shorts | Up to 3 minutes; title up to 100 characters | Official |
| Reddit | No title length is confirmed on a help page today (300 is widely quoted: Unconfirmed). Titles cannot be edited after posting | Official (edit rule) |
| Hacker News | No title limit stated on the guidelines page; rules for titles are in the next section | Official |

## Limits: transport (email clients and SMS)

| Item | Fact | Status |
|---|---|---|
| Gmail clipping | Gmail cuts messages over about 102 KB behind "View entire message" | Official (via Substack) |
| SMS segment | 160 characters in GSM-7, 70 if any character forces UCS-2 (emoji, curly quotes, many accents); when split, 153 and 67 per segment; limits 1,600 and 700 total | Official (Twilio, page modified 16 Sep 2026) |
| RCS | 160 per segment, up to 1,600 | Official (Twilio) |
| Subject and preview truncation | Email apps differ and change; the usability finding is to put the meaning in the first 40 characters (see [headlines and subject lines](headlines-and-subject-lines.md)) | Research |

## Documented rules and norms by platform

Rules are what the platform wrote down. Craft lines are practice, marked as such.

- **LinkedIn.**
  - Rules: automation, or excess posting that looks inauthentic, can reduce visibility, and posting limits vary by account standing. Members stay responsible for text they publish with AI help. LinkedIn asks authors to disclose heavy AI reliance when it is not obvious, says generic, low-substance, repetitive posts get less distribution, and lets readers flag a post as "Seems like AI slop".
  - Newsletter guidance: a name that states a clear theme, one clear headline per edition, SEO title and description set by hand, a few lines of real commentary when sharing an edition, a steady cadence, a cover image that is not generic stock.
  - Craft: the first two lines carry the point or the artifact; a document post's caption is a second hook; one idea per slide; slide 1 must work as the thumbnail.
- **X.** Rules: counting and subscriber limits above. X released the ranking code for its For You feed in May 2026: it names the behaviours scored (replies, reposts, quotes, clicks, profile clicks, shares, dwell time, follows) and the negative ones (not interested, mute, block, report), and keeps the weights private. So the safe reading is "do not write bait readers mute or report", and nothing about optimal spacing or timing. Craft: lead with a specific claim in the first words; name the topic in concrete nouns; a quote post adds a point the original lacks.
- **Threads.** Rules: link limit and attachment above. Craft: a long argument can sit in an attachment with a short post that stands alone; do not paste a shortened LinkedIn text.
- **Bluesky and Mastodon.** Rules: add alt text; Mastodon uses content warnings to collapse long or sensitive posts, and hashtags are the main discovery route there; use no link shorteners on Mastodon. Craft: compress to the sharpest claim; keep hashtags few and real.
- **Instagram.** Rules: 3-line caption fold and 5-hashtag cap above. Craft: the image or first slide works without the caption; one idea per slide; a caption's first line stands alone.
- **Facebook.** Rule: Facebook defines clickbait as a headline that withholds key information or exaggerates, and has reduced distribution for sources that do it repeatedly (announced 2016 and widened 2017). Write link text that states what the page contains.
- **YouTube.** Rules: metadata must describe the video; misleading titles, descriptions, tags or hashtags are against policy. Craft: put the answer in the first lines of the description; title each chapter by the question it answers.
- **Reddit.** Rules (Reddiquette, updated 5 Oct 2026): read the community's own rules before posting; keep titles factual and free of opinion; no ALL CAPS, no "BREAKING" or other time-sensitive words, no editorializing; never ask for votes, directly or by hint, and never organise vote campaigns; search for duplicates first; submit the original source; own-content links are fine within reason, with about 1 in 10 of a person's submissions as the rule of thumb; do not flood the queue; titles cannot be edited, so proof-read. Craft: share the insight and the numbers, not only the product; disclose the relationship to what you post.
- **Hacker News.** Rules (guidelines page today): do not use caps or exclamation marks to stand out, nor say how great the piece is; remove the site name from the title; drop a gratuitous number ("10 Ways to X" becomes "Ways to X") unless the number is meaningful; use the original title unless it misleads; link the original source; mark `[video]` or `[pdf]`; do not solicit votes or comments; do not delete and repost; use HN mainly for curiosity, not promotion; do not post generated text or automate posting, in submissions or comments. Show HN is for something people can run or hold now, made by the poster, who stays to discuss it: not blog posts, sign-up pages, newsletters or lists, and not a minor version bump; try-it-now without a sign-up is preferred; friends must not be asked to upvote.
- **Medium.** Rules: shortform (150 words or less) stays out of followers' daily digests and curated distribution; imports need rights and get a canonical link. Craft: set a distinct preview title only when it improves the card, not to bait.
- **DEV.** Rules: 4 tags; cross-posts are welcome with a canonical URL; follow the accessibility notes (alt text, no H1 in the body). Craft: a clear descriptive title with the terms a developer would search.
- **Newsletter platforms.** Rules: Gmail clipping and subject defaults above; commercial email also falls under the law in [email sequences](email-sequences.md). Craft: test subject lines only on lists large enough for a result to mean something; the platforms' own thresholds (200 subscribers on Substack) are floors, not guarantees.
- **Your own blog.** Rules (Google's documentation): a descriptive, concise `<title>` per page, no keyword stuffing, no boilerplate titles repeated across pages, one clearly main heading; Google's self-check for helpful content asks whether the title avoids exaggerating or shocking, whether the page offers original information beyond what it summarises, and whether first-hand experience, sourcing and author background are visible. Details on writing for the web are in [web and visual formats](web-and-visual-formats.md).

## Feed craft shared by every platform

- Feeds fold: the first line or two must carry the point alone. Most readers are on a phone; paragraphs of 1 to 3 sentences; no one-sentence-per-line run for a whole post.
- Spell out an acronym once for readers outside the niche.
- An engagement question helps only when the author wants replies and the question is specific.
- Tags and mentions: few, genuine, in the way the community uses them. Tag a person only when they are relevant.
- Add alt text to every image where the field exists; caption recorded video.
- A post that quotes a number keeps the number's conditions, even in 280 characters (see [repurposing](repurposing.md)).
- Do not say a post "performs" or "ranks" in the reply: the agent has no data.

## Not confirmed today

The official page could not be read for these; treat them as open and name them in `[VERIFY: ...]` in the reply when the draft depends on them: Instagram caption ceiling (2,200 is quoted), Instagram link behaviour in captions, Facebook post ceiling, Reddit title ceiling, Hashnode field limits, LinkedIn "see more" cut-off, limits for X Articles, Yahoo's current sender rules (see [email sequences](email-sequences.md)).
