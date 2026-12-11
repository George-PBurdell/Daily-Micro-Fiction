# Workbook structure

`DMF_Story_Tracker.xlsx`. Three sheets: **Story Tracker**, **Summary**,
**Read Me**. No Excel tables, no conditional formatting, no charts, no pivot
tables, no defined names. An openpyxl round-trip is safe.

## Story Tracker

| Row | Contents |
| --- | --- |
| 1 | Title, `Daily Micro Fiction - Story Tracker` |
| 2 | Blurb carrying the entry count, the date span and the profiled count. **Goes stale on every update.** |
| 3 | Blank |
| 4 | Header, columns A to L |
| 5 onward | Data, one row per story, newest first |

### Columns

| Col | Header | Contents |
| --- | --- | --- |
| A | `#` | Sequence, 1 at the newest. Renumbered on every rebuild. Green fill marks a profiled row |
| B | `Date` | Real date, format `yyyy-mm-dd` |
| C | `Title` | Post title exactly as published, bold |
| D | `Topic` | Tag; semicolons separate multiple |
| E | `Model Used` | Model name verbatim |
| F | `Model Source` | `Subtitle`, `Share link`, or blank. `Share link` rows carry a claude.ai hyperlink on the cell itself |
| G | `Word Count` | Integer, format `#,##0` |
| H | `Characters` | Profile column. Its emptiness decides the green fill |
| I | `POV / Narration` | Profile column |
| J | `Setting` | Profile column |
| K | `Notes` | Profile column |
| L | `Link` | Canonical post URL, hyperlinked, on every row |

### Formatting to preserve

- Freeze pane at `C5`.
- Autofilter `A4:L<last>`. **Extend it.**
- Green fill `FFC6E0B4` on column A of profiled rows.
- Row height 60 for profiled rows, 15 for the rest, with a handful of taller
  rows where long titles wrap. Carry the height with its own data row.
- Header row: Arial 11 bold, white on `FF1F3864`, centered, wrapped.
- Body: Arial 10, thin borders, top-aligned. A, B, E, F and G centered; C, D and
  H through L wrapped and left-aligned. F is Arial 9 italic `FF595959`. L is
  Arial 9 `FF0563C1` underlined.

Rather than reconstructing these, copy the style of an existing profiled row and
an existing plain row and apply whichever matches. `scripts/rebuild_tracker.py`
does this.

## Summary

Every figure is a live formula reading Story Tracker. **All 60 formulas carry a
hard-coded end row** and must be rewritten on every update: the Catalogue block,
the Word count block, the Coverage block, and the 20 tag counts in `C32:C51`
with their shares in `D32:D51`.

Prose cells that go stale: `B5` and `D5` (the catalogue label and its note) and
`D7` (the note about the index lagging).

The tag-count formulas match on whole tags by wrapping both sides in `"; "`, so
a story tagged `cats; foom` counts once under each. A new tag does not appear
here automatically; the list is hand-picked.

## Read Me

Prose, and part of the update. Entries that carry counts, dates or provenance:

| Cell | What goes stale |
| --- | --- |
| `B3` | Describes the layout; says "indexed story" |
| `B5` | Entry count and profiled count |
| `B12` | Where the Topic tag comes from |
| `B15` | Where the word count comes from |
| `A22` / `B22` | Provenance of the entries |
| `B27` | Sources |
| `B16` | The Characters convention. On the first update after v2.0, append: "A character whose canon DMF does not own also names its owner, e.g. Claudia (Claude's performing form; open character by anabology)." |

## Rebuilding

**Never `insert_rows`.** It shifts values while leaving hyperlink anchors, row
heights and the autofilter behind, and it does not touch the Summary formulas.
This is not hypothetical: a previous update inserted 28 rows that way, and the
ten claude.ai conversation hyperlinks stayed anchored 28 rows above the rows
whose Model Source reads `Share link`, sitting on June entries sourced from the
subtitle where a share link means nothing. The values and the anchors had to be
re-paired by hand afterward.

The rebuild:

1. Read rows 5 to the last into memory: twelve values, the column F hyperlink
   target, the column L hyperlink target, the row height.
2. Merge the new rows.
3. Sort by date descending, stable.
4. Clear the old block, values and hyperlinks, out to whichever last row is
   larger.
5. Rewrite from row 5, applying the profiled or plain style template by whether
   column H is populated, renumbering column A, and re-attaching each row's own
   hyperlinks and height.
6. Extend the autofilter.
7. Rewrite every Summary range from the old last row to the new one.
8. Rewrite the A2 blurb and the Read Me cells.

Back the original up under a dated filename before overwriting. There is no
version history in the DMF working folder.
