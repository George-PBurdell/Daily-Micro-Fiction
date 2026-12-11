# Verification

Run all of it. Assert rather than eyeball; the failures this catches are quiet
ones.

## Structural assertions

1. Row count equals the old count plus the number of rows added.
2. No values below the new last row.
3. Column A is `1..N` with no gaps and no repeats.
4. Every column B value is a real date, not a string.
5. Column B is monotonically non-increasing from row 5 to the end.
6. The newest and oldest dates are what the update intended.
7. No duplicate value in column L.
8. No duplicate `(date, title)` pair.
9. The profiled count is the old count plus the rows profiled this run.
10. Profiled rows form one contiguous block at the top, if that is the intent.
11. The green fill appears on exactly the profiled rows, and nowhere else.
12. The autofilter ref ends at the new last row.
13. The freeze pane is still `C5`.
14. Column L carries a hyperlink on every data row.
15. Every `Share link` row in column F carries a hyperlink, and no other row
    does.
16. Number formats survived: `yyyy-mm-dd` on B, `#,##0` on G.
17. The count of rows missing a word count is what it was before, plus any new
    row that genuinely has none.

Then check each new row against the email it came from: date, title, topic,
model, word count and link.

## Recalculate the formulas

openpyxl writes formulas without evaluating them, so a broken range looks fine
until the file is opened. Force evaluation:

    soffice --headless --norestore --convert-to xlsx --outdir recalced <file>

Read the converted copy with `data_only=True` and compare every Summary figure
against an independent count in Python over the same rows: entry count, earliest
and most recent date, span, total words, average, median, average under 2,000,
shortest, longest, entries over 2,000, entries under 500, models known, subtitle
count, share-link count, profiled, still to profile, missing a word count.

A figure reading low is a formula range that did not get extended.

## The one check the container cannot do

Confirming a publication date against what the site displays needs the browser,
because the site is closed to fetching. When a date is genuinely ambiguous, ask
the user rather than opening Chrome for it; two corroborations are usually
already available in the material, in the run of surrounding dates and in any
story that lists a corpus in publication order.

## Before delivering

Re-stage the workbook from the device and compare its `mtimeMs` against the one
recorded at the start, so an edit made on the user's machine mid-session is not
overwritten. Commit with `expectedMtimeMs` set rather than forcing.
