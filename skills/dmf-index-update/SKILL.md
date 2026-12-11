---
name: dmf-index-update
description: "Audits and updates the Index page of Daily Micro Fiction (dailymicrofiction.com/p/index) through Claude in Chrome, the way dmf-substack-publish handles posts: reads the newsletters in Gmail for a window (by default from the first day of last month), compares them with the live page and its editor draft, lists every story the page lacks, gaps included, then inserts each entry (Keyword, DDMonYYYY, the date linked to the story) in its alphabetical place in the Substack editor and presses Update now, with no email, after the user's yes. A run with nobody present stages the entries it is sure of and stops before publishing. Use this skill whenever the user asks to update, catch up, backfill, fix or publish the DMF Index page, to check what is missing from the Index, or to stage Index entries for review. Trigger on casual phrasings too: \"do the Index,\" \"the Index is behind,\" \"add the new stories to the index,\" \"publish the staged Index entries,\" \"what's missing from the Index.\"\n"
---

# DMF Index Update

Keep the DMF Index page complete: one dated, linked entry per published story,
filed under its keyword in the page's alphabetical letter blocks. Each run
audits a window of newsletters against the page first, so stories the page
skipped weeks ago come back alongside the newest ones, and only then edits.
A second run over the same window finds nothing to add.

## Position in the pipeline

```
dmf-substack-publish -> (8:00 AM send) -> newsletter in Gmail -> dmf-index-update -> /p/index
                                                     \-> dmf-story-tracker-update -> tracker
```

The newsletter is the source for both this skill and the tracker. This skill
writes only the Index page; the tracker, the ledger, the working folder and
every other post stay untouched.

## Style rules

`dmf-story`'s Style Rules section governs everything this skill says in
conversation and in its report.

## Modes

| Mode | When | Steps | What changes |
| --- | --- | --- | --- |
| **audit** | "What's missing from the Index," "check the Index" | 1 to 5, then 8 | Nothing |
| **stage** | "Stage the entries," "put them in the draft," "don't publish yet," and every run with nobody present | 1 to 6, then 8 | The editor's autosaved draft; the live page stays as it was |
| **update** (default) | Any other request to update, catch up, backfill or do the Index | 1 to 8 | The draft, then the live page after the user's yes |

A request to publish entries an earlier stage run left in the draft is an
update run with nothing new to add. Only the user's words in this session set
the mode.

## Reference files

| Step | Load |
| --- | --- |
| 1 to 7 | `scripts/index_tool.py` (its docstring is the usage) |
| 1, 3, 6, 7 | `references/editor-mechanics.md` |
| 4, 5 | `references/index-format.md` |
| 2 | `dmf-story-tracker-update`'s `references/sources.md`, Dates |

Load `chrome-browser` before the first browser step, as that skill requires.
The browser is Claude in Chrome even when the session's preferred browser is
the built-in pane: the Substack sign-in lives in the user's Chrome, and
Substack met the cloud browser with a robot check (17 Nov 2026).

## Procedure

Set up a task list with one item per step. Keep the run's scratch files
(`raw.json`, `stories.json`, `live.json`, `editor.json`, `plan.json`, result
parts) in the session's scratch directory; the DMF working folder is out of
scope.

**Every payload's result** is either its JSON or, when longer than 900
characters, a `stored` notice with `length`, `parts`, `hash` and a `summary`.
For a notice, run `js read --part K` for each part on the same page load, save
each part's text exactly as returned in its own file, and run `join` with the
notice's length and hash (`references/editor-mechanics.md`, Reading results).

### 1. Set the window and read the live page

    python scripts/index_tool.py since [--from YYYY-MM-DD]

