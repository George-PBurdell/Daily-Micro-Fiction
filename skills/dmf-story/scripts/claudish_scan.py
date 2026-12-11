#!/usr/bin/env python3
"""Claudish tic scanner, shared by the Prometheus and dmf-story skills.

Canonical copy: prometheus/scripts/claudish_scan.py. dmf-story ships a
byte-identical copy at dmf-story/scripts/claudish_scan.py; each skill's
maintenance file records the SHA-256 both copies must share. Edit the
canonical copy, run --selftest, then copy it over and update both checksums.

Mechanical pass of the Claudish audit, at chapter scale (Phase 2, Step 4) and
book scale (Phase 3, the Claudish Tic Sweep). This file holds the audit's regex
patterns and thresholds-as-code. The catalog, exemptions, scoring anchors and
revision target live in references/phase-2-manuscript/claudish-tics.md; the
book-scale workflow lives in references/phase-3-editing/claudish-sweep.md.

Every hit is a CANDIDATE. Confirm it in context before it counts. The
per-category "scan estimate" is built from candidates and is a starting point
for judgment, not a verdict: false positives can push it up, and judgment-only
tics the scanner cannot see can push the real score higher.

Run it from the working directory with the script's absolute path, so
relative input and output paths resolve where the files are:
    python3 /path/to/prometheus/scripts/claudish_scan.py --file ch07-draft.md

Inputs (one of):
    --manuscript FILE.docx   the cumulative manuscript; chapters split on headings
    --file FILE.md|.txt      a chapter draft (or several, split on "Chapter N" lines)
    --text "..."             inline text
    --selftest               run the fixed pattern cases and exit (after editing patterns)

Common options:
    --out report.md          write the markdown report (default: stdout)
    --json data.json         also write full machine-readable results
    --baseline old.json      compare against an earlier --json run (Phase 3 re-scan)
    --bible FILE.docx|.md    names the bible already uses are marked, not scored
    --chapters 3,5-7         restrict to these chapters (numbers as they appear in order)
    --ignore "Name,Place Name"  words or multi-word names to exclude from the
                             repeated-phrase and crutch-word lists
    --names "Kira,Dax"       extra default names to flag (added to the built-in list)
    --roster FILE.md         a DMF-format roster (dmf-story/references/characters.md):
                             active roster names are marked, not scored, and names
                             under "### <Name> [retired]" are always scored
    --chapter-pattern RX     regex for chapter heading lines, if the book does not
                             use "Chapter N" (e.g. "^(Prologue|Part \\w+|\\d+)$")
    --scene-break TEXT       the bible's scene-break marker, if not a standard one
    --allow-em-dash          the bible permits em dashes (B1 not reported)
    --max-hits N             candidate hits shown per tic per chapter (default 5)

Examples:
    python3 SKILL_DIR/scripts/claudish_scan.py --file draft.md --roster SKILL_DIR/references/characters.md
    python3 SKILL_DIR/scripts/claudish_scan.py --file ch07-draft.md --bible book-story-bible.docx
    python3 SKILL_DIR/scripts/claudish_scan.py --manuscript book-manuscript.docx \\
        --bible book-story-bible.docx --out sweep.md --json sweep-before.json
    python3 SKILL_DIR/scripts/claudish_scan.py --manuscript book-manuscript.docx \\
        --baseline sweep-before.json --out rescan.md --json sweep-after.json
"""
import argparse
import json
import re
import signal
import statistics
import sys
import zipfile
from collections import Counter, defaultdict
from pathlib import Path
from xml.etree import ElementTree as ET

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"

# ---------------------------------------------------------------------------
# Pattern table. Threshold units:
#   ("k", x)      more than x per 1,000 words in the chapter
#   ("ch", n)     more than n in the chapter
#   ("scene", n)  more than n in any single scene
#   ("any", 0)    one confirmed instance counts
# scope: "all", "narration" (outside quotation marks) or "dialogue"
# rule:  "default" (a prose-style-guide house default), "checkpoint" (a
#        style-checkpoint limit), or "" (audit only)
# reliable: True when a regex hit is almost always a real instance (used to
#        decide whether a single hit may raise the scan estimate to 2)
# ---------------------------------------------------------------------------
P = {}


def pat(tid, cat, label, rx, unit, val, scope="all", rule="", wl="", ci=True, reliable=False):
    flags = re.M | (re.I if ci else 0)
    P[tid] = dict(cat=cat, label=label, rx=re.compile(rx, flags), unit=unit, val=val,
                  scope=scope, rule=rule, wl=wl, reliable=reliable)


APOS = "['’]"
NEG = (r"(?:wasn" + APOS + r"t|isn" + APOS + r"t|was not|is not|weren" + APOS + r"t|aren" + APOS +
       r"t|were not|are not)")

pat("A1", "A", "Sincerity intensifiers", r"\b(genuinely|honestly|truly|deeply)\b", "k", 1)
pat("A2", "A", "'Something like' / 'almost like' hedging",
    r"\b(something like|almost like)\b", "any", 0, rule="checkpoint",
    wl="\"Something like\" and \"almost like\" hedging")
pat("A3", "A", "Other hedges", r"\b(a kind of|a sort of|what might have been|almost)\b", "k", 2)
pat("A4", "A", "Stock literary vocabulary",
    r"\b(testament|tapestry|liminal|palpable|thrum\w*|hum(s|med|ming)?|ozone|the weight of)\b",
    "k", 1, wl="Fluorescent lights humming")
pat("A5", "A", "Precision vocabulary",
    r"\b(precise(ly)?|exactly|specific|careful(ly)?|deliberate(ly)?)\b", "k", 2)
