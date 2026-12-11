# Where tracker entries come from

## The website is closed to automated fetching

`dailymicrofiction.com` disallows all paths in robots.txt. Verified 24 Aug 2026:

| URL | Result |
| --- | --- |
| `https://www.dailymicrofiction.com/p/index` | `ROBOTS_DISALLOWED` |
| `https://www.dailymicrofiction.com/archive` | `ROBOTS_DISALLOWED`, all paths disallowed |
| `https://www.dailymicrofiction.com/api/v1/archive?sort=new` | `ROBOTS_DISALLOWED`, all paths disallowed |

`curl`, `requests`, and any other scripted HTTP are not an alternative. Reaching
blocked content by another method is not permitted, and the project's own
`CLAUDE.md` bans `curl` for web pages independently.

Entries in the tracker dated up to **30 June 2026** were built from the index
page while it was still reachable. That page lagged the publication by about a
month, which is how the tracker fell behind in the first place.

## WebSearch is discovery, not enumeration

`WebSearch` with `allowed_domains: ["dailymicrofiction.com"]` returns titles and
URLs. It returns no dates, no subtitles and no word counts, and it ranks by
relevance rather than recency. A search for August 2026 posts returned
"Backlog" (28 Feb 2026) and "$2,575,200,000" (18 Dec 2025) mixed in with genuine
August entries. Use it to check whether a specific post exists. Never use it to
decide what was published in a window.

## The newsletter is the source of record

Every post is delivered from `dailymicrofiction@substack.com` to the editor's
Gmail, and the email carries everything the twelve columns need.

| Tracker column | Where it comes from in the email |
| --- | --- |
| Date | The `date` header, converted to `America/New_York` |
| Title | The subject line, verbatim |
| Topic | Left of the `\|` in the preheader snippet |
| Model Used | Right of the `\|` in the preheader snippet |
| Model Source | `Subtitle` |
| Word Count | Counted from the body; see `word-count.md` |
| Characters, POV, Setting, Notes | Read from the body; see `profiling-style.md` |
| Link | The URL on the first body line, after `View this post on the web at` |

This is a better source than the index page ever was. It arrives at publication
time rather than a month later, it carries the full text, and the URL is
canonical rather than a guessed slug. The archive reaches back to at least
January 2024, so the same route serves any backfill.

### Enumerating

    from:dailymicrofiction@substack.com in:anywhere after:YYYY/MM/DD before:YYYY/MM/DD

`in:anywhere` matters: archived or filtered mail is otherwise missed. Start the
window one day before the tracker's newest date so at least one already-known
entry is available to calibrate the word count against.

Search previews show only the oldest messages of a thread, but DMF newsletters
are single-message threads, so the preview is complete. Pull each message with
`messageFormat: PLAIN_TEXT`.

### Non-post mail

The same sender also delivers sign-in links and administrative mail. Filter on
messages whose first body line matches `View this post on the web at`.

## Dates

The header timestamp is UTC. Convert to `America/New_York`, then take the date.
A post sent shortly before midnight belongs to the day it was intended for, and
that is the date the site shows. Confirmed against `Baby June`, emailed
2024-01-06 04:29 UTC and filed in the tracker as 2024-01-05.

When a timestamp is close enough to midnight that the choice changes the date,
ask rather than guess. Two independent corroborations are usually available: the
run of dates around it, and any story that lists a corpus, such as the craft
review of 10 Aug 2026, which named its ten stories in publication order.

## Gaps

A missing calendar date is normally a skip day. Confirm with the user before
concluding a post exists but was not emailed. If one did go out without an
email, open its URL through Claude in Chrome; that is the only fallback, and it
is slow enough to be worth using per post rather than per window.
