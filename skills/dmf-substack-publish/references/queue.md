# Choosing the Story and the Slot

## The DMF working folder

**This is the one place a DMF skill records the working folder's path.** Every
other DMF skill says "the DMF working folder" and uses the folder its
scheduled task attaches, or this path in a hand-run session. When the folder
moves, change this section, the folder setting of both DMF scheduled tasks on
Harold (the daily brief and the monthly tracker and topic run), and nothing
else.

| | |
|---|---|
| Path on Harold | `~/OneDrive/Projects/Claude Cowork/Cowork Projects` |
| Windows form | `C:\Users\<user>\OneDrive\Projects\Claude Cowork\Cowork Projects` |
| Mount in `device_bash` | `$HOME/mnt/Cowork Projects` |

It holds `DMF_Story_Tracker.xlsx` and its backups, the slates and forecasts,
`DMF_Brief_Ledger.md`, `DMF_Continuity.md`, the briefs (`DMF_Story_Brief_<topic-slug>_<YYYYMMDD>.md`)
and the drafts (`DMF_Story_<topic-slug>_<YYYYMMDD>.md`, beside their briefs).
Read them with `device_bash` on the device; stage nothing just to read it.

**Connect the folder first.** Call `get_device_info`. If `connectedFolders`
does not include the working folder, request it with
`device_request_folder_access` and the path above. Ask once, for that folder
only.

## The ledger is the queue

Every brief run appends one row to `DMF_Brief_Ledger.md`. Since
`dmf-story-brief` v6.0 the file holds two tables: `## Runs (v3–v5, frozen)`,
whose rows can still be queued, and `## Runs (v6)`, where new rows go. In both,
the **Brief** column names the brief file and the **Status** column says where
the story stands, and with the leading pipe `awk -F'|'` reads Brief as `$9`
and Status as `$10`, so the commands below read both tables unchanged. In a
Runs (v6) row, `$8` is the **Arc** column (`R1-2/4`, or `-`); in a frozen row
`$8` is `Mach` (`Y` or `N`), so treat `$8` as an arc only when it matches
`R<n>-<n>/<n>`. `dmf-story-brief`'s
`references/ledger.md` defines the values and which skill writes each one.
This skill writes `drafted`, `scheduled YYYY-MM-DD` and `unrecoverable`, and
nothing else in the file.

```bash
cd "$HOME/mnt/Cowork Projects"
# date | topic | arc-or-mach | brief | status, oldest first, both tables
grep -E '^\| 20[0-9]{2}-' DMF_Brief_Ledger.md | awk -F'|' '{print $2"|"$3"|"$8"|"$9"|"$10}'
# which brief and draft files are present
for f in $(grep -oE 'DMF_Story_Brief_[a-z0-9-]+_[0-9]{8}\.md' DMF_Brief_Ledger.md); do
  d=${f/Story_Brief_/Story_}
  echo "$([ -f "$f" ] && echo brief || echo NO-brief) $([ -f "$d" ] && echo draft || echo no-draft)  $f"; done
```

**Pick the newest row whose Status is `drafted` or `briefed`**, unless the user
named one, then apply the arc rules below. Skip the rest without checking: `scheduled …` and `published` rows
are done, and `unrecoverable` rows wait for the user. A `scheduled` row whose
date has passed and that is not yet `published` is waiting for the monthly
tracker update; leave it.

Before committing to the pick, confirm on the Scheduled tab that no scheduled
post carries its keyword (the text before ` | ` in the subtitle, the brief's
topic in title case). A hit means a run scheduled it without writing Status:
set `scheduled <that date>` and take the next row.

**Blank Status** marks a row logged before 2026-11-22. Resolve blank rows only
when no `drafted` or `briefed` row remains, or the user asks, newest first,
with the legacy checks under "Resolving a blank row", and write the Status you
find so no row is checked twice.

## Arc episodes

