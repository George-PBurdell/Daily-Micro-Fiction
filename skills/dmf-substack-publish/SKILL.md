---
name: dmf-substack-publish
description: "Takes a finished or brief-only Daily Micro Fiction (DMF) story and queues it on dailymicrofiction.com in the house style through Claude in Chrome: drafts the story with dmf-story if only a brief exists, builds the Substack post (title, Keyword | Model subtitle, body, divider and Share button, section), makes the lettered cover in ChatGPT with the two house prompts, uploads it, and schedules the post for the next open 8:00 AM Eastern slot. Use this skill whenever the user asks to post, publish, queue, schedule or set up a DMF story on Substack, to work through the backlog of unpublished scheduled briefs, or to make, redo or swap a DMF cover image. Trigger on casual phrasings too: \"queue up the next one,\" \"get today's run onto Substack,\" \"schedule it for the next slot,\" \"work backwards through the briefs,\" \"make the cover,\" \"the cover needs its title.\"\n"
---

# DMF Substack Publish

Get one DMF story from the DMF working folder onto dailymicrofiction.com,
formatted the way the published posts are and scheduled into the next open
daily slot. One run handles one story. A backlog means several runs, newest
brief first.

## Position in the pipeline

```
writing-topic-generation -> dmf-story-brief -> dmf-story -> dmf-substack-publish
                                  |                               |
                         DMF_Story_Brief_*.md            Substack draft, cover,
                                                         scheduled 8:00 AM slot
```

The daily brief run saves its draft beside the brief and logs the row as
`drafted`. A `briefed` row (no draft came back) is still normal input, and
step 2 drafts it.
`dmf-story-tracker-update` picks the story up after it publishes, from the
newsletter, so this skill never touches the tracker.

## Style rules

`dmf-story`'s Style Rules section governs the post body and everything this
skill says in conversation.

## Reference files

| Step | Load |
| --- | --- |
| 1 | `references/queue.md` |
| 2 | `dmf-story`'s `SKILL.md` and whatever it routes to |
| 3, 4, 6 | `references/house-style.md` |
| 3 to 7 | `references/editor-mechanics.md` |
| 5 | `references/cover-image.md` |
| 3, 5 | `scripts/build_payloads.py` |

Load `chrome-browser` before the first browser step, as that skill requires.
The browser is Claude in Chrome even when the session's preferred browser is
the built-in pane: the Substack and ChatGPT sign-ins live in the user's Chrome.

## Procedure

Set up a task list with one item per step; the user is often away while this
runs, and the widget is how they see where it stopped.

### 1. Pick the story and the slot

Follow `references/queue.md`, which also holds the working folder's path; in
short: connect the folder if `get_device_info` does not list it. **The queue
is `DMF_Brief_Ledger.md`'s Status column**, not the files on disk. Take the
newest row whose Status is `drafted` or `briefed`, unless the user named one,
apply `queue.md`'s arc rules (an episode's predecessor goes first, and
episodes sit two days apart), and confirm on the Scheduled tab that no queued
post already carries its keyword. A `briefed` row whose brief file is missing is recovered as
`queue.md` describes, or marked `unrecoverable`. Rows with a blank Status
predate the column and are resolved by `queue.md`'s legacy checks only when
nothing newer is waiting. Then open the dashboard's Scheduled tab and the
Published list and take the first day from tomorrow onward with nothing
published or scheduled at 8:00 AM Eastern. Report the row, any rows whose
Status this run wrote, and the slot, before drafting. When no row is
`drafted` or `briefed` and no blank row is left, say so; that is a finished
run, not a failure.

### 2. Draft if needed

If `DMF_Story_<slug>_<YYYYMMDD>.md` sits beside the brief, use it. Otherwise
run `dmf-story` end to end with the brief's Frame block and five sections as
its inputs, so the form and engine carry through:
cast gates, Pre-Draft choices, the draft, the Claudish audit and its gate.
This skill does not shortcut any of it. Save the shipped draft as
`DMF_Story_<slug>_<YYYYMMDD>.md` beside the brief, using the brief's slug and
date, and commit it to the device so the next run can find it. Confirm the
commit with an `ls` of that file through `device_bash`, then set the row's
Status to `drafted`.

Choose the **title** here, from the story, two to four words, in the register
of the published titles (Fifty Feet, Valued at Close, Letters from the Sky).
An arc episode's title follows `references/house-style.md`.
The **keyword** is the brief's topic in title case. `dmf-index-update` reads it
from the subtitle and files it on the Index under that skill's casing rules.

### 3. Build the post

Open `https://www.dailymicrofiction.com/publish/post?type=newsletter` in a new
tab; always the `www` host, since the bare custom domain returns Not Found for
`/publish` paths. Fill title and subtitle by typing. Generate the body payload
with `python scripts/build_payloads.py body <draft.md>` and run it in the page;
it converts quotes to curly, `*italics*` to `<em>`, `[text](url)` to a link,
and pastes one paragraph per block. Verify paragraph count, italic count, link
count and exactly one copy of the opening line before going on; a draft in a
form other than prose keeps its layout lines as plain paragraphs
(`references/house-style.md`, Forms). The only link a
DMF body carries is the credit link on an `[external]` character's first
mention (`references/house-style.md`). `references/editor-mechanics.md` holds the selectors,
the verification snippet and the failure modes.

