# Changelog — dmf-index-update

Version history for the **dmf-index-update** skill.

**Versioning rule:** this skill started at **v1.0**. Each time the skill is
modified, bump the version to the next whole number (v1.0 → v2.0 → v3.0 → …),
update `VERSION` in the root directory, and add a new entry at the top of the
history below. Every entry must record the version, the date, **what changed**,
and **the reason for the change**.

**File locations:** `VERSION` and `CHANGELOG.md` both live in the skill's root
directory, alongside `SKILL.md`.

---

## v3.0 — 2026-12-02

**What changed:** the fixes from the first real run (KI-028), and a stage mode
for runs with nobody present. Released alone; no other skill changes.

1. **Results in parts.** Every payload keeps its full result in the page as
   `window.__dmfIdx` (ASCII JSON) and returns it whole only when it is 900
   characters or less; a longer one returns a `stored` notice with its length,
   part count, hash and a short summary. New `js read --part K` returns one
   part; new `index_tool.py join` rebuilds the JSON and checks its length and
   FNV hash. `references/editor-mechanics.md` gains Reading results.
2. **ASCII payloads and source.** Payload output escapes everything past ASCII
   (`\uXXXX`), so it pastes unchanged; the script's own source carries no
   literal invisible characters any more.
3. **Smaller reads.** Window entries come back as `[keyword, date, slug,
   letter]` and digests as `"hash/lines"`; `plan` still reads v2.0 files.
4. **Near-duplicate keywords.** The dry run stops a new line whose keyword
   matches an existing line in its block once spaces and punctuation go, once
   a plural ending is dropped, or by one being the other plus words. The user
   files it on that line (`display`) or confirms a new one (`"newline": true`,
   passed through `normalize`, `plan` and the payload).
   `references/index-format.md` gains Near-duplicate keywords.
5. **Runs with nobody present.** A new SKILL.md section: such a run is a stage
   run that leaves out every story needing an answer (`check` rows,
   near-duplicates, doubtful casing), inserts the rest, reports what it left
   out and never presses Update. The "Run by hand" invariant becomes
   "Publishing needs a person".
6. **Editor notes corrected.** The header shows a greyed **Continue** while
   the draft matches the live page and **Update** once it differs; **Update
   now** lands the tab on the public `/p/index`, where `js verify` runs.
7. **Procedure.** Step 4 sets `display` on every `add` row before the dry run
   (one dry run where v2.0 needed two) and lists how to answer each dry-run
   error; step 6 reads the apply summary first.

**Why:** On the first run (2 Dec 2026) every read and the dry run came back cut
at about 1,000 characters; the run kept results in the page and read them in
slices by hand. The payloads printed a curly apostrophe and two invisible
spaces that had to be escaped before pasting. Charlie had to spot two
near-duplicate keywords himself, and two editor notes were wrong. A stage mode
for unattended runs prepares for automation, which Charlie has put on hold.

**Tested on:** the mock Index with a stand-in for `javascript_tool` that cuts
results at 1,000 characters. A full cycle stopped two near-duplicates
(`datacenters`, `fertility`), took both answers, inserted eight entries
including a curly-apostrophe keyword, joined a three-part apply result,
verified with `matchesDraft`, and a fresh audit found nothing to add. A
155-entry read came back in eight parts and joined; a corrupted part failed
the hash; exclusions, undo, an unpublished draft edit, a missing undo command,
a payload on the wrong page and a read before any payload behaved as written.
`plan` re-run on the 2 Dec v2.0 files gave the same buckets. Eastern time
matched `zoneinfo` on 412,230 timestamps. Not yet run against the real editor.

## v2.0 — 2026-12-02

**What changed:** the skill runs by hand through Claude in Chrome, like
`dmf-substack-publish`, and audits a whole window of newsletters against the
page before it edits, so gaps are filled along with new stories. Released
with `dmf-substack-publish` v8.0. v1.0 was packaged on 30 Nov 2026 and never
installed.

1. **Manual runs.** `references/scheduled-task.md` removed. Modes are now
   **audit** (list what is missing, change nothing), **stage** (insert into
   the draft) and **update** (the default: insert, then publish after the
   user's yes, with no question only when the request itself said to
   publish). Every run shows the user the audit before the draft changes.
2. **Gap-aware window.** `index_tool.py since` sets the window: the first day
   of the previous month by default, a day the user names, or the live page's
   newest date when the page is further behind than that. Every missing story
   in the window is added, `new` or `gap`; the `gap` bucket and `--backfill`
   are gone. A missing story whose date the page already carries under
   another keyword or link becomes a `check` row for the user
   (`plan --include`).
3. **Gmail step.** The search results now carry only thread ids, so step 2
   reads each thread with `get_thread`, `MINIMAL` (date and preheader), and
   reads plaintext bodies only for stories the plan still needs a link for.
   `normalize` skips exact second copies, flags the same story on two dates or
   one link on two messages as `duplicate`, accepts epoch-millisecond dates,
   and strips soft hyphens from the preheader padding.
