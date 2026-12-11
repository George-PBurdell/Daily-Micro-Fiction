# Changelog — dmf-substack-publish

Version history for the **dmf-substack-publish** skill.

**Versioning rule:** this skill started at **v1.0**. Each time the skill is
modified, bump the version to the next whole number (v1.0 → v2.0 → v3.0 → …),
update `VERSION` in the root directory, and add a new entry at the top of the
history below. Every entry must record the version, the date, **what changed**,
and **the reason for the change**.

**File locations:** `VERSION` and `CHANGELOG.md` both live in the skill's root
directory, alongside `SKILL.md`.

---

## v8.0 — 2026-12-02

**What changed:** two pointers to the Index moved to `dmf-index-update`,
released with it (v2.0). No behaviour of this skill changed.

1. **`SKILL.md`, step 2:** the keyword stays the brief's topic in title case;
   the line now says `dmf-index-update` reads it from the subtitle and files
   it on the Index under that skill's casing rules. It used to say the keyword
   appears on the Index exactly as typed, which the page's lowercase
   common-noun lines contradict.
2. **`references/house-style.md`, Subtitle row:** the reader of the text
   before ` | ` is now `dmf-index-update`, pointing to its
   `references/index-format.md`. It used to name the weekly Index task, the
   Claude Duet routine that only proposes entries.

**Why:** the Project's change-impact checklist sends any change to who reads
the subtitle through this skill's `house-style.md`, and a new skill that owns
the Index's casing made both lines wrong. Releasing them together keeps one
home for the Index's rules.

## v7.0 — 2026-11-24

**What changed:** the queue keeps automated arc episodes in order, and the post
body carries the new story forms. Released with writing-topic-generation v3.0,
dmf-story-brief v6.0, dmf-story v15.0 and dmf-story-tracker-update v5.0.