pat("A6", "A", "Softness words", r"\b(quietly|softly|gently|small (smile|mercy|thing))\b", "k", 2)
pat("A7", "A", "Process verbs",
    r"\b(catalog(u)?ed|filed|registered|noted|logged)\b", "k", 2, scope="narration",
    rule="checkpoint", wl="Overworked process verbs")
pat("A8", "A", "'Particular' as default", r"\bparticular\b", "scene", 1, rule="checkpoint",
    wl="\"Particular\" as adjectival default")
pat("A9", "A", "'As if' / 'as though' constructions", r"\bas (if|though)\b", "k", 3,
    scope="narration", wl="Overuse of \"as if\" constructions")
pat("B1", "B", "Em dash", r"—|(?<!-)--(?!-)", "any", 0, rule="default", reliable=True)
# B2 includes the "Not X, not Y. Z." definition triad (formerly B3, now merged).
pat("B2", "B", "Negative parallelism (incl. 'Not X, not Y. Z.')",
    r"\bnot (just |only |merely )?[^.;!?]{1,40}, but\b"
    r"|\b(?P<subj>it|that|this|he|she|they|i|we)\s+" + NEG + r"\b[^.!?]{1,60}[.!?][”\"]?\s+(?P=subj)\s+(was|is|were|are|am)\b"
    r"|\b" + NEG + r"\b[^.!?]{1,40}[.!?][”\"]?\s+It\s+(was|is)\b"
    r"|\bnot [^.;,!?]{1,40}; (rather|instead)\b|\bless about\b[^.!?]{1,60}\bthan\b"
    r"|(^|[.!?][”\"]?\s+)Not [^.!?]{1,60}(,| or) (not )?[^.!?]{1,60}[.!?][”\"]?\s+(A|An|The)\s"
    # From dmf-story v10.0: "not X; Y" with any continuation.
    r"|\bnot [^.;,!?]{1,40}; \w"
    # From dmf-story v10.0: a negated copula, contracted or not, then it/that/this
    # plus a copula across a period, semicolon, comma or dash: "isn't X — it's Y",
    # "It's not X. It's Y.", "That isn't X, it's Y". The second subject is held to
    # it/that/this so "He wasn't hungry. She was tired." stays clear.
    r"|(?:\b(?:is|was|are|were|am)\s+not\b|\b(?:isn|wasn|aren|weren)" + APOS + r"t\b"
    r"|\b\w+" + APOS + r"(?:s|re|m)\s+not\b)[^.!?;,—\n]{1,60}(?:[.!?;,]|\s*(?:—|--))[”\"]?\s*"
    r"(?:it|that|this)(?:" + APOS + r"s|\s+(?:is|was|are|were))\b"
    # From dmf-story v10.0: trailing contrast, "X, not Y.", four idioms excluded.
    r"|,\s+not\s+(?!to mention\b|that\b|least\b|unlike\b)"
    r"(?:a|an|the|just|only|merely|some)?\s*\w[^.!?,;\n]{0,30}[.!?]",
    "any", 0, rule="default")
pat("B8", "B", "Emphatic fragment",
    r"(^|[.!?][”\"]?\s+)(Just|Only|Every|And yet|Still|Always|Never)[^.!?\n]{0,20}[.!?]", "k", 2)
pat("B10", "B", "'The kind of X that' / 'the way X did Y'",
    r"\b[Tt]he (kind|sort) of \w+ that\b"
    r"|\b[Tt]he way (s?he|they|it|[A-Z][a-z]+) (?!(?:was|is|has|does|says|seems|goes|gets)\b)[a-z]+(ed|s)\b",
    "scene", 1, rule="checkpoint", wl="\"The way X did Y\" as default comparison", ci=False)
pat("B11", "B", "Triadic reinforcement / stacked copula",
    r"\b(\w+) (was|is) (\w+ ){0,3}(\w+), and (the )?\4 (was|is)\b"
    r"|\bbecause\b[^.!?]{0,80}\b(is|are|was|were|am)\b[^.!?]{0,60}\band\b[^.!?]{0,60}"
    r"\b(is|are|was|were|am)\b", "ch", 2, wl="Triadic reinforcement")
pat("B12", "B", "'X was the Y of Z' tautology", r"\bthe (\w+) was the \1 of\b", "scene", 1,
    rule="checkpoint", wl="The \"X was the Y of Z\" tautology")
pat("C6", "C", "Question answered at once", r"\?[”\"]?\s+(Because|Maybe|Perhaps|Simple)\b", "k", 1)
pat("D4", "D", "Numeric texture",
    r"\b(\w+-\w+|\d+\.\d+|\d+) (seconds|minutes|percent|degrees|meters|hours|milliseconds)\b",
    "k", 2, scope="narration")
pat("E5", "E", "Stock atmospherics",
    r"\bfluorescent\w*|\brecycled air\b|\b(mug|cup) of (coffee|tea)\b|\b(coffee|tea) (had )?gone cold\b"
    r"|\brain (streaked|lashed|drummed)\b", "ch", 1, wl="Atmospheric Tics")
pat("G3", "G", "Stock body beats",
    r"didn" + APOS + r"t know (s?he|they|I|we) (was|were|had been) holding"
    r"|let out a breath|exhaled sharply|jaw (clench|tighten|work)\w*|clench\w* (his|her|their) jaw"
    r"|knuckles (went |turned )?white|despite (him|her|them|my|your)sel(f|ves)"
    r"|something (shifted|broke|loosened)", "any", 0, wl="Body Language Tics")