An automated arc (`dmf-story-brief`'s `continuity.md`) publishes as three to
five stories in order. Three rules keep the order:

1. **Predecessor first.** When the picked row is episode *n* of an arc and
   episode *n−1* is neither `scheduled …` nor `published`, take episode *n−1*
   instead (and so on back). If the predecessor is `unrecoverable`, skip the
   arc, take the newest `drafted` or `briefed` row outside it, and flag the arc
   in the report.
2. **Earlier episodes, earlier slots.** In a run that queues several stories,
   episodes of one arc take slots in episode order, whatever the brief order.
3. **Two days apart.** Episodes of one arc sit at least two days apart on the
   calendar: if the next open slot is within a day of the previous episode's
   date, take the first open slot after that gap, and use the skipped slot for
   a row outside the arc when the run queues more than one story.

Each episode keeps its own title and keyword (`references/house-style.md`).

## Recovering a missing brief

A `briefed` row, or a blank row that is neither published nor scheduled, whose
brief file is missing needs its full five-part brief, which now exists only in the transcript of the scheduled run that
wrote it. Where that transcript can and cannot be read, as tested on
20 Nov 2026:

- **Not reachable:** past-chat search and the recent-chats list (scheduled
  runs do not appear as chats), and the scheduled-task listing tool (it shows
  the task and its last run's session id, with no transcript; Harold's runs
  hand off to the desktop app in about three seconds).
- **Where it lives:** the Claude desktop app on Harold, under **Scheduled →
  <the daily brief task> → History**, one entry per run, dated in Eastern time.
  The row's ledger date is the run's date; a row logged after midnight UTC
  can sit under the previous evening's entry.
- **Route to try:** computer use on Harold, opening that history entry and
  reading the brief from the run's final output. This route is untested; if it
  works, record the clicks here in the same edit. If computer use is not
  available or the entry does not show the brief, stop and report the row's
  date and topic for the user to open.

A recovered brief is saved as the filename its ledger row names, committed to
the device and confirmed with `ls` before step 2, so the next run finds it.
If recovery fails, set the row's Status to `unrecoverable` and take the next
row. Never rebuild a brief from the thesis line alone: the characters, setting and
beats are what `dmf-story` needs, and inventing them produces a different
story under the old row's name.

**Age.** A row whose topic was tied to a
date that has passed (Halloween, Black Friday) is still queued in order, with
the gap noted in the report, per the calendar-bound rule below.

## Resolving a blank row

Rows from before the Status column carry no record of what happened to them.
For each, newest first:

1. **Already published?** Search the newsletter in Gmail:
   `from:dailymicrofiction@substack.com (<noun> OR <noun> OR <name>)`,
   with two or three distinctive words from the brief or its thesis: an
   original character's name, the setting's proper noun, the topic word. A hit
   is a match only when the email's body tells the same story. A shared roster
   name (Elena, Sarah) or a shared topic word is not enough by itself.
   Stories drafted from a brief carry `(automated)` in the subtitle
   (`Grass | Opus 5 (automated)`); a newsletter without the tag is not a
   brief's story even when its keyword matches. Write `published`.
2. **Already scheduled?** Match the Scheduled tab's subtitles by keyword, and
   confirm by the opening paragraph. Write `scheduled <date>`.
3. **Neither:** write `drafted` if a draft file sits beside the brief,
   `briefed` if only the brief does, and recover the brief as above if neither
   does; write `unrecoverable` if recovery fails.

Batch it: one Gmail search,
`from:dailymicrofiction@substack.com after:<oldest blank row date>`, in the
summary view, returns every newsletter's title and `Keyword | Model` line at
once; match the blank rows against that list and open only tagged candidates.

Report rows resolved this way in one table: date, topic, Status written, and
the evidence (newsletter title and date, or scheduled slot).

**Writing Status.** Edit only the Status cell, re-stage the ledger first and
pass its `mtimeMs` as the commit guard. The first run that finds no Status
column adds the header cell and a blank cell to every row before anything
else.

## The slot

Open the Published list and the Scheduled tab. The next open slot is the first
day, starting tomorrow, with no published post dated that day and no scheduled
post set for it. Each run takes exactly one slot. A run that queues several
stories, at the user's request, takes consecutive open days in brief order
(newest brief, earliest slot), except that episodes of one arc keep their
episode order and their two-day spacing (above).

The 8:00 AM time is fixed. A user-named time or date overrides it for that run.

## Calendar-bound briefs

Some briefs set the story on a dated event (Giving Tuesday, a holiday, a
release). Do not move such a brief to the event's date on your own. Queue it in
order, and note the gap between the story's date and the publish date in the
report, so the editor can reorder by hand.