1. **`references/queue.md`:** the ledger's two tables named (`Runs (v3–v5,
   frozen)` and `Runs (v6)`); Brief and Status stay at awk `$9` and `$10` in
   both, so the queue commands work on both; the listing command adds `$8`,
   read as the Arc column only when it matches `R<n>-<n>/<n>`. Three arc rules:
   an episode's predecessor goes first (an `unrecoverable` predecessor sends
   the run outside the arc and flags it), earlier episodes take earlier slots
   in a multi-story run, and episodes of one arc sit at least two days apart.
   The working folder now lists the slates and `DMF_Continuity.md`, and the
   folder note names both Harold tasks since the monthly ones merged.
2. **`references/house-style.md`:** a Forms note (layout lines from
   `dmf-story`'s `forms.md` are plain paragraphs and count in the check);
   arc episodes take their own titles with no shared marker; no spark credit
   on the post (the editor's decision, 24 Nov 2026).
3. **SKILL.md:** step 1 applies the arc rules; step 2 passes the Frame block
   when it drafts a `briefed` row; step 3 notes form layouts; the slates and
   the continuity file are read-only here.

**Why:** the freshness rework adds multi-story arcs, which the newest-first
queue would publish backwards, and forms whose layouts the body has to carry.

**Unchanged on purpose:** `scripts/build_payloads.py` (every form renders
through it as plain paragraphs; verified with one fixture per layout), the
cover prompts, the slot, the Status values this skill writes.

---

## v6.0 — 2026-11-22

**What changed:**

1. **The ledger's Status column is the queue.** Step 1 takes the newest
   `DMF_Brief_Ledger.md` row whose Status is `drafted` or `briefed`, with one
   check of the Scheduled tab for a matching keyword. The per-row Gmail search
   for distinctive nouns and the subtitle matching survive only as legacy
   checks for rows logged before the column existed (blank Status), which run
   when nothing newer waits and write their result so no row is checked
   twice.
2. **This skill writes Status cells**: `drafted` after it drafts (step 2),
   `scheduled YYYY-MM-DD` after the verified schedule (step 7), and
   `unrecoverable` when a brief cannot be recovered. It writes nothing else
   in the ledger. The invariant that the ledger was read-only here changed
   to match.
3. **One home for the working-folder path.** `references/queue.md` opens with
   "The DMF working folder": the path, its Windows form and its mount. It is
   the only place a DMF skill records the path; the other skills point here.
4. **The daily brief run now saves its draft** (dmf-story-brief v3.0), so the
   pipeline note no longer says the scheduled path usually stops at the
   brief.
5. **Style rules** are no longer restated; the section points to
   `dmf-story`'s Style Rules.

**Why:** DMF ecosystem simplification of 2026-11-22. Step 1 was rebuilding
queue status from Gmail and the dashboard on every run; the path was
hardcoded in five places in `queue.md` and differed from the tracker skill's.

## v5.0 — 2026-11-20

**What changed:** the body carries one kind of link, and covers with Claudia
get a fixed addendum and a check.

1. **`scripts/build_payloads.py`.** `body` turns `[text](url)` into a link
   before escaping, so the URL survives intact; `painting` and `check` strip
   link markup to its text, and `check` reports `links=`. A draft containing
   `claudia.gallery` gets `CLAUDIA_ADDENDUM` appended to turn 1, and its
   last-phrase count switches to `orange on her`. New mode `claudia-fix` emits
   the one repair turn. A draft with no links produces the same `body` and
   `painting` payloads as v4.0, byte for byte. **Reason:** `dmf-story` v11.0
   writes a credit link on the first mention of Claudia, anabology's open
   character, and the editor asked for that credit as a quiet hyperlink on her
   name.
2. **`references/house-style.md`.** Body rule: no links, except the credit
   link on an `[external]` character's first mention. **Reason:** the post
   anatomy is the authority for the body, and it had no rule for links.
3. **`references/cover-image.md`.** New "Covers with Claudia": the addendum
   verbatim, a three-point check before turn 2 (adult face, one streak on the
   viewer's left, the clip on the viewer's right), one repair turn, then a new
   chat with "Leave Claudia's face out of the picture." if she still reads
   under 25. **Reason:** the editor chose a Claudia addendum, and her owner's
   terms require an adult, recognizable Claudia in every use.
4. **`references/editor-mechanics.md`.** The paste check counts links, with a
   manual fix if the paste dropped one.
5. **`SKILL.md`.** Steps 3 and 5 mention the link and the addendum; the fixed-
   prompts invariant covers the addendum and its repair turn; version line.

## v4.0 — 2026-11-20

**What changed:** the backlog is now the ledger, not the folder.

1. **Step 1 reads `DMF_Brief_Ledger.md` in full and walks its rows.** Each row
   is marked file-present or file-missing, and the published and scheduled
   checks run on every row from its topic and thesis, before any file is
   needed. (`SKILL.md` step 1 and Invariants, `references/queue.md` "The
   ledger is the backlog".)
2. **Recovering a missing brief.** A row that is unpublished, unqueued and
   missing its file gets its brief from the "Daily Story Brief" scheduled run
   that wrote it, in the desktop app's Scheduled history on Harold. Past-chat
   search, the recent-chats list and the scheduled-task listing tool were
   tested and cannot read those runs. Computer use is named as the route to
   try and marked untested. A brief is never rebuilt from its thesis line.
   (`references/queue.md` "Recovering a missing brief".)
3. **The `(automated)` subtitle tag is the matching signal** for a brief's
   published story; untagged newsletters with the same keyword were unrelated
   in every case checked.
4. **One Gmail search in summary view** pulls every newsletter's title and
   keyword since the oldest row, so matching happens against a list.
5. **An all-accounted-for backlog is a finished run** that reports the
   unrecoverable rows, not a failure.

**Why:** the v3.0 run on 20 Nov scanned `DMF_Story_Brief_*.md`, found three
briefs, matched all three to scheduled posts and stopped with nothing to
queue. The ledger held 57 rows. Six had published (The Department of Frontier
Pacing, Provenance, Seventy Percent, Off the Wall, Intervention, Cold
Premium), three were scheduled, and 48 had neither a file nor a post. The
ledger's own tally line still read "Nine runs" from its September seeding,
which hid the count from a reader of the tail. v3.0 already warned that a
missing draft proves nothing; the same was true one step earlier, for the
brief itself.

---

## v3.0 — 2026-11-20

**What changed:** fixes from the first full v2.0 run (Two Generations Behind,
queued for 23 Nov), covering the schedule field, the section save, dialog
timing, queue matching and folder access.

1. **The schedule date is set with `form_input`.** Typing `112320260800A` into
   the segments produced `12/31/0260 08:00 AM`, with the zone label reading
   `GMT-4:56:02` and the button reading "Send to everyone in a few seconds".
   `form_input` with `2026-11-23T08:00` set it correctly at once. Typing is now
   the fallback, and the zone label reading exactly `EST` is a required check,
   since it is the clearest sign of a bad year. (`SKILL.md` step 6,
   `references/editor-mechanics.md`.)
2. **Section Save.** After `form_input` sets the section, a Save / Cancel pair
   appears under the select. The procedure now clicks Save and re-checks.
   (`SKILL.md` step 4, `references/editor-mechanics.md`.)
3. **Continue timing.** A position click on Continue right after closing
   Settings was swallowed by the close transition. Wait a second and use
   `find`. (`SKILL.md` step 6, `references/editor-mechanics.md`.)
4. **Scheduled posts are matched to briefs by subtitle keyword**, then
   confirmed by the opening paragraph; titles rarely echo the brief.
   (`references/queue.md`, `SKILL.md` step 1.)
5. **A missing draft proves nothing.** Both newer briefs had no draft on disk
   and were already scheduled. Both checks run on every brief, and step 2 now
   confirms the draft's commit with an `ls`. (`references/queue.md`,
   `SKILL.md` steps 1 and 2.)
6. **Folder access.** The Projects folder was not connected; queue.md now
   opens with `get_device_info` and a single request for that exact path.
7. **Browser choice.** `SKILL.md` states that the skill uses Claude in Chrome
   even when the session's preferred browser is the built-in pane, because
   the sign-ins live in Chrome.

**Why:** each item caused a retry, a near-miss or a manual workaround during
the v2.0 run; the date-field failure would have scheduled nothing, or the
wrong date, without the zoom check.

---

## v2.0 — 2026-11-20

**What changed:** the cover moved from Gemini to ChatGPT and gained its title.

1. **ChatGPT, two turns, in one chat.** A review of the chats behind the
   published covers found the lettering in ChatGPT: "Abstract painting
   generation" (Letters from the Sky) and "Write Dart Monkey Story" (CHIMP)
   each send the painting sentence, then a fixed typography prompt naming the
   title, in the same chat. The Gemini chats carry the painting prompt alone.
   v1.0 had read the Gemini chats as the source and had stated that lettering
   happened outside the chats, so the first two covers it made, Fifty Feet and
   Valued at Close, shipped without titles. Both were redone in ChatGPT and
   swapped into their scheduled posts on 20 Nov.
2. **`references/cover-image.md` rewritten** around the two turns, with both
   prompts verbatim, the composer selector (`[contenteditable="true"].ProseMirror`,
   since the `#prompt-textarea` id is gone), the finished-image check, a
   letter-by-letter title check with one correction turn, and the crop fix for
   ChatGPT's 1.78:1 images: fit the box inside the image, then move it down
   so the 1.91:1 landscape crop keeps the author line.