pat("G3b", "G", "Hands as default body language",
    r"\b(hands?|fingers?|fists?|palms?)\b", "k", 6, scope="narration",
    wl="Hands as default body language")
pat("G6", "G", "Pause-naming", r"\b(a|the) pause\b|\bpaused\b", "ch", 2, rule="checkpoint",
    wl="Naming the length of pauses")
pat("G7", "G", "Weighted silence",
    r"\bsilence (stretched|settled|hung|fell|filled)\b|\bthe silence between\b", "any", 0,
    wl="The weighted silence")
pat("G9", "G", "Adverbial or creative speech tags",
    r"\b(said|says|asked|asks|replied|muttered|whispered|snapped|murmured|answered)"
    r" (?!only\b|finally\b|early\b)\w+ly\b"
    r"|\b(?!only\b|finally\b)\w+ly (said|asked|replied|muttered|whispered)\b", "ch", 1,
    wl="Adverb-heavy emotional description")

pat("G10", "G", "Filler beats (confirm filler use)",
    r"\b(sighed|nodded|shrugged|smiled|laughed nervously|raised an eyebrow)\b", "k", 2,
    wl="Filler beats")

# Metric-derived tics (scored from chapter metrics, not regex).
METRIC_TICS = {
    "C3": dict(cat="C", label="Paragraph-closing zinger (short-final share)", unit="metric",
               threshold="> 40% of paragraphs", rule="", wl=""),
    "D3": dict(cat="D", label="Calcified rhythm (sentence-length CV)", unit="metric",
               threshold="CV < 0.35 (20+ sentences)", rule="", wl="Sentence-Rhythm Calcification"),
}

# Style-guide checks reported for dimension 1 and Pass 5; not part of the index.
STYLE = {
    "S1 filter words": re.compile(r"\b(s?he|they|I|we) (felt|noticed|heard|saw|sensed|watched|realized)\b", re.I),
    "S2 filler verbs": re.compile(r"\b(began|started|seemed|managed) to\b", re.I),
    "S3 straight quotes": re.compile(r"[\"']"),
    "S4 three-period ellipsis": re.compile(r"\.\.\."),
    "S5 memory framing": re.compile(r"\b(he|she|they|I) remembered\b|memory came flooding", re.I),
}

# Names models reach for by default. Kept to distinctive coinages; common real
# names are left out because they fire constantly in ordinary fiction.
DEFAULT_NAMES = ["Elara", "Kael", "Lyra", "Maren", "Voss", "Thorne", "Wren", "Aris", "Sable",
                 "Seraphine", "Silas", "Elowen", "Caelan", "Theron", "Vex", "Zephyr"]

CAT_WEIGHTS = {"A": 10, "B": 20, "C": 20, "D": 10, "E": 10, "F": 15, "G": 15}

STOP = set("""a about above after again against all am an and any are as at be because been before
being below between both but by can could did do does doing down during each few for from further
had has have having he her here hers herself him himself his how i if in into is it its itself just
me more most my myself no nor not now of off on once only or other our ours out over own same she
should so some such than that the their theirs them themselves then there these they this those
through to too under until up very was we were what when where which while who whom why will with
would you your yours yourself one two back like said says into onto upon it's i'm don't didn't
wasn't couldn't wouldn't she'd he'd they'd we'd i'd that's there's what's let's""".split())

SCENE_BREAK_STD = re.compile(r"^\s*(⁂|(\*\s*){3}|#|~|§|\*|(~\s*){3}|◆|◇)\s*$")
NUMWORD = (r"(?:(?:twenty|thirty|forty|fifty|sixty|seventy|eighty|ninety)(?:-\w+)?|one|two|three|four|"
           r"five|six|seven|eight|nine|ten|eleven|twelve|thirteen|fourteen|fifteen|sixteen|seventeen|"
           r"eighteen|nineteen|hundred)")
CHAPTER_RX_STD = re.compile(
    r"^\s*#*\s*(?:chapter\s+(?:\d+|[ivxlc]+|" + NUMWORD + r")\b(?:\s*[:.\-–—]\s*.{0,100})?"
    r"|prologue\b.{0,100}|epilogue\b.{0,100})\s*$", re.I)
BACKMATTER_RX = re.compile(r"^\s*#*\s*(acknowledge?ments?|about the author|afterword|author['’]?s note)\s*$", re.I)
DIALOGUE_RX = re.compile(r"“[^”]*”|\"[^\"\n]*\"")
ABBREV_RX = re.compile(r"\b(Mr|Mrs|Ms|Mx|Dr|St|Prof|Sr|Jr|Gen|Col|Capt|Lt|Sgt|Rev|Hon|Mt|vs|etc|No)\.(?=\s)"
                       r"|\b([A-HJ-Z])\.(?=\s+[A-Z])")
SENT_RX = re.compile(r"(?<=[.!?…])[”\"’)]*\s+(?=[“\"‘A-Z0-9])")
WORD_RX = re.compile(r"[A-Za-z0-9][A-Za-z0-9'’-]*")
CONTRACTION_RX = re.compile(r"\b\w+['’](t|s|re|ve|ll|d|m)\b", re.I)
DOT = "․"  # one-dot leader, a stand-in for abbreviation periods while splitting


