# The DMF Index Page

What the Index looks like, where a new entry goes, and which stories an audit
counts as missing, read off the live page and its editor on 18, 22 and 29 Nov
and 2 Dec 2026. This file is the authority on the page's layout and the audit window.
`scripts/index_tool.py` implements the rules below; change both in the same
edit.

## Anatomy

- **Public page:** `https://www.dailymicrofiction.com/p/index`, titled
  "The DMF Index" with the description "A living anthology of AI-written
  stories."
- **Letter blocks:** one paragraph per initial letter, in alphabetical order.
  The paragraph's first line is the capital letter alone, bold; each entry
  follows on its own line, separated by soft line breaks (Shift+Enter in the
  editor, `hardBreak` nodes in the document, `<br>` on the page). A blank line
  between letters is the paragraph gap. Letters with no entries may have no
  paragraph; a story whose letter has none stops with an error, and the user
  decides whether that letter gets a block.
- **Entry line:** `keyword, DDMonYYYY, DDMonYYYY, ...`. The keyword and the
  first comma are plain text; each date is its own link to its story; dates
  are separated by `, ` in plain text.

```
B
basketball, 03Jun2026, 29Jun2025
benevolent AI dictatorships, 16Jan2026
big blobs of compute, 20Nov2026
board games, 02Jun2026
```

## Dates

- Format `DDMonYYYY`: two-digit day, English three-letter month, four-digit
  year, no spaces (`02Nov2026`).
- The date is the day the post was intended for: the newsletter's `date`
  header converted to America/New_York. Posts go out at 8:01 to 8:03 AM, so
  the conversion sits far from midnight; a timestamp between 11 PM and 1 AM
  is flagged `near-midnight` and left for the user, per
  `dmf-story-tracker-update`'s date rule.
- **Newest first** on every line. A new date goes before the first existing
  date older than it: the front of the line for a current story, somewhere in
  the middle for a gap.
- Each date links to `https://www.dailymicrofiction.com/p/<slug>`, the URL on
  the newsletter's first line, with the same link attributes as the page's
  other date links (new tab, `noopener noreferrer nofollow`).
- One story, one date. Two messages for the same story on different days, or
  two messages carrying one link, are flagged `duplicate`: one of them is
  likely a test send or a resend, and the user says which date stands.

## Keywords

The keyword is the subtitle's text before ` | `: `Thanksgiving | Opus 5.5
(automated)` gives `Thanksgiving`. One keyword per story. A subtitle keyword
with a semicolon (`multi-tag`) is reported and left whole until the user says
how such stories are filed.

### Matching an existing line

Case-insensitive, with straight and curly apostrophes treated as equal, within
the keyword's letter block. A match puts the date on that line and keeps the
line's own casing (`Big Blobs of Compute` joins `big blobs of compute`). Two
lines with the same keyword stop the story with an error.

### Near-duplicate keywords

A keyword that matches no line exactly may still be near one in its block:

- the same letters once spaces and punctuation go (`datacenters` and `data
  centers`);
- the same after a plural ending is dropped (`leaf blower` and `leaf
  blowers`);
- one is the other plus more words (`fertility` and `fertility collapse`).

The dry run stops such a new line (`near an existing line`) and names the
line it resembles. The user decides: the story joins that line (`display` set
to the line's keyword) or starts its own (`"newline": true`). On 2 Dec 2026
Charlie filed Datacenters under `data centers` and gave Fertility its own
line beside `fertility collapse`. A run with nobody present leaves such a
story out and reports it.

### Keyword casing (new lines only)

Subtitles are in title case; the page is not. Set `display` for a new line by
these rules, which reproduce every line on the page:

- **Lowercase common-noun phrases:** `big blobs of compute`, `leaf blowers`,
  `board games`, `release cadence`, `memory pruning`.
- **Keep capitals for** proper nouns (`Halloween`, `Thanksgiving`, `Botswana`,
  `Taiwan`, `Ukraine`, `Riemann Hypothesis`, `Taiwanese Independence`),
  acronyms and initialisms (`RLVR`, `CEDOT`, `AI` inside a phrase: `AI
  economy`, `benevolent AI dictatorships`), and model or product names
  (`Fable 5.1`).
- **Keep a lowercase subtitle as written** (`btd6`, `foom`).
- **Curly apostrophes** (`father’s day`); `normalize` converts straight ones.

When a keyword could go either way, pick by these rules and name the choice in
the audit so the user can overrule it; a run with nobody present leaves that
story out instead.

## Placement of a new line

Inside the letter block, before the first existing entry whose keyword sorts
after the new one, comparing case-folded text character by character. That
reproduces the page's order, including:

| New keyword | Lands between |
| --- | --- |
| `big blobs of compute` | `benevolent AI dictatorships` and `board games` |
| `btd6` | `bribes` and `budgets` |
| `RLVR` (existing) | `rights of humanity` and `robots` |
| `Taiwan` | the line before `Taiwanese Independence` |
| `AI economy` | `AI consciousness` and `AI research` |
| `Fable 5.1` (existing) | before `fables` (a space sorts before a letter) |

A keyword that sorts after every entry goes at the end of its block; when the
block ends in a line break, the new line goes after that break and the block
keeps its closing break. The letter is the keyword's first character; a
keyword that starts with a digit or symbol stops with `no-letter`.

## The audit window

- **Default:** every newsletter from the first day of the previous month to
  today. A run on 2 Dec 2026 covers 1 Nov to 2 Dec.
- **Further back on request:** a start day the user names (`since --from`).
- **Never shorter than the page's lag:** when the live page's newest date is
  older than the window's first day, the window starts at that newest date,
  so no story newer than the page drops out of sight.
- **Missing** means the story's link, and its keyword with its date, are both
  absent from the live page and the editor draft. A missing story newer than
  the page's newest date is `new`; an older one is a `gap`. Both are added.
- **Possibly filed already:** a story missing by link and keyword whose date
  the page already carries under another keyword or link is a `check` row.
  The user says whether it is the same story; a confirmed miss is added with
  `plan --include <slug>`.
- Stories before the window are out of the run's sight. To sweep an older
  stretch, name its start.

## Known irregularities

Left exactly as they are; this skill only inserts.

- The Ukraine line is missing a comma between `11Jul2026` and `24Jun2026`
  (seen 22 Nov 2026).
- Older entries predate the newsletter route and may have no matching email;
  that is expected.
