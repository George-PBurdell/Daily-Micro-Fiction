"""Rebuild DMF_Story_Tracker.xlsx with new rows merged in.

Rewrites the whole data block rather than inserting rows. openpyxl's
insert_rows shifts values while leaving hyperlink anchors, row heights and the
autofilter behind, and never touches the Summary formulas; a previous update
did exactly that and stranded ten hyperlinks 28 rows from their own rows.

Usage:
    python rebuild_tracker.py SOURCE.xlsx OUTPUT.xlsx NEWROWS.json

NEWROWS.json is a list of objects:
    {"date": "2026-08-22", "title": "...", "topic": "...", "model": "...",
     "model_source": "Subtitle", "word_count": 1073,
     "characters": "...", "pov": "...", "setting": "...", "notes": "...",
     "link": "https://www.dailymicrofiction.com/p/..."}
The four profile fields may be empty strings for a metadata-only row.
"""

import datetime
import json
import re
import sys
from copy import copy

import openpyxl

HEADER_ROW = 4
FIRST_DATA_ROW = 5
NCOLS = 12
COL_MODEL_SOURCE = 6
COL_CHARACTERS = 8
COL_LINK = 12
GREEN = "FFC6E0B4"
PROFILED_ROW_HEIGHT = 60.0

FIELDS = ("date", "title", "topic", "model", "model_source", "word_count",
          "characters", "pov", "setting", "notes", "link")


def _last_data_row(ws):
    r = ws.max_row
    while r >= FIRST_DATA_ROW and all(
            ws.cell(row=r, column=c).value in (None, "") for c in range(1, NCOLS + 1)):
        r -= 1
    return r


def read_rows(ws, last):
    rows = []
    for r in range(FIRST_DATA_ROW, last + 1):
        f = ws.cell(row=r, column=COL_MODEL_SOURCE)
        l = ws.cell(row=r, column=COL_LINK)
        rows.append({
            "vals": [ws.cell(row=r, column=c).value for c in range(1, NCOLS + 1)],
            "f_link": f.hyperlink.target if f.hyperlink else None,
            "l_link": l.hyperlink.target if l.hyperlink else None,
            "height": ws.row_dimensions[r].height if r in ws.row_dimensions else None,
        })
    return rows


def reanchor_share_links(rows):
    """Re-pair claude.ai conversation links with the rows whose Model Source
    reads 'Share link'. A no-op once they already line up."""
    targets = [r["f_link"] for r in rows if r["f_link"]]
    share = [r for r in rows if r["vals"][COL_MODEL_SOURCE - 1] == "Share link"]
    if not targets or len(targets) != len(share):
        return 0
    if all(r["f_link"] for r in share):
        return 0
    for r in rows:
        r["f_link"] = None
    for r, t in zip(share, targets):
        r["f_link"] = t
    return len(targets)


def to_row(entry):
    missing = [f for f in FIELDS if f not in entry]
    if missing:
        raise ValueError("new row missing fields: %s" % missing)
    profiled = bool(str(entry["characters"]).strip())
    return {
        "vals": [None,
                 datetime.datetime.strptime(entry["date"], "%Y-%m-%d"),
                 entry["title"], entry["topic"], entry["model"],
                 entry["model_source"], entry["word_count"],
                 entry["characters"] or None, entry["pov"] or None,
                 entry["setting"] or None, entry["notes"] or None,
                 entry["link"]],
        "f_link": None,
        "l_link": entry["link"],
        "height": PROFILED_ROW_HEIGHT if profiled else None,
    }


def _templates(ws, last):
    """A profiled row and a plain row to copy styles from."""
    prof = plain = None
    for r in range(FIRST_DATA_ROW, last + 1):
        filled = ws.cell(row=r, column=COL_CHARACTERS).value not in (None, "")
        if filled and prof is None:
            prof = r
        if not filled and plain is None:
            plain = r
        if prof and plain:
            break
    if prof is None or plain is None:
        raise RuntimeError("need one profiled and one plain row to copy styles from")
    return ({c: copy(ws.cell(row=prof, column=c)._style) for c in range(1, NCOLS + 1)},
            {c: copy(ws.cell(row=plain, column=c)._style) for c in range(1, NCOLS + 1)})


def rebuild(src, out, new_entries):
    wb = openpyxl.load_workbook(src)
    ws = wb["Story Tracker"]
    old_last = _last_data_row(ws)
    rows = read_rows(ws, old_last)
    moved = reanchor_share_links(rows)
    if moved:
        print("re-anchored %d share-link hyperlinks onto their own rows" % moved)

    seen = {r["vals"][COL_LINK - 1] for r in rows}
    for e in new_entries:
        if e["link"] in seen:
            raise ValueError("link already in the tracker: %s" % e["link"])
        rows.append(to_row(e))
        seen.add(e["link"])

    rows.sort(key=lambda x: x["vals"][1], reverse=True)
    new_last = HEADER_ROW + len(rows)
    tpl_prof, tpl_plain = _templates(ws, old_last)

    for r in range(FIRST_DATA_ROW, max(old_last, new_last) + 1):
        for c in range(1, NCOLS + 1):
            cell = ws.cell(row=r, column=c)
            cell.value = None
            cell.hyperlink = None
    ws._hyperlinks = []

    for i, row in enumerate(rows):
        r = FIRST_DATA_ROW + i
        tpl = tpl_prof if row["vals"][COL_CHARACTERS - 1] not in (None, "") else tpl_plain
        for c in range(1, NCOLS + 1):
            cell = ws.cell(row=r, column=c)
            cell._style = copy(tpl[c])
            cell.value = row["vals"][c - 1]
        ws.cell(row=r, column=1).value = i + 1
        if row["f_link"]:
            ws.cell(row=r, column=COL_MODEL_SOURCE).hyperlink = row["f_link"]
        if row["l_link"]:
            ws.cell(row=r, column=COL_LINK).hyperlink = row["l_link"]
        if row["height"] is not None:
            ws.row_dimensions[r].height = row["height"]

    ws.auto_filter.ref = "A%d:L%d" % (HEADER_ROW, new_last)

    n = len(rows)
    n_prof = sum(1 for x in rows if x["vals"][COL_CHARACTERS - 1] not in (None, ""))
    dates = [x["vals"][1] for x in rows]
    fmt = lambda d: "%d %s %d" % (d.day, d.strftime("%b"), d.year)
    ws["A2"] = ("Every story published (%d entries, %s to %s). The %d most recent are "
                "fully profiled; the rest carry index and publication metadata."
                % (n, fmt(min(dates)), fmt(max(dates)), n_prof))

    pat = re.compile(r"\$%d\b" % old_last)
    touched = 0
    for sheet_rows in wb["Summary"].iter_rows():
        for cell in sheet_rows:
            if isinstance(cell.value, str) and ("$%d" % old_last) in cell.value:
                cell.value = pat.sub("$%d" % new_last, cell.value)
                touched += 1
    print("summary formula ranges rewritten: %d" % touched)

    wb.save(out)
    print("rows: %d  profiled: %d  last row: %d  ->  %s" % (n, n_prof, new_last, out))
    print("Read Me and Summary prose cells are NOT rewritten here; update them by hand.")
    return {"rows": n, "profiled": n_prof, "last_row": new_last,
            "summary_formulas": touched, "reanchored": moved}


if __name__ == "__main__":
    if len(sys.argv) != 4:
        print(__doc__)
        raise SystemExit(2)
    with open(sys.argv[3], encoding="utf-8") as fh:
        rebuild(sys.argv[1], sys.argv[2], json.load(fh))