# ---------------------------------------------------------------------------
# Reading
# ---------------------------------------------------------------------------
def docx_paragraphs(path):
    """Top-level paragraph texts in body order, with tracked changes read as
    accepted: deletions (w:delText) and moved-from text are skipped."""
    with zipfile.ZipFile(path) as z:
        root = ET.fromstring(z.read("word/document.xml"))
    body = root.find(W + "body")
    out = []
    for p in body.iter(W + "p"):
        parts = []

        def walk(el, skip=False):
            for child in el:
                tag = child.tag
                if tag == W + "p":  # nested paragraph (text box): read on its own turn
                    continue
                s = skip or tag == W + "moveFrom" or tag == W + "del"
                if tag == W + "t" and child.text and not s:
                    parts.append(child.text)
                elif tag == W + "tab" and not s:
                    parts.append(" ")
                elif tag == W + "br" and child.get(W + "type") not in ("page", "column") and not s:
                    parts.append(" ")
                walk(child, s)

        walk(p)
        out.append("".join(parts))
    return out


def load_roster(path):
    """DMF roster file: return (active_text, retired_names). Active text omits the
    "## Retired characters" section; retired names come from its
    "### <Name> [retired]" headings, with surnames of three letters or more."""
    text = Path(path).read_text(encoding="utf-8")
    m = re.search(r"^## Retired characters.*?(?=^## |\Z)", text, re.M | re.S)
    block = m.group(0) if m else ""
    retired = []
    for h in re.findall(r"^### (.+?) \[retired\]", block, re.M):
        full = re.sub(r"^(Dr\.|Prof\.)\s+", "", h).strip()
        retired.append(full)
        if len(full.split()[-1]) >= 3 and full.split()[-1] != full:
            retired.append(full.split()[-1])
    return text.replace(block, ""), retired


def read_any(path):
    if str(path).lower().endswith(".docx"):
        return "\n".join(docx_paragraphs(path))
    return Path(path).read_text(encoding="utf-8")


def text_paragraphs(text, is_heading, is_break):
    paras, buf = [], []
    for line in text.splitlines():
        if not line.strip():
            if buf:
                paras.append(" ".join(buf))
                buf = []
            continue
        if is_heading(line) or is_break(line) or BACKMATTER_RX.match(line):
            if buf:
                paras.append(" ".join(buf))
                buf = []
            paras.append(line.strip())
            continue
        buf.append(line.strip())
    if buf:
        paras.append(" ".join(buf))
    return paras


def split_chapters(paras, is_heading):
    chapters, cur, started = [], None, False
    for p in paras:
        s = p.strip()
        if BACKMATTER_RX.match(s):
            break
        if len(s) <= 120 and is_heading(s):
            started = True
            cur = {"title": s.lstrip("# ").strip(), "paras": []}
            chapters.append(cur)
            continue
        if started and s:
            cur["paras"].append(s)
    if not chapters:  # a single chapter draft with no heading
        chapters = [{"title": "Draft", "paras": [p for p in paras if p.strip()]}]
    for i, c in enumerate(chapters, 1):
        c["num"] = i
    return chapters


# ---------------------------------------------------------------------------
# Measuring
# ---------------------------------------------------------------------------
def words(s):
    return WORD_RX.findall(s)


def sentences(s):
    protected = ABBREV_RX.sub(lambda m: m.group(0)[:-1] + DOT, s.strip())
    return [x.replace(DOT, ".") for x in SENT_RX.split(protected) if x.strip()]


def scope_text(text, scope):
    if scope == "narration":
        return DIALOGUE_RX.sub(lambda m: " " * len(m.group(0)), text)
    if scope == "dialogue":
        return " ".join(DIALOGUE_RX.findall(text))
    return text


def ctx(text, a, b, width=55):
    s, e = max(0, a - width), min(len(text), b + width)
    return ("…" if s else "") + text[s:e].replace("\n", " ") + ("…" if e < len(text) else "")


def ratio_over(count, wc, unit, val, scene_max):
    """Return (over, ratio) where ratio is how many times the threshold is met."""
    if unit == "any":
        return count > 0, float(count)
    if unit == "ch":
        return count > val, count / max(val, 1)
    if unit == "scene":
        return scene_max > val, scene_max / max(val, 1)
    dens = count * 1000 / wc if wc else 0
    return dens > val, dens / val if val else 0