3. **Replacing a cover on a scheduled post** is documented in
   `references/cover-image.md` and `references/editor-mechanics.md`: the
   editor autosaves into the scheduled version and the schedule line in the
   header confirms it held. Step 5 of `SKILL.md` can run alone for this.
4. **`scripts/build_payloads.py`** dropped the `gemini` mode for `painting` and
   `lettering`, which emit the ChatGPT paste calls and their phrase counts.
   The lettering prompt lives in the script and in `cover-image.md`; the two
   are changed together.
5. **Screenshot at scale 1.** A scaled screenshot uploads at its scaled size;
   the capture step now says so.

---

## v1.0 — 2026-11-20

**What changed:** initial release, extracted from the 20 November 2026 session
that queued "Fifty Feet" (leaf blowers, 21 Nov) and "Valued at Close"
(effective altruism, 22 Nov).

1. **Closed the last gap in the automated path.** `dmf-story-brief` hands off to
   `dmf-story`, but the 20 Nov 06:30 scheduled run stopped after writing the
   brief, leaving a brief on disk and no story anywhere. Step 2 now detects a
   brief with no draft and runs `dmf-story` before building the post.
2. **Wrote down the house post anatomy** in `references/house-style.md`, read off
   published posts (CHIMP, 19 Nov): `Keyword | Model` subtitle with the
   `(automated)` tag, a body with no header or sign-off, curly quotes, a plain
   divider and a "Share post" button as the last two blocks, the Daily Micro
   Fiction section, audience Everyone, and an 8:00 AM Eastern daily slot.
3. **Wrote down the cover formula** in `references/cover-image.md`, recovered
   from the Gemini chats behind the 19 and 20 Nov covers. It is one fixed
   prompt plus the full story, sent to Gemini, and the result is captured by
   screenshot and uploaded to the social preview, where Substack's crop
   adjuster trims the black side bars.
4. **Recorded every editor failure the session hit** in
   `references/editor-mechanics.md`: the custom-domain `/publish` 404, the
   publish request that fails silently into a native "Please choose a section"
   alert, the native select that ignores clicks, Gemini's TrustedHTML block on
   `innerHTML`, a doubled prompt from a paste event that registered late, the
   hidden thumbnail input that never reaches the social preview, and the
   default "Send to everyone now" button sitting where the schedule button
   later appears.
5. **Added `scripts/build_payloads.py`**, which turns a story `.md` into the three
   JavaScript payloads the session wrote by hand: the Substack body paste, the
   Gemini prompt insertion, and the full-window capture overlay.
6. **Made the backlog order explicit** in `references/queue.md`: work backwards
   from the newest unpublished brief, confirm against the newsletter in Gmail,
   and take the first 8:00 AM slot with nothing published or scheduled.
