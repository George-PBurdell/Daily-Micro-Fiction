# Changelog — dmf-story-tracker-update

Version history for the **dmf-story-tracker-update** skill.

**Versioning rule:** this skill started at **v1.0**. Each time the skill is
modified, bump the version to the next whole number (v1.0 → v2.0 → v3.0 → …),
update `VERSION` in the root directory, and add a new entry at the top of the
history below. Every entry must record the version, the date, **what changed**,
and **the reason for the change**.

**File locations:** `VERSION` and `CHANGELOG.md` both live in the skill's root
directory, alongside `SKILL.md`.

---

## v5.0 — 2026-11-24

**What changed:** step 10 finds the Status cell by its header in either ledger
table: `## Runs (v3–v5, frozen)` with nine columns or `## Runs (v6)` with
thirteen. Released with writing-topic-generation v3.0, dmf-story-brief v6.0,
dmf-story v15.0 and dmf-substack-publish v7.0. Supersedes the packaged,
never-installed v4.0, whose roster-heading check it carries.

**Why:** dmf-story-brief v6.0 adds a second ledger table with more columns;
Status stays the ninth column in both, but finding it by header keeps the
write safe if either table changes again.

**Unchanged on purpose:** the one value this skill writes (`published`), the
workbook, the rebuild script and every column's register.

---

## v4.0 — 2026-11-24

**What changed:** `references/profiling-style.md` only. Released with
dmf-story v14.0 and dmf-story-brief v5.0.

1. **Who counts as a roster character** when marking a returning character:
   one with a `###` heading under "The roster" in `dmf-story`'s
   `references/characters.md`, checked against the file rather than memory.
   A character from that file's One-appearance index who appears again is
   also marked returning.
2. "Casting bands" became "casting table" in the Claudia paragraph, since
   dmf-story v14.0 replaced the bands with a flat table.

**Why:** dmf-story v14.0 doubled the roster to fifty characters and flattened
its tiers. Marking returns from memory would miss the twenty-five new
entries, and the returning flag is the signal the next promotion is read
from.

**Unchanged on purpose:** the workbook, the rebuild script, the Summary
formulas, the ledger Status step and every other column's register.

---

## v3.0 — 2026-11-22

**What changed:**

1. **Step 10, Mark the ledger.** After delivering the workbook, set
   `published` on each `DMF_Brief_Ledger.md` row whose Status is
   `scheduled YYYY-MM-DD` when this run pulled an `(automated)` newsletter of
   that date. This skill writes no other ledger value.
2. **File location** fixed. The old line named
   `OneDrive\Projects\Claude Cowork\Projects\`, which disagreed with the
   tasks and `dmf-substack-publish` (DMF Known Issue KI-003). The skill now
   uses the DMF working folder, whose path is recorded only in
   `dmf-substack-publish/references/queue.md`. "Projects folder" wording in
   step 9 and `workbook-structure.md` changed to match.
3. **Derived-content invariant** narrowed: `dmf-story` retired
   `story-index.md` in v12.0, and `casting-priority.md` is regenerated
   quarterly as a `dmf-story` release, not by this skill.
4. **Style rules** are no longer restated in SKILL.md or
   `profiling-style.md`; both point to `dmf-story`'s Style Rules.

**Why:** DMF ecosystem simplification of 2026-11-22: the ledger became the
publishing queue, the folder path got one home, and the house prose rules
got one copy.

## v2.0 — 2026-11-20

**What changed:** a Characters convention for `[external]` roster characters.

1. **`references/profiling-style.md`.** An external character's entry names
   its owner, with Claudia as the worked example; Claudia is recorded as
   Claudia even when the story shows Claude switching into her, and a story
   showing only the blue silhouette is Claude's. **Reason:** `dmf-story` v11.0
   added Claudia, anabology's open character, as Claude's performing form, and
   its casting bands count her appearances apart from Claude's by reading this
   column.
2. **`references/workbook-structure.md`.** The Read Me table gains `B16`, the
   Characters row, with the sentence to append on the next update. **Reason:**
   the Read Me documents the column's conventions and would otherwise go stale.
3. **No change to `scripts/wordcount.py`.** Claudia's credit link appears in the
   plaintext newsletter as a bracketed URL, which `_STRIP_INLINE` already
   removes; tested on a sample line, the count matched the unlinked text (11 and 11).

## v1.0 — 2026-08-24

**What changed:** initial release, extracted from the 24 August 2026 session
that carried the tracker from 31 July to 22 August 2026.

1. **Source of record moved off the website.** `references/sources.md` records
   that dailymicrofiction.com now disallows automated fetching in robots.txt,
   which blocks the index page, the archive and the Substack JSON API alike,
   and that scripted HTTP is not an alternative. The publication's own
   newsletter carries the title, the subtitle in `Topic | Model` form, the
   canonical URL and the full story text, which covers all twelve columns.
2. **Word-count rule recovered and written down.** `references/word-count.md`
   and `scripts/wordcount.py` hold the tokenizer that reproduces the archive's
   own figure: split on whitespace, hyphens, en and em dashes and colons, then
   drop tokens carrying no alphanumeric character. It reproduced six known
   entries exactly. The calibration is written into the procedure as a gate
   rather than a suggestion.
3. **`insert_rows` banned, with the incident recorded.** A previous update
   inserted 28 rows with a tool that shifted values and left hyperlink anchors
   behind, stranding ten claude.ai share links 28 rows above the rows whose
   Model Source reads "Share link." `scripts/rebuild_tracker.py` rewrites the
   whole data block instead, and carries every hyperlink, row height and style
   with its own row.
4. **Green fill made derived rather than maintained.** Column A's fill is
   applied at write time wherever Characters is non-empty, so the profiled
   marker cannot drift from the profiled rows.
5. **Summary formula ranges made part of the procedure.** All 60 hard-coded
   ranges, including the 20 tag counts, end at the last data row and are
   rewritten on every update.
6. **Prose cells listed as update targets.** The Story Tracker A2 blurb and six
   Read Me entries carry counts, dates and provenance that go stale with no
   visible error.
7. **Verification made a numbered list rather than a habit.**
   `references/verification.md` holds seventeen structural assertions plus the
   LibreOffice recalculation that forces the Summary formulas to evaluate so
   their values can be checked against an independent count.
8. **Profiling register documented.** `references/profiling-style.md` fixes the
   house form of the four profile columns against rows already in the sheet, so
   new rows read like the ones above them.

**Reason:** the update had been running as a one-off each time, and the two
things most likely to go wrong were invisible. A word count taken loosely looks
right and is not comparable to the 542 rows above it, and a formula range left
at the old last row makes the Summary sheet quietly under-report rather than
error. Both had already happened once. Writing the calibration and the range
rewrite into the procedure, and rebuilding the block instead of inserting into
it, removes the class of failure that produced the stranded hyperlinks.