def analyse_chapter(ch, allow_em_dash, default_names, bible_text, is_break, retired=()):
    paras = [p for p in ch["paras"] if not is_break(p)]
    scenes, cur = [], []
    for p in ch["paras"]:
        if is_break(p):
            if cur:
                scenes.append("\n\n".join(cur))
            cur = []
        else:
            cur.append(p)
    if cur:
        scenes.append("\n\n".join(cur))
    text = "\n\n".join(paras)
    wc = len(words(text))
    dlg = " ".join(DIALOGUE_RX.findall(text))
    dlg_wc = len(words(dlg))
    narr = scope_text(text, "narration")
    sents = sentences(text)
    lens = [len(words(s)) for s in sents if words(s)]
    short_final = sum(1 for p in paras if (ss := sentences(p)) and len(ss) > 1
                      and len(words(ss[-1])) <= 6)
    tics = {}
    for tid, d in P.items():
        if tid == "B1" and allow_em_dash:
            continue
        t = scope_text(text, d["scope"])
        hits = [ctx(text, m.start(), m.end()) for m in d["rx"].finditer(t)]
        scene_max = max((len(list(d["rx"].finditer(scope_text(sc, d["scope"])))) for sc in scenes),
                        default=0)
        over, ratio = ratio_over(len(hits), wc, d["unit"], d["val"], scene_max)
        tics[tid] = dict(count=len(hits), per_1k=round(len(hits) * 1000 / wc, 2) if wc else 0,
                         scene_max=scene_max, over=over, ratio=round(ratio, 2), hits=hits)
    # Default names: names the bible already uses are marked and not scored.
    # Retired roster names (--roster) are always scored and claim their spans
    # first, longest first, so "Aris Thorne" is not counted again as "Thorne".
    names, taken = [], []
    for n in sorted(retired, key=len, reverse=True):
        for m in re.finditer(rf"\b{re.escape(n)}\b", text):
            if any(a <= m.start() < b for a, b in taken):
                continue
            taken.append((m.start(), m.end()))
            names.append(dict(name=n + " [RETIRED]", in_bible=False,
                              context=ctx(text, m.start(), m.end())))
    for n in default_names:
        for m in re.finditer(rf"\b{re.escape(n)}\b", text):
            if any(a <= m.start() < b for a, b in taken):
                continue
            in_bible = bool(bible_text and re.search(rf"\b{re.escape(n)}\b", bible_text))
            names.append(dict(name=n, in_bible=in_bible, context=ctx(text, m.start(), m.end())))
    scored = [n for n in names if not n["in_bible"]]
    tics["E2"] = dict(count=len(scored), marked_in_bible=len(names) - len(scored),
                      per_1k=round(len(scored) * 1000 / wc, 2) if wc else 0,
                      scene_max=0, over=bool(scored), ratio=float(len(scored)), hits=names)
    cv = round(statistics.pstdev(lens) / statistics.mean(lens), 2) if len(lens) > 1 else 0
    sfr = round(short_final / len(paras), 2) if paras else 0
    d3_over = len(lens) >= 20 and cv < 0.35
    c3_over = len(paras) >= 10 and sfr > 0.40
    tics["D3"] = dict(count=int(d3_over), per_1k=0, scene_max=0, over=d3_over,
                      ratio=1.0 if d3_over else 0.0, hits=[f"sentence-length CV {cv}"] if d3_over else [])
    tics["C3"] = dict(count=int(c3_over), per_1k=0, scene_max=0, over=c3_over,
                      ratio=round(sfr / 0.40, 2) if c3_over else 0.0,
                      hits=[f"{sfr * 100:.0f}% of paragraphs end on a short sentence"] if c3_over else [])
    style = {k: len(rx.findall(scope_text(text, "narration") if k.startswith("S1") else text))
             for k, rx in STYLE.items()}
    first = sentences(paras[0])[0] if paras and sentences(paras[0]) else ""
    last = sentences(paras[-1])[-1] if paras and sentences(paras[-1]) else ""
    metrics = dict(
        words=wc, paragraphs=len(paras), scenes=len(scenes), sentences=len(sents),
        dialogue_share=round(dlg_wc / wc, 3) if wc else 0,
        sent_len_mean=round(statistics.mean(lens), 1) if lens else 0,
        sent_len_cv=cv, short_final_rate=sfr,
        narr_contractions_per_1k=round(len(CONTRACTION_RX.findall(narr)) * 1000 / wc, 1) if wc else 0,
        semicolons_per_1k=round(text.count(";") * 1000 / wc, 1) if wc else 0,
    )
    return dict(num=ch["num"], title=ch["title"], metrics=metrics, tics=tics, style=style,
                opening=first, closing=last, text=text)


def tic_meta(tid):
    if tid in P:
        return P[tid]
    if tid in METRIC_TICS:
        return METRIC_TICS[tid]
    return {"cat": "E", "label": "Default names", "unit": "any", "val": 0, "rule": "", "wl": "",
            "reliable": False}


def scan_estimate(ch):
    """Per-category estimate from candidate hits. A starting point for the
    judgment pass, which confirms or drops hits and adds judgment-only tics."""
    out = {}
    for cat in CAT_WEIGHTS:
        over = [(tid, t) for tid, t in ch["tics"].items() if t["over"] and tic_meta(tid)["cat"] == cat]
        reliable_default = any(tic_meta(tid).get("reliable") and tic_meta(tid).get("rule") == "default"
                               for tid, _ in over)
        top = max((t["ratio"] for _, t in over), default=0)
        n = len(over)
        s = 0 if n == 0 else 1
        if n >= 2 or top >= 2:
            s = 2
        if n >= 3 or top >= 3:
            s = 3
        if reliable_default:
            s = max(s, 2)
        out[cat] = s
    if ch["metrics"]["dialogue_share"] == 0:
        out["G"] = None
    return out


def index(scores):
    num = sum(s / 4 * CAT_WEIGHTS[c] for c, s in scores.items() if s is not None)
    den = sum(CAT_WEIGHTS[c] for c, s in scores.items() if s is not None)
    return round(num / den * 100) if den else 0