prints the window's first day (`since`) and the Gmail query for it. The
default is the first day of the previous month, which covers the whole of
last month and this one; `--from` takes a start the user named ("check since
September"). Open `https://www.dailymicrofiction.com/p/index` in a new tab, run
`js live --since <since>` there with `javascript_tool`, and save the JSON as
`live.json`. `ok:false` means the page is not the Index as this skill knows
it: stop and report what the page shows. If `newest` is older than `since`,
the page is more than a month behind: run `since --newest <newest>` (with the
same `--from`, if any) and read the page again with the new day.

### 2. Gather the newsletters

Run the printed query with `search_threads`, `pageSize` 50, following
`pageToken` until it runs out. The search results carry thread ids only (on
1 Dec 2026 no view returned a date or snippet), so call `get_thread` with
`messageFormat: MINIMAL` on each id, in parallel batches, and write one object
per message to `raw.json`: `id`, `date`, `subject`, `snippet`. Then

    python scripts/index_tool.py normalize raw.json -o stories.json

Mail that is not a story (sign-in links, admin notices) lands in `skipped`. An
exact second copy of a message is skipped too; the same story on two dates, or
one link on two messages, is flagged `duplicate` for the user.

### 3. Read the editor

Open the Index editor (`references/editor-mechanics.md`, Hosts and pages). A
sign-in form, a robot check, or an editor that is not the Index is a stop:
report it and leave the page alone. Run `js editor --since <since>` with the
same day as step 1 and save it as `editor.json`.

### 4. Plan

    python scripts/index_tool.py plan stories.json live.json editor.json -o plan.json

| Bucket | Meaning | Action |
| --- | --- | --- |
| `live` | On the live page, by link or by keyword and date | None |
| `staged` | In the editor draft, not yet live | Published in step 7 |
| `add` | Missing from both; `kind` is `new` (newer than the page's newest date) or `gap` | Inserted in step 6 |
| `needs_url` | Missing from both by keyword and date; its link is not in hand yet | Read the email, then re-plan |
| `check` | Missing by link, but the page already has an entry on that date | Shown to the user; added only with `--include <slug>` |
| `errors` | `multi-tag`, `no-letter`, `bad-url`, `near-midnight`, `duplicate` | Shown to the user; never inserted |
| `excluded` | Left out with `--exclude <slug>` | Listed in the report |
| `outside` | Dated before `since` (Gmail's day boundary lets a few in) | Ignored |

For each `needs_url` row, call `get_thread` with `messageFormat: PLAIN_TEXT`
and add the body's first line to that message's `raw.json` object as `body`.
The link always comes from `View this post on the web at <URL>`; a slug made
from the title is a guess. Read bodies only for these rows, since each runs to
several kilobytes. Re-run `normalize` and `plan` until `needs_url` is empty;
some of these stories turn out to be `live` under another keyword once their
link is known. Set `display` on every `add` row's message by
`references/index-format.md`, Keyword casing; an existing line's casing wins
on its own.

Then run `js apply plan.json --dry-run` in the editor. Any error aborts the
whole payload with nothing changed:

- `near an existing line`: the new keyword resembles a line already in its
  block (`index-format.md`, Near-duplicate keywords). The user decides: the
  story joins that line (set `display` to the line's keyword) or gets its own
  (set `"newline": true` on its message).
- `new line needs a display keyword`: set `display` as above.
- Anything else: re-plan with `--exclude <slug>` and keep the reason for the
  report.

Repeat until the dry run returns `ok:true`, and check each action's letter,
line and neighbour against `index-format.md`.

**`draft_diff`** lists letter blocks where the editor draft differs from the
live page outside the window's own entries, most likely the user's own
unpublished edit. Run `js block --letter <X> --since <since> --on live` on the
public page and `--on editor` in the editor for each one, and keep both sets
of lines for step 5. The insert goes ahead; the diff matters at step 7.

### 5. Show the audit

Before changing anything, send the user the audit: the window and the page's
newest date; every `add` row as it will read (**keyword, DDMonYYYY**, the
title, `gap` or `new`, and whether it joins a line or starts one, with its
neighbour); the `check` rows with what the page already has on that date; the
near-duplicates; the `errors`, `excluded` and `skipped` rows with their
reasons; how many stories are already `live` and `staged`; any casing choice
they may want to overrule; and any `draft_diff` lines, live beside draft. Wait
for an answer only when a `check` row, a near-duplicate or a casing choice
needs one. In audit mode the run ends here: go to step 8.

### 6. Insert

Run `js apply plan.json` in the editor. It inserts every `add` row in one
editor transaction; its summary gives `ok`, `untouched` (the rest of the page
is unchanged) and any `bad` stories. If `ok` is false after `applied: true`,
join the full result, run `js undo`, re-run `js editor --since <since>` and
confirm its `digest` and `entries` equal `editor.json`, then stop and report.
Wait for the header button to read **Saved**. In stage mode the run ends
here: go to step 8.

### 7. Publish

Re-run `js editor --since <since>`, save it as `editor.json`, and re-run
`plan`. Every story from step 6 should now sit under `staged`, with `add` and
`needs_url` empty. Then ask the user for a yes, listing what will go live
(`staged`, one line per entry); skip the question only when their request in
this session already said to publish the live Index. A `draft_diff` always
needs its own yes, because publishing makes those lines live too; without it,
the run stops here with the entries staged.

With the yes, follow `references/editor-mechanics.md`, Publishing: **Update**
opens the Publish dialog, whose footer button must read exactly **Update
now**, with no email, send or notify option anywhere in it. Anything else (a
**Send** label, an email checkbox, an audience other than Everyone) is a stop:
**Cancel**, leave the draft staged, report.

After **Update now** the tab lands on the public `/p/index`. Run
`js verify plan.json` there. It checks every `add` and `staged` story on the
live page and that the page now matches the draft outside the window
(`matchesDraft`). On a miss, wait ten seconds, reload once and verify again; a
second miss goes in the report with the story's slug and what the page showed.

### 8. Report

In this order: the mode and the window; what went live or is staged and
waiting, one line per entry in the page's form (**keyword, DDMonYYYY**, then
the story title), with gap fills marked; new lines and their neighbours;
`check`, near-duplicate, `errors`, `excluded` and `skipped` rows with their
reasons; casing choices the user may want to overrule; any `draft_diff` and
what was done about it; anything stopped. Close every tab this run opened.

## Runs with nobody present

A run started by a schedule, or one whose request says not to wait, is a
stage run: nobody can answer a question, and publishing needs a yes. It uses
the default window and the casing rules, and leaves out with `--exclude` every
story it would otherwise have to ask about: `check` rows, near-duplicates,
casing that could go either way. It inserts the rest, waits for **Saved**, and
ends with the report, which lists each story left out and the question it
needs, so the user can answer and run again. A `draft_diff` changes nothing
here. It never presses **Update**, even for entries staged by earlier runs.

## Invariants

- **Publishing needs a person.** Only a run with the user present, and their
  yes, presses **Update now**. The Claude Duet routine "Weekly DMF Index
  entries" proposes entries on Sundays; this skill makes them.
- **The newsletter is the source.** Dates come from the email's `date` header
  in Eastern time, keywords from the text before ` | `, links from the email's
  first line.
- **The website is read through its pages in the user's Chrome**, as
  `dmf-substack-publish` reads its post pages: the public Index and its
  editor. Substack's internal JSON endpoints (`/api/v1/...`) are off limits
  even when signed in. `curl`, `WebFetch` and scripted requests stay off the
  site.
- **Never sign in, never pass a robot check.** Either is a stop for the user.
- **Audit first.** The user sees the full list of what the page lacks before
  the draft changes, or in the report of a run with nobody present.
- **Insert only.** Existing text, links, order and punctuation stay as they
  are, even a known slip (`references/index-format.md`, Known
  irregularities).
- **Idempotent.** A story whose link, or keyword and date, is already on the
  page or in the draft is never inserted again.
- **One authoritative home per datum.** Page layout and the window's rules
  live in `index-format.md`, pages, selectors, dialogs and result handling in
  `editor-mechanics.md`, payload code in `scripts/index_tool.py`.

## Version control and maintenance

This skill is versioned. The current version is **v3.0**, recorded on the first
line of `VERSION` in the root directory. The full history lives in
`CHANGELOG.md`, also in the root. On any modification, bump one whole number,
update `VERSION` and this line, and add a `CHANGELOG.md` entry with the
version, the date, what changed and why; a bump with no entry is an incomplete
change. **SKILL.md has a hard ceiling of 250 lines**, and anything past it
moves to a `references/` file. When the editor or the page layout changes
under this skill, record the new behaviour in `references/editor-mechanics.md`
or `references/index-format.md`, and in `scripts/index_tool.py` where the
payloads depend on it, in the same edit as the procedure change.
