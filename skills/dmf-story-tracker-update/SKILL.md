---
name: dmf-story-tracker-update
description: "Updates the Daily Micro Fiction (DMF) story tracker, DMF_Story_Tracker.xlsx, with newly published stories and fills in their profile columns, sourcing entries from the publication's own newsletter because dailymicrofiction.com blocks automated fetching. Use this skill whenever the user asks to update the tracker, catch the tracker up, add recent stories to the spreadsheet, profile tracker rows, backfill characters, POV, setting or notes, extend the Summary sheet, or recover which model wrote a story. Trigger on casual phrasings too: \"the tracker's behind,\" \"add August to the spreadsheet,\" \"fill in the rest of the stories,\" \"how many stories are in the catalogue,\" \"what's my total word count.\" \n"
---

# DMF Story Tracker Update

Bring `DMF_Story_Tracker.xlsx` current: one row per published story, twelve
columns, newest first, with the Summary sheet's live formulas still reaching
every row.

**File location:** `DMF_Story_Tracker.xlsx` in the DMF working folder: the
folder the scheduled task attaches, or, in a hand-run session, the path
recorded in `dmf-substack-publish/references/queue.md`, the only place a DMF
skill records it. Stage it, work on the copy in the container, commit it
back. Never edit in place on the device.

## Style rules

`dmf-story`'s Style Rules section governs the Notes, Setting, Characters and
POV columns and anything else this skill writes, including quoted or
paraphrased story speech.

## Source of record

Read `references/sources.md` before the first pull of any session. The short
version:

| Route | Status |
| --- | --- |
| `WebFetch` on `/p/index`, `/archive`, `/api/v1/archive` | Blocked. robots.txt disallows all paths |
| `curl`, `requests`, any scripted HTTP | Not permitted, and not a workaround for a robots block |
| `WebSearch` limited to the domain | Titles and URLs only, ranked by relevance rather than date. Discovery, never enumeration |
| **The newsletter, in the editor's Gmail** | **The source.** Title, subtitle, canonical URL, full text, publication timestamp |
| Claude in Chrome | Fallback for a post that was published without an email |

The newsletter arrives from `dailymicrofiction@substack.com`. Subject is the
title as published. The preheader snippet is the subtitle in `Topic | Model`
form. The first body line is `View this post on the web at <canonical URL>`.
The body is the whole story.

## Procedure

### 1. Stage and inspect

Stage the workbook and record the `mtimeMs` the stage returns; it becomes the
`expectedMtimeMs` guard on commit. Read the current last row, the newest date,
and the count of profiled rows. Do not assume the previous session left the file
where the Read Me says it did.

### 2. Enumerate

    from:dailymicrofiction@substack.com in:anywhere after:YYYY/MM/DD before:YYYY/MM/DD

Use `in:anywhere` so archived or filtered mail is not missed. Start the window
one day before the tracker's newest date so the boundary entry is available for
calibration. Record message IDs.

### 3. Pull

`get_message` with `messageFormat: PLAIN_TEXT` for each ID. Extract subject,
snippet, date header, the URL from the first body line, and the body.

### 4. Normalize

- **Date** — convert the UTC header to `America/New_York` and take the date
  part. A post sent just before midnight belongs to the day it was intended for,
  which is the date the site shows. When the timestamp is close enough to
  midnight that this matters, ask rather than guess.
- **Topic** — the text left of the `|` in the snippet. Lowercase common-noun
  phrases; keep capitals for proper nouns and acronyms (`foom`, `meta bullshit`,
  `Botswana`, `RLVR`). Semicolons separate multiple tags.
- **Model** — the text right of the `|`, verbatim. **Model Source** is
  `Subtitle`.
- **Link** — the canonical URL from the body. Never construct a slug by hand.
- **Word count** — see step 5.
- Gaps in the run of dates are skip days. Confirm with the user rather than
  hunting for posts that do not exist.

### 5. Calibrate the word count, then count

**This step gates the run.** Load `references/word-count.md`. Run
`scripts/wordcount.py` against the emails for entries whose archive word count
is already in the sheet, and compare. The rule reproduces the archive figure
exactly when it is right; anything off by more than a word or two means the
stripping is wrong, and the fix goes in before any row is written.

Strip the `View this post on the web at ...` line, everything from
`Unsubscribe https://substack.com/redirect/` onward, and any bracketed
`[ https://substack.com/redirect/... ]` link artifact left inline by the email
renderer. Count what remains.

### 6. Profile

Read each story and fill Characters, POV / Narration, Setting and Notes.
`references/profiling-style.md` holds the house register for these four columns,
with worked examples from rows already in the sheet. Profile every new row
unless the user says otherwise; the body text is already in hand, so the
retrieval is free and only the reading costs anything.