def book_analysis(chs, ngram, ignore):
    n = len(chs)
    per_tic = {}
    for tid in list(P) + list(METRIC_TICS) + ["E2"]:
        over = sum(1 for c in chs if c["tics"].get(tid, {}).get("over"))
        present = sum(1 for c in chs if c["tics"].get(tid, {}).get("count"))
        total = sum(c["tics"].get(tid, {}).get("count", 0) for c in chs)
        fp = n >= 3 and (over / n >= 1 / 3 or present / n >= 0.75)
        per_tic[tid] = dict(chapters_over=over, chapters_present=present, total=total,
                            fingerprint=fp)
    # Repeated phrases across chapters. Shingles of `ngram` words that recur in
    # three or more chapters qualify. Consecutive qualifying shingles are merged
    # into one run only while they share the same chapter set, so a phrase that
    # one chapter extends is still reported (no fragmentation into variants).
    toks_by_ch = [[w.lower().replace("’", "'") for w in words(c["text"])] for c in chs]
    grams = defaultdict(set)
    for i, toks in enumerate(toks_by_ch):
        for j in range(len(toks) - ngram + 1):
            g = tuple(toks[j:j + ngram])
            if sum(1 for w in g if w not in STOP) < 2 or any(w in ignore for w in g):
                continue
            grams[g].add(i)
    qual = {g for g, s in grams.items() if len(s) >= 3}
    runs = {}
    rcount = Counter()
    for i, toks in enumerate(toks_by_ch):
        j = 0
        while j <= len(toks) - ngram:
            g = tuple(toks[j:j + ngram])
            if g in qual:
                chset = grams[g]
                k = j
                while (k + 1 <= len(toks) - ngram
                       and tuple(toks[k + 1:k + 1 + ngram]) in qual
                       and grams[tuple(toks[k + 1:k + 1 + ngram])] == chset):
                    k += 1
                phrase = " ".join(toks[j:k + ngram])
                runs[phrase] = chset
                rcount[phrase] += 1
                nxt = tuple(toks[k + 1:k + 1 + ngram])
                # A qualifying shingle with a different chapter set starts a new,
                # overlapping phrase; otherwise skip past the run.
                j = k + 1 if (k + 1 <= len(toks) - ngram and nxt in qual) else k + ngram
            else:
                j += 1
    phrases = sorted(((p, sorted(chs[i]["num"] for i in s), rcount[p]) for p, s in runs.items()),
                     key=lambda x: (-len(x[1]), -len(x[0]), -x[2]))[:30]
    # Crutch words
    wc_total = sum(c["metrics"]["words"] for c in chs) or 1
    freq, spread, caps = Counter(), defaultdict(set), Counter()
    for i, c in enumerate(chs):
        for w in words(c["text"]):
            lw = w.lower().replace("’", "'")
            if w[0].isupper():
                caps[lw] += 1
            if lw in STOP or len(lw) < 4 or lw in ignore or lw.isdigit():
                continue
            freq[lw] += 1
            spread[lw].add(i)
    crutch = [(w, round(k * 10000 / wc_total, 1), len(spread[w])) for w, k in freq.most_common(200)
              if caps[w] / k < 0.8][:40]
    openers = Counter()
    for c in chs:
        for s in sentences(c["text"]):
            ws = words(s)
            if ws:
                openers[ws[0]] += 1
    tot_s = sum(openers.values()) or 1
    top_openers = [(w, round(k / tot_s * 100, 1)) for w, k in openers.most_common(10)]
    return dict(per_tic=per_tic, phrases=phrases, crutch=crutch, openers=top_openers)


# ---------------------------------------------------------------------------
# Fixed cases for --selftest: (sentences the pattern must flag, sentences it
# must leave alone). When an edit is meant to catch a construction, add it to
# the targets; when it is meant to leave one alone, add it to the controls.
# ---------------------------------------------------------------------------
SELFTEST = {
    "B1": (["She opened the door — the one she’d avoided.", "He paused--then left.",
            "She paused -- then spoke."],
           ["She opened the door, the one she’d avoided.", "A well-known fact.",
            "The first scene ends.\n\n---\n\nThe second begins.", "A rule of four hyphens: ----"]),
    "B2": (["It wasn’t anger. It was grief.", "He wasn't angry. He was terrified.",
            "The pump was not broken. It was off.", "She came not for money, but for love.",
            "Not the warm of the window, not the shelf. A wrong warm.",
            # dmf-story v10.0 cases
            "The extra drop isn't the free tier — it's a regression.",
            "It wasn't the heat. It's the humidity.",
            "The usage isn't moved to another month; it's never billed.",
            "The field is a timestamp at midnight, not a whole day.",
            "It's not a switch. It's a family.",
            "That isn't a defect in me, it's a migration.",
            "It was not the heat. It was the humidity.",
            "This is not decoration, but assessment.",
            "The story is less about the model than about the reader."],
           ["He wasn't hungry. She was tired.", "It was not late. She left anyway.",
            "Nothing moved.",
            # dmf-story v10.0 cases
            "I did not go. It was raining.", "She's not here yet, so we'll wait.",
            "The package isn't late.", "Not every model does this, and that is fine.",
            "She isn't here, it seems.", "It's not raining yet, and the forecast is clear.",
            "He wasn't sure. The report said otherwise.",
            "It costs more, not to mention the time.", "The plan works, not that anyone asked.",
            "Everyone came, not least the neighbors."]),
    "B10": (["She hated the way she smiled at him.", "He was the kind of man that waits."],
            ["She hated the way he was.", "The way home seems long."]),
    "A9": (["He stared at the ceiling as if it held answers.", "She moved as though underwater."],
           ["As far as she knew, it was fine."]),
    "G7": (["Silence stretched between them."], ["The silence of the house was ordinary."]),
}
SENT_CASES = [("Dr. Frank opened the door. Mr. Clerval waited.", 2),
              ("J. R. Hale left. So did I. Then rain.", 3)]
HEADING_CASES = [("Chapter 4: The Lightning Tree", True), ("# Chapter Twenty-One", True),
                 ("CHAPTER IX", True), ("Prologue", True),
                 ("Chapter and verse, he could quote it all.", False)]