### 4. Close the post

Ctrl+End, Return, then **More → Divider**, then **Button → Share post**, then one
Backspace to remove the empty paragraph Substack leaves after the button.
Confirm the last three blocks read text, `HR`, `button-wrapper`. Open
**Settings** and set **This post belongs in…** to Daily Micro Fiction with
`form_input` on the combobox; a click on the native select does not register,
and a post with no section cannot be scheduled. Click the **Save** button that
appears under the select, then confirm the select still reads Daily Micro
Fiction.

### 5. Make the cover

Follow `references/cover-image.md`. Open a new ChatGPT chat and send two
turns, each built by `scripts/build_payloads.py`: `painting <draft.md>` (the
house painting sentence plus the full story), then, once that image has
finished, `lettering "<TITLE>"` (the house typography prompt with the post's
title). A story with Claudia in it gets her addendum in turn 1 and an age and
likeness check before turn 2; see "Covers with Claudia" in
`references/cover-image.md`. Read the title off the lettered image letter by letter. Show it
full-window with the `overlay` payload, open Settings → Social preview → Edit
in the post, take a screenshot at scale 1, and upload that screenshot ID to
the dialog's **Upload file** input. Use **Adjust** to fit the focus box inside
the image and move it down so the landscape crop keeps the author line, then
Done, then Save. Remove the overlay and close the ChatGPT tab.

To redo the cover of a post already scheduled, run this step alone against
that post; the editor autosaves into the scheduled version and the schedule
stays put.

### 6. Schedule

**Continue** opens the Publish dialog, whose default button reads **Send to
everyone now**. Never click it. Wait a second after closing Settings and find
Continue by `find`; a click during the panel's close transition does nothing.
Tick **Schedule time to email and publish**, then set the `datetime-local`
field with `form_input` and the value `YYYY-MM-DDT08:00`. Typing the stamp
into the segments is the fallback only; it has produced a year of `0260`.
Zoom on the field and confirm the date, `08:00 AM` and `Time zone: EST` before
clicking the button, which now reads **Send to everyone in N days**. A zone
label other than `EST` (such as `GMT-4:56:02`) means the year is wrong. The
button's label is the last check: `now` or `in a few seconds` means the
schedule did not take.

Scheduling sends the post to every subscriber at the set time. Do it only when
the user's request in this run asks for the post to be queued or scheduled. In
an unattended run with no such instruction, stop after step 5, leave the post
as a draft, and report.

### 7. Verify and report

Load `/publish/posts/scheduled` and confirm the title, the date and the George
P. Burdell byline, and that the Published count did not move. Then set the
row's Status to `scheduled YYYY-MM-DD` (the slot's date), editing only that
cell with the ledger's `mtimeMs` as the commit guard. A post left as a draft
keeps its row at `drafted`. If the post is
missing, read the console for `Error publishing` before retrying; the usual
cause is a missing section. Retry once, then stop and report what the console
said.

Report in this order: the slot, the title and subtitle, the brief it came from,
the `dmf-story` notes and audit line, the cover in one sentence, and anything
left for the user. Close every tab this run opened except the one showing the
scheduled list.

## Invariants

- **One story per run.** A backlog is several runs, newest first.
- **The ledger's Status column is the queue.** A brief file missing from the
  folder is a failed save, never a brief that was not written.
- **Never press Send to everyone now.** The only send this skill makes is a
  scheduled one, after the date, time and button label are verified.
- **A section is set before Continue.** Its absence fails the publish into a
  native alert that blocks the extension.
- **The cover prompts are fixed.** Two turns in one ChatGPT chat, the painting
  sentence plus the full story and then the lettering prompt with only the
  title changed; style drift starts with a helpful adjective. The Claudia
  addendum and its one repair turn are fixed text too. Every cover
  carries its title.
- **The draft passes `dmf-story`'s audit before it reaches the editor**, and is
  saved beside its brief.
- **The website is read only through the dashboard UI.** Substack's internal
  JSON endpoints are off limits even when signed in; the dashboard shows what
  the run needs.
- **This skill writes only the ledger's Status cells** (`drafted`,
  `scheduled YYYY-MM-DD`, `unrecoverable`). The tracker, the slates, the
  forecasts and `DMF_Continuity.md` are read-only here; `dmf-story-brief`
  appends ledger rows, and `dmf-story-tracker-update` writes the tracker and
  `published`.
- **The working folder's path is recorded once**, in `references/queue.md`.

## Version control and maintenance

This skill is versioned. The current version is **v8.0**, recorded on the first
line of `VERSION` in the root directory. The full history lives in
`CHANGELOG.md`, also in the root. On any modification, bump one whole number,
update `VERSION` and this line, and add a `CHANGELOG.md` entry with the
version, the date, what changed and why; a bump with no entry is an incomplete
change. **SKILL.md has a hard ceiling of 250 lines**, and anything past it
moves to a `references/` file. When the editor changes under this skill, record
the new behaviour in `references/editor-mechanics.md` in the same edit as the
procedure change.