### 7. Rebuild the workbook

**Never call `openpyxl`'s `insert_rows` on this workbook.** It shifts values
while leaving hyperlink anchors, row heights and the autofilter behind, and it
does not touch the Summary formulas. A previous update did exactly this and left
ten share-link hyperlinks anchored 28 rows above the rows they describe.

Use `scripts/rebuild_tracker.py`, which reads the whole data block into memory,
merges the new rows, sorts by date descending, and rewrites the block with
styles applied by rule. `references/workbook-structure.md` documents the column
spec, the two style templates, the formula ranges and the prose cells that go
stale. Back the original up under a dated filename before overwriting.

### 8. Verify

Every check in `references/verification.md`, in order. The two that catch the
most:

- **Recalculate.** `soffice --headless --convert-to xlsx` forces the Summary
  formulas to evaluate, then read the values back and compare them against an
  independent count in Python. A figure reading low means a formula range was
  missed.
- **Assert, do not eyeball.** Row count, sequence 1..N with no gaps, dates
  monotonically non-increasing, no duplicate Link, no duplicate date-and-title.

### 9. Deliver

`SendUserFile` the workbook and the dated backup, then `device_commit_files`
both into the working folder, passing the staged `mtimeMs` as
`expectedMtimeMs`. Report what changed, what was skipped, and any field that is
a judgment call the user may want to overrule.

### 10. Mark the ledger

`DMF_Brief_Ledger.md` sits in the same folder and is the DMF publishing queue.
This skill writes one value in it, `published`, and nothing else. The file can
hold two tables, `## Runs (v3–v5, frozen)` (nine columns) and `## Runs (v6)`
(thirteen); find the Status cell by its header in whichever table holds the
row, never by a fixed position. For each
ledger row whose Status is `scheduled YYYY-MM-DD`, look among this run's
pulled newsletters for a story of that date whose subtitle (the snippet)
carries `(automated)`. Where one exists, set the
row's Status to `published`, editing only that cell, with the ledger's staged
`mtimeMs` as the commit guard. A scheduled date with no matching tracker row,
or one whose story lacks the tag, stays as it is and goes in the report.
Blank Status cells are left for `dmf-substack-publish`. If the ledger is
missing, skip this step and say so.

## Invariants

These keep the workbook from re-accumulating the problems this skill exists to
fix.

- **`Link` is the unique key.** One row per post, no duplicate URLs.
- **Green fill in column A is derived from column H**, applied at write time
  wherever Characters is non-empty. It is never hand-maintained.
- **Every Summary formula range ends at the last data row.** There are 60 of
  them, including the 20 tag counts. Extend all of them or none of them.
- **The autofilter ref ends at the last data row.**
- **Word counts come from the calibrated rule**, and the calibration runs first.
- **Prose cells are part of the update.** The Story Tracker blurb in A2 and the
  Read Me entries carry counts and dates that go stale silently.
- **The tracker is regenerated, never hand-edited in the container.** The one
  derived file elsewhere, `dmf-story`'s `casting-priority.md`, is regenerated
  quarterly as a `dmf-story` release, not by this skill.

## Open backlog

Two jobs the newsletter route makes reachable and this skill does not do in one
pass. Offer them; do not start them unasked.

- **Profile the older rows.** Most of the catalogue still carries index metadata
  only. Budget one session per month of backlog, roughly thirty stories.
- **Recover models for older rows.** Naming the model in the subtitle is a
  recent practice. For older posts the only route is the Claude conversation
  linked from the post's cover image, which needs Claude in Chrome and a click
  per post. Slow, and the yield is one cell.

## Version control and maintenance

This skill is versioned. The current version is **v5.0**, recorded on the first
line of `VERSION` in the root directory. The full history lives in
`CHANGELOG.md`, also in the root directory.

**Whenever this skill is modified:**

1. Bump the version to the next whole number (v1.0 → v2.0 → v3.0, and so on;
   one whole-number increment per change).
2. Update the first line of `VERSION`, and the version reference in this
   section.
3. Add a new entry at the top of `CHANGELOG.md` recording the new version, the
   date, **what changed**, and **the reason for the change**.

A version bump without a changelog entry is an incomplete change. If a
modification changes the workbook's shape, update
`references/workbook-structure.md` and `references/verification.md` in the same
edit so the spec and the checks stay in sync.

**Structural invariants for the skill itself:**

- **SKILL.md has a hard ceiling of 250 lines.** Anything past it goes to
  `references/`.
- **One authoritative home per datum.** The column spec lives in
  `workbook-structure.md` and nowhere else; do not re-summarize it here.
- **Every reference file named in the procedure exists** and is loaded
  conditionally, not all at once.