def selftest():
    """Check SELFTEST, sentence splitting and chapter headings. Returns an exit code."""
    failures = 0
    for tid, (targets, controls) in SELFTEST.items():
        rx = P[tid]["rx"]
        for t in targets:
            if not rx.search(t):
                failures += 1
                print(f"MISS  {tid}: {t}")
        for c in controls:
            if rx.search(c):
                failures += 1
                print(f"FALSE {tid}: {c}")
    for text, n in SENT_CASES:
        got = len(sentences(text))
        if got != n:
            failures += 1
            print(f"SPLIT expected {n} sentences, got {got}: {text}")
    for line, want in HEADING_CASES:
        if bool(CHAPTER_RX_STD.match(line)) != want:
            failures += 1
            print(f"HEAD  expected {want}: {line}")
    print("selftest passed" if not failures else f"selftest FAILED: {failures} case(s)")
    return 1 if failures else 0


# ---------------------------------------------------------------------------
# Reporting
# ---------------------------------------------------------------------------
def unit_str(d):
    if d.get("unit") == "metric":
        return d["threshold"]
    return {"any": "any", "k": f">{d['val']}/1k", "ch": f">{d['val']}/ch",
            "scene": f">{d['val']}/scene"}[d["unit"]]


def md_report(chs, book, max_hits, baseline):
    L = []
    tw = sum(c["metrics"]["words"] for c in chs)
    L.append("# Claudish Scan\n")
    L.append(f"Chapters: {len(chs)} · Words: {tw:,}\n")
    L.append("All counts are candidates. The scan estimate is built from candidate hits: "
             "confirm hits, apply exemptions and add judgment-only tics before scoring.\n")
    L.append("## Chapter overview\n")
    L.append("| # | Chapter | Words | Scenes | Dlg % | Sent CV | Short-final % | Est. A B C D E F G | Est. index |")
    L.append("|---|---|---|---|---|---|---|---|---|")
    for c in chs:
        m, f = c["metrics"], c["estimate"]
        fs = " ".join("–" if f[k] is None else str(f[k]) for k in CAT_WEIGHTS)
        L.append(f"| {c['num']} | {c['title'][:40]} | {m['words']:,} | {m['scenes']} | "
                 f"{m['dialogue_share']*100:.0f} | {m['sent_len_cv']} | {m['short_final_rate']*100:.0f} | "
                 f"{fs} | {c['estimate_index']} |")
    if book and len(chs) > 1:
        L.append("\n## Book fingerprints\n")
        L.append("A tic is a fingerprint when it is over threshold in a third of the chapters "
                 "or present in three quarters of them (three or more chapters scanned).\n")
        L.append("| ID | Tic | Rule | Over (ch) | Present (ch) | Total | Fingerprint |")
        L.append("|---|---|---|---|---|---|---|")
        for tid, b in sorted(book["per_tic"].items(), key=lambda x: (-x[1]["chapters_over"], -x[1]["total"])):
            if not b["total"]:
                continue
            d = tic_meta(tid)
            L.append(f"| {tid} | {d['label']} | {d.get('rule') or '–'} | {b['chapters_over']} | "
                     f"{b['chapters_present']} | {b['total']} | {'**yes**' if b['fingerprint'] else ''} |")
        L.append("\n## Phrases repeated across three or more chapters\n")
        L.append("| Phrase | Chapters | Uses |\n|---|---|---|")
        L += [f"| {p} | {', '.join(map(str, s))} | {k} |" for p, s, k in book["phrases"]] or ["| (none) | | |"]
        L.append("\n## Crutch-word candidates (per 10,000 words)\n")
        L.append(", ".join(f"{w} {r} ({s}ch)" for w, r, s in book["crutch"]) or "(none)")
        L.append("\n\n## Sentence openers (% of all sentences)\n")
        L.append(", ".join(f"{w} {p}%" for w, p in book["openers"]))
    L.append("\n## Openings and closings\n")
    for c in chs:
        L.append(f"- **{c['num']}. {c['title'][:50]}**: opens “{c['opening'][:120]}” · closes “{c['closing'][:120]}”")
    L.append("\n## Style-guide checks (dimension 1 / Pass 5; not in the index)\n")
    keys = list(STYLE)
    L.append("| # | " + " | ".join(keys) + " | Narr. contractions/1k | Semicolons/1k |")
    L.append("|---|" + "---|" * (len(keys) + 2))
    for c in chs:
        L.append(f"| {c['num']} | " + " | ".join(str(c["style"][k]) for k in keys) +
                 f" | {c['metrics']['narr_contractions_per_1k']} | {c['metrics']['semicolons_per_1k']} |")
    if baseline is not None:
        L.append("\n## Change since baseline\n")
        L.append("Chapters are matched by number; a title change is shown.\n")
        L.append("| # | Chapter | Est. index (before → after) | Tics up | Tics down |")
        L.append("|---|---|---|---|---|")
        for c in chs:
            b = baseline.get(("num", c["num"])) or baseline.get(("title", c["title"]))
            if not b:
                L.append(f"| {c['num']} | {c['title'][:40]} | new | | |")
                continue
            up, down = [], []
            for tid, t in c["tics"].items():
                d = t["count"] - b["tics"].get(tid, {}).get("count", 0)
                if d > 0:
                    up.append(f"{tid}+{d}")
                elif d < 0:
                    down.append(f"{tid}{d}")
            before = b.get("estimate_index", b.get("floor_index", "?"))
            title = c["title"][:40] if b.get("title") == c["title"] else f"{c['title'][:30]} (was: {b.get('title', '?')[:25]})"
            L.append(f"| {c['num']} | {title} | {before} → {c['estimate_index']} | "
                     f"{', '.join(up) or '–'} | {', '.join(down) or '–'} |")
        L.append("\nA tic that went up in an edited chapter is a candidate the edits introduced.")
    L.append("\n## Candidate hits by chapter\n")
    for c in chs:
        shown = [(tid, t) for tid, t in c["tics"].items() if t["count"] or t.get("marked_in_bible")]
        if not shown:
            continue
        L.append(f"### {c['num']}. {c['title']}\n")
        for tid, t in shown:
            d = tic_meta(tid)
            flag = "OVER" if t["over"] else "under"
            rule = f" [{d['rule']}]" if d.get("rule") else ""
            wl = f" · watchlist: {d['wl']}" if d.get("wl") else ""
            extra = f", plus {t['marked_in_bible']} in the bible (not scored)" if t.get("marked_in_bible") else ""
            L.append(f"**{tid}** {d['label']}{rule}: {t['count']}{extra} ({flag}; threshold {unit_str(d)}){wl}")
            for h in t["hits"][:max_hits]:
                if isinstance(h, dict):
                    L.append(f"- {h['name']}{' (in bible: not scored; raise once in Phase 3 if at all)' if h['in_bible'] else ''}: {h['context']}")
                else:
                    L.append(f"- {h}")
            if len(t["hits"]) > max_hits:
                L.append(f"- …and {len(t['hits']) - max_hits} more (see --json)")
            L.append("")
    return "\n".join(L)