4. **Draft comparison.** The link count is replaced by per-letter digests of
   each block with the window's own dates taken out. `plan` lists any
   `draft_diff`; `js block` shows that block on both pages; publishing such a
   draft needs the user's yes to those lines. `js verify` also confirms the
   published page matches the draft (`matchesDraft`).
5. **Fixes in the payloads and the plan.** Flagged stories no longer block
   publishing. Exclusions live in `plan --exclude`, so `js verify` no longer
   reports excluded stories as missing. `js apply` refuses a story listed
   twice, adds a new last line after a block's closing line break without
   leaving a blank line, checks that nothing outside the window's entries
   changed (`untouched`), and takes link attributes from a date link. The
   payloads choose the editor with the largest document on the page. `js undo`
   calls the editor's own undo command. `js editor` names the cause when the
   first block is not A.
6. **Style.** Rewrote constructions the house prose rules bar, in `SKILL.md`
   and both references.

**Why:** Charlie asked for a hand-run skill that drives Claude in Chrome the
way the publish skill does, and that checks which stories the Index needs
before populating it, because November has gaps. A review of v1.0 on 1 Dec
2026 found that its Gmail step relied on search previews that no longer carry
dates or preheaders, that its link count missed text edits in the draft, that
its 28-day window stopped reporting gaps after four weeks, that any flagged
story blocked publishing, and that a duplicate newsletter or an excluded story
produced a doubled date or a false miss. Each is fixed above.

**Tested on:** the same mock Index (jsdom, ProseMirror with history, 23
letter blocks, a decoy editor), with a November of 22 newsletter messages: four gaps,
seven new stories, one story filed under another keyword (found live by
link), one date already on the page under another link (`check`), a
multi-tag story, a test send, an exact second copy and an October story
outside the window. All eleven additions landed where `index-format.md` puts
them, including a mid-line gap date and a new last line in a block with a
closing break; `untouched` held; a second apply refused every story; `js
undo` restored the draft exactly; an unpublished edit in the A block was
caught as `draft_diff` and shown by `js block`; an excluded story passed
verify; after publishing, `js verify` passed with `matchesDraft`, and a fresh
audit found nothing to add. The Eastern-time conversion matched `zoneinfo`
on 412,230 timestamps from 2007 to 2035. Not yet run against the real editor.

## v1.0 — 2026-11-30

**What changed:** first release.

1. **SKILL.md:** a seven-step procedure (gather newsletters, read the live
   page, read the editor, plan, insert, publish, report) with two modes:
   **stage** (default; entries go into the editor's autosaved draft) and
   **publish** (Update → Update now with no email, then a check of the live
   page). Invariants: the newsletter is the source, no `/api/v1` calls, no
   sign-in or robot check, insert only, idempotent, publish only when the
   draft holds nothing but this skill's entries.
2. **`scripts/index_tool.py`:** `normalize` (newsletter previews to stories
   with Eastern dates and validated URLs, flags multi-tag, no-letter, bad-url
   and near-midnight), `plan` (live / staged / add / needs_url / gap / errors,
   plus a count of draft links the skill cannot account for), and the page
   payloads `js live`, `js editor`, `js apply` (one tiptap transaction,
   all-or-nothing, `--dry-run`, `--exclude`) and `js verify`. Standard library
   only, with US Eastern time computed by hand so it runs on Windows Python
   without a tz database.
3. **`references/index-format.md`:** the page's anatomy, date and keyword
   rules, casing for new lines, sort order, known irregularities and gaps.
4. **`references/editor-mechanics.md`:** URLs, the editor's tiptap handle,
   the [BLOCKED] URL quirk, the Publish dialog checks, failure modes.
5. **`references/scheduled-task.md`:** settings and the two prompts for a
   weekly Cowork scheduled task on Harold, and how it sits beside the Claude
   Duet routine.

**Why:** the Claude Duet routine could propose entries but could not edit the
page, because the edit needs the Chrome session on Harold that is signed in to
Substack (it stalled that way on 29 Nov 2026). A skill run by a desktop
scheduled task on Harold has that session. Inserting through the editor's own
transaction, in place of typing and the link dialog, makes a week's entries
one undoable step and keeps the run short enough to finish unattended.

**Tested on:** a mock Index (jsdom with ProseMirror, 23 letter paragraphs)
seeded with the 29 Nov 2026 plan: AI economy, leaf blowers, reports,
Taiwan, Thanksgiving and memory pruning landed where that plan put them; a
second apply refused every story as already linked; verify passed on the
rendered page; errors, exclusions, mid-line and end-of-line dates and a
new last line in a block behaved as written. Not yet run against the real
editor.