def parse_range(spec):
    keep = set()
    for part in spec.split(","):
        part = part.strip()
        if "-" in part:
            a, b = part.split("-")
            keep.update(range(int(a), int(b) + 1))
        elif part:
            keep.add(int(part))
    return keep


def main():
    if hasattr(signal, "SIGPIPE"):
        signal.signal(signal.SIGPIPE, signal.SIG_DFL)
    ap = argparse.ArgumentParser(description="Claudish tic scanner (Prometheus and dmf-story)")
    src = ap.add_mutually_exclusive_group()
    src.add_argument("--manuscript")
    src.add_argument("--file")
    src.add_argument("--text")
    ap.add_argument("--out")
    ap.add_argument("--json")
    ap.add_argument("--baseline")
    ap.add_argument("--bible")
    ap.add_argument("--chapters")
    ap.add_argument("--ignore", default="")
    ap.add_argument("--names", default="")
    ap.add_argument("--roster")
    ap.add_argument("--chapter-pattern")
    ap.add_argument("--scene-break")
    ap.add_argument("--allow-em-dash", action="store_true")
    ap.add_argument("--max-hits", type=int, default=5)
    ap.add_argument("--ngram", type=int, default=5)
    ap.add_argument("--selftest", action="store_true",
                    help="run the fixed pattern cases and exit (use after editing any pattern)")
    a = ap.parse_args()
    if a.selftest:
        sys.exit(selftest())
    if not (a.manuscript or a.file or a.text):
        ap.error("one of --manuscript, --file or --text is required")

    custom_ch = re.compile(a.chapter_pattern) if a.chapter_pattern else None

    def is_heading(line):
        s = line.strip()
        if custom_ch:
            return bool(custom_ch.search(s.lstrip("# ").strip()))
        return bool(CHAPTER_RX_STD.match(s))

    def is_break(line):
        s = line.strip()
        return bool(SCENE_BREAK_STD.match(s)) or bool(a.scene_break and s == a.scene_break.strip())

    if a.manuscript:
        paras = docx_paragraphs(a.manuscript)
    else:
        raw = Path(a.file).read_text(encoding="utf-8") if a.file else a.text
        paras = text_paragraphs(raw, is_heading, is_break)
    chapters = split_chapters(paras, is_heading)
    if a.chapters:
        keep = parse_range(a.chapters)
        chapters = [c for c in chapters if c["num"] in keep]
    bible_text = read_any(a.bible) if a.bible else ""
    retired = []
    if a.roster:
        active, retired = load_roster(a.roster)
        bible_text = (bible_text + "\n" + active) if bible_text else active
    ignore = set()
    for entry in a.ignore.split(","):
        ignore.update(w.lower().replace("’", "'") for w in words(entry))
    names = DEFAULT_NAMES + [n.strip() for n in a.names.split(",") if n.strip()]

    chs = []
    for ch in chapters:
        c = analyse_chapter(ch, a.allow_em_dash, names, bible_text, is_break, retired)
        c["estimate"] = scan_estimate(c)
        c["estimate_index"] = index(c["estimate"])
        chs.append(c)
    book = book_analysis(chs, a.ngram, ignore) if len(chs) > 1 else None
    baseline = None
    if a.baseline:
        old = json.loads(Path(a.baseline).read_text(encoding="utf-8"))
        baseline = {}
        for i, c in enumerate(old["chapters"], 1):
            baseline[("num", c.get("num", i))] = c
            baseline[("title", c["title"])] = c

    report = md_report(chs, book, a.max_hits, baseline)
    if a.out:
        Path(a.out).write_text(report, encoding="utf-8")
        print(f"Report written to {a.out} ({len(chs)} chapter(s)).")
    else:
        print(report)
    if a.json:
        pats = {k: dict(cat=v["cat"], label=v["label"], threshold=unit_str(v), rule=v["rule"],
                        watchlist=v["wl"]) for k, v in P.items()}
        pats.update({k: dict(cat=v["cat"], label=v["label"], threshold=v["threshold"], rule="",
                             watchlist=v["wl"]) for k, v in METRIC_TICS.items()})
        data = dict(chapters=[{k: v for k, v in c.items() if k != "text"} for c in chs], book=book,
                    patterns=pats)
        Path(a.json).write_text(json.dumps(data, indent=1, ensure_ascii=False), encoding="utf-8")
        print(f"JSON written to {a.json}.", file=sys.stderr)


if __name__ == "__main__":
    main()
