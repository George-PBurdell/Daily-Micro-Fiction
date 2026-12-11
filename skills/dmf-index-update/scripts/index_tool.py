#!/usr/bin/env python3
"""Audit the DMF Index against the newsletters and build the browser payloads.

Usage (run from the skill folder; keep the JSON files in the session's
scratch directory):

    python scripts/index_tool.py since [--from YYYY-MM-DD] [--newest DDMonYYYY]
                                       [--today YYYY-MM-DD]
    python scripts/index_tool.py js live   --since YYYY-MM-DD        # on /p/index
    python scripts/index_tool.py normalize raw.json [-o stories.json]
    python scripts/index_tool.py js editor --since YYYY-MM-DD        # in the editor
    python scripts/index_tool.py plan stories.json live.json editor.json
                                  [--include slug,...] [--exclude slug,...] [-o plan.json]
    python scripts/index_tool.py js apply  plan.json [--dry-run]     # in the editor
    python scripts/index_tool.py js undo                             # in the editor
    python scripts/index_tool.py js block  --letter B --since YYYY-MM-DD --on live|editor
    python scripts/index_tool.py js verify plan.json                 # on /p/index
    python scripts/index_tool.py js read   --part K                  # same page, after any payload
    python scripts/index_tool.py join OUT.json --length N --hash H part0.txt part1.txt ...

`since` prints the audit window's first day and the Gmail query for it: the
first day of the previous month, a day the user named with --from, or the
live page's newest date when that is earlier (--newest).

raw.json is a list of newsletter messages, one object each, written from the
get_thread results:
    {"id": "<gmail id>", "date": "2026-11-30T13:03:58Z", "subject": "Making Room",
     "snippet": "Memory Pruning | Opus 5.5 ...", "body": null, "display": null,
     "newline": false}
"body" is the plaintext body's first line ("View this post on the web at
<URL>"), or "url" the URL itself; leave both out until the plan lists the
story under needs_url. "display" is the keyword as it should read on the
Index (references/index-format.md, Keyword casing); set it to an existing
line's keyword to file the story on that line. "newline": true confirms a new
line that the dry run stopped as near an existing one.

Payload output is ASCII only (\\uXXXX escapes), so it pastes safely into
javascript_tool. Every payload keeps its full result in the page as
window.__dmfIdx (ASCII JSON) and returns it whole when it is 900 characters
or less. A longer result comes back as {"stored": true, "length", "parts",
"hash", "summary"}: run `js read --part K` for K = 0 .. parts-1 on the same
page, save each part's text exactly as returned to its own file, and run
`join` with the length and hash to rebuild and check the JSON. The browser
tool cuts results at about 1,000 characters, which is why.

Page code returns slugs and leaves full URLs out, because long URL strings
come back from the extension as [BLOCKED]. Every page read is bounded by the
same --since day: entries dated on or after it are returned for matching, as
[keyword, date, slug, letter], and each letter block also gets a digest
("hash/lines") of everything else, so plan can tell whether the editor draft
differs from the live page anywhere outside the window's own entries.
"""
import argparse
import datetime as dt
import json
import re
import sys
from collections import defaultdict
from email.utils import parsedate_to_datetime

MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
SENDER = "dailymicrofiction@substack.com"
PART = 900
URL_RE = re.compile(r"^https://www\.dailymicrofiction\.com/p/([a-z0-9][a-z0-9-]*)/?$")
FIRST_LINE_RE = re.compile(r"View this post on the web at (https://\S+)")
# Padding Substack puts after the preheader: combining grapheme joiners,
# zero-width characters, soft hyphens and no-break spaces.
PAD_RE = re.compile("[\u034f\u00ad\u200b\u200c\u200d\u2060\ufeff\u00a0]")
CURLY = "\u2019"


# ---------------------------------------------------------------- dates

def _nth_sunday(year, month, n):
    d = dt.date(year, month, 1)
    d += dt.timedelta(days=(6 - d.weekday()) % 7)
    return d + dt.timedelta(weeks=n - 1)


def to_eastern(ts_utc):
    """UTC datetime -> America/New_York wall time, US rules since 2007.

    Computed by hand so the script needs no tz database (Windows Python ships
    without one). Checked against zoneinfo for 2007 to 2035."""
    y = ts_utc.year
    start = dt.datetime.combine(_nth_sunday(y, 3, 2), dt.time(7))   # 2 AM EST = 07:00 UTC
    end = dt.datetime.combine(_nth_sunday(y, 11, 1), dt.time(6))    # 2 AM EDT = 06:00 UTC
    naive = ts_utc.replace(tzinfo=None)
    offset = -4 if start <= naive < end else -5
    return naive + dt.timedelta(hours=offset)


def parse_ts(s):
    s = str(s).strip()
    if s.isdigit():                      # Gmail internalDate, epoch milliseconds
        return dt.datetime.fromtimestamp(int(s) / 1000, tz=dt.timezone.utc)
    try:
        t = dt.datetime.fromisoformat(s.replace("Z", "+00:00"))
    except ValueError:
        t = parsedate_to_datetime(s)
    if t.tzinfo is None:
        raise ValueError(f"timestamp without a zone: {s}")
    return t.astimezone(dt.timezone.utc)


def index_date(d):
    return f"{d.day:02d}{MONTHS[d.month - 1]}{d.year}"


def parse_index_date(text):
    m = re.fullmatch(r"(\d{2})([A-Z][a-z]{2})(\d{4})", (text or "").strip())
    if not m or m.group(2) not in MONTHS:
        return None
    return dt.date(int(m.group(3)), MONTHS.index(m.group(2)) + 1, int(m.group(1)))


def dkey(d):
    """YYYYMMDD integer for a date, an ISO string or a DDMonYYYY string."""
    if isinstance(d, str):
        d = parse_index_date(d) or dt.date.fromisoformat(d)
    return d.year * 10000 + d.month * 100 + d.day


def eastern_today():
    return to_eastern(dt.datetime.now(dt.timezone.utc)).date()


def window(today, start=None, newest=None):
    """First day of the audit window and the Gmail query that covers it."""
    if start is None:
        y, m = (today.year, today.month - 1) if today.month > 1 else (today.year - 1, 12)
        start, why = dt.date(y, m, 1), "first day of the previous month"
    else:
        why = "the day the user named"
    nd = parse_index_date(newest) if newest else None
    if nd and nd < start:
        start, why = nd, "the live page's newest date, which is older than the window"
    after = start - dt.timedelta(days=1)   # Gmail's day boundary is not Eastern
    return {"since": start.isoformat(), "today": today.isoformat(), "why": why,
            "query": f"from:{SENDER} in:anywhere after:{after:%Y/%m/%d}"}


# ---------------------------------------------------------------- keywords

def clean_snippet(s):
    s = PAD_RE.sub(" ", s or "")
    return re.sub(r"\s+", " ", s).strip()


def norm_key(s):
    """Comparison form of a keyword: case-folded, curly apostrophes, single spaces."""
    s = (s or "").replace("'", CURLY)
    return re.sub(r"\s+", " ", s).strip().casefold()


def normalize(raw):
    stories, skipped, seen = [], [], {}
    for m in raw:
        snippet = clean_snippet(m.get("snippet", ""))
        body = m.get("body") or ""
        url = (m.get("url") or "").strip()
        if not url and body.strip():
            fm = FIRST_LINE_RE.search(body.strip().splitlines()[0])
            if not fm:
                skipped.append({"id": m.get("id"), "subject": m.get("subject"),
                                "why": "body has no 'View this post on the web at' line"})
                continue
            url = fm.group(1)
        if " | " not in snippet:
            skipped.append({"id": m.get("id"), "subject": m.get("subject"),
                            "why": "preheader has no 'Keyword | Model'"})
            continue
        keyword, model = (x.strip() for x in snippet.split(" | ", 1))
        automated = "(automated)" in model
        model = model.split("(automated)")[0].strip()
        local = to_eastern(parse_ts(m["date"]))
        issues = []
        if ";" in keyword:
            issues.append("multi-tag")
        if not re.match(r"[A-Za-z]", keyword):
            issues.append("no-letter")
        if local.hour >= 23 or local.hour < 1:
            issues.append("near-midnight")
        slug = None
        if url:
            url = url.split("?")[0].split("#")[0]
            um = URL_RE.match(url)
            if um:
                slug = um.group(1)
                url = f"https://www.dailymicrofiction.com/p/{slug}"
            else:
                issues.append("bad-url")
        title = (m.get("subject") or "").strip()
        date = index_date(local.date())
        exact = (title.casefold(), norm_key(keyword), date)
        if exact in seen:
            skipped.append({"id": m.get("id"), "subject": title,
                            "why": f"second copy of message {seen[exact]}"})
            continue
        seen[exact] = m.get("id")
        display = (m.get("display") or "").replace("'", CURLY).strip() or None
        stories.append({
            "id": m.get("id"), "title": title, "date": date,
            "date_iso": local.date().isoformat(), "keyword": keyword,
            "display": display, "newline": bool(m.get("newline")),
            "model": model, "automated": automated,
            "url": url or None, "slug": slug, "issues": issues,
        })
    # The same story twice on different days, or one URL on two messages,
    # needs the user: a test send or a resend would file a wrong date.
    groups = defaultdict(list)
    for s in stories:
        groups[("t", s["title"].casefold(), norm_key(s["keyword"]))].append(s)
        if s["slug"]:
            groups[("u", s["slug"])].append(s)
    for group in groups.values():
        if len(group) > 1:
            for s in group:
                if "duplicate" not in s["issues"]:
                    s["issues"].append("duplicate")
    stories.sort(key=lambda s: s["date_iso"], reverse=True)
    return {"stories": stories, "skipped": skipped}


# ---------------------------------------------------------------- plan

BLOCKING = {"multi-tag", "no-letter", "bad-url", "near-midnight", "duplicate"}
ROW_KEYS = ("id", "title", "date", "keyword", "display", "newline", "slug", "url")


def _entries(data):
    """Page entries as dicts; reads send them as [keyword, date, slug, letter]."""
    out = []
    for e in data.get("entries", []):
        if isinstance(e, dict):
            out.append(e)
        else:
            kw, date, slug, letter = e
            out.append({"kw": kw, "date": date, "slug": slug, "letter": letter})
    return out


def _hit(story, entries):
    k = norm_key(story["keyword"])
    kd = norm_key(story["display"]) if story.get("display") else k
    for e in entries:
        if story.get("slug") and e.get("slug") == story["slug"]:
            return e
        if e.get("date") == story["date"] and norm_key(e.get("kw")) in (k, kd):
            return e
    return None


def _split(arg):
    return {x.strip() for x in (arg or "").split(",") if x.strip()}


def _lines(v):
    if isinstance(v, list):
        return v[1]
    return int(str(v).split("/")[1]) if v else 0


def plan(stories, live, editor, include=(), exclude=()):
    for side, data in (("live", live), ("editor", editor)):
        if not data.get("ok"):
            raise SystemExit(f"{side}.json is not a good read: {data.get('error')}")
    if live.get("since") != editor.get("since"):
        raise SystemExit("live.json and editor.json were read with different --since days")
    since = live["since"]
    newest = live.get("newest")
    newest_k = dkey(newest) if newest else 0
    live_e, ed_e = _entries(live), _entries(editor)
    out = {"since": since, "newest_live": newest,
           "add": [], "check": [], "staged": [], "needs_url": [], "errors": [],
           "excluded": [], "live": [], "outside": []}
    page = live_e + ed_e
    for s in stories["stories"]:
        row = {k: s.get(k) for k in ROW_KEYS}
        blocking = [i for i in s["issues"] if i in BLOCKING]
        if dkey(s["date_iso"]) < dkey(since):
            out["outside"].append(row)
        elif _hit(s, live_e):
            out["live"].append(row)
        elif _hit(s, ed_e):
            out["staged"].append(row)
        elif blocking:
            out["errors"].append({**row, "issues": blocking})
        elif s.get("slug") in exclude:
            out["excluded"].append(row)
        elif not s.get("slug"):
            out["needs_url"].append(row)
        else:
            same_day = sorted({f"{e['kw']}, {e['date']}" for e in page if e["date"] == s["date"]})
            if same_day and s["slug"] not in include:
                out["check"].append({**row, "page_has": same_day})
            else:
                out["add"].append({**row, "kind": "new" if dkey(s["date"]) > newest_k else "gap"})
    # Outside the window's own entries, the draft must match the live page.
    ld, ed = live.get("digest", {}), editor.get("digest", {})
    out["draft_diff"] = [
        {"letter": L, "live_lines": _lines(ld.get(L)), "editor_lines": _lines(ed.get(L))}
        for L in sorted(set(ld) | set(ed)) if ld.get(L) != ed.get(L)]
    out["digest_editor"] = ed
    out["publishable"] = not out["draft_diff"] and not out["needs_url"]
    return out


def print_plan(p):
    print(f"Window from {p['since']}; newest date on the live page: {p['newest_live']}")
    sections = (("add", "ADD (goes into the draft)"), ("check", "CHECK (date already on the page)"),
                ("staged", "STAGED (in the draft, not live)"), ("needs_url", "NEEDS_URL"),
                ("errors", "ERRORS"), ("excluded", "EXCLUDED"))
    for name, label in sections:
        rows = p[name]
        print(f"\n{label}: {len(rows)}")
        for r in rows:
            bits = [f"  {r['keyword']}, {r['date']}  ({r['title']})"]
            if r.get("kind"):
                bits.append(r["kind"])
            if r.get("display"):
                bits.append(f"display={r['display']!r}")
            if r.get("newline"):
                bits.append("newline confirmed")
            if r.get("issues"):
                bits.append(f"issues={r['issues']}")
            if r.get("page_has"):
                bits.append(f"page has: {'; '.join(r['page_has'])}")
            print("  ".join(bits))
    print(f"\nLIVE (already on the page): {len(p['live'])}")
    if p["outside"]:
        print(f"OUTSIDE the window (ignored): {len(p['outside'])}")
    if p["draft_diff"]:
        letters = ", ".join(d["letter"] for d in p["draft_diff"])
        print(f"\nDRAFT DIFFERS from the live page in letter block(s) {letters}, outside "
              "the window's entries. Do not publish without the user's yes; show them the "
              "lines (js block).")
    print(f"\npublishable: {str(p['publishable']).lower()}")


# ---------------------------------------------------------------- results

def fnv(s):
    """32-bit FNV-1a over UTF-16 code units, as the page code computes it."""
    h = 0x811C9DC5
    data = s.encode("utf-16-le")
    for i in range(0, len(data), 2):
        h ^= data[i] | (data[i + 1] << 8)
        h = (h * 0x01000193) & 0xFFFFFFFF
    return f"{h:08x}"


def join(out, length, digest, parts):
    texts = []
    for p in parts:
        t = open(p, encoding="utf-8").read()
        if t.endswith("\n"):
            t = t[:-1]
        texts.append(t)
    s = "".join(texts)
    sizes = ", ".join(str(len(t)) for t in texts)
    if len(s) != length:
        raise SystemExit(f"joined length {len(s)} is not {length} (part sizes {sizes}; "
                         f"every part but the last should be {PART})")
    if fnv(s) != digest:
        raise SystemExit(f"hash {fnv(s)} is not {digest}: a part was copied with a change")
    data = json.loads(s)
    open(out, "w", encoding="utf-8").write(s)
    return data


# ---------------------------------------------------------------- javascript

JS_CORE = r"""
const MON={Jan:1,Feb:2,Mar:3,Apr:4,May:5,Jun:6,Jul:7,Aug:8,Sep:9,Oct:10,Nov:11,Dec:12};
const dkey=t=>{const m=/^(\d{2})([A-Z][a-z]{2})(\d{4})$/.exec((t||'').trim());return m&&MON[m[2]]?(+m[3])*10000+MON[m[2]]*100+(+m[1]):null;};
const nk=s=>(s||'').replace(/'/g,'\u2019').replace(/\s+/g,' ').trim().toLowerCase();
const clean=s=>(s||'').replace(/[\u00a0\u200b]/g,' ').replace(/\s+/g,' ').trim();
const slugOf=h=>{try{const u=new URL(h,'https://www.dailymicrofiction.com');const m=/^\/p\/([^\/?#]+)/.exec(u.pathname);return m?m[1]:null;}catch(e){return null;}};
const fnv=s=>{let h=0x811c9dc5;for(let i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,0x01000193)>>>0;}return ('0000000'+h.toString(16)).slice(-8);};
// The browser tool cuts results at about 1,000 characters: keep the whole
// result in the page and return it in parts when it is long.
const PART=__PART__;
function store(obj,summary){
  const s=JSON.stringify(obj).replace(/[\u007f-\uffff]/g,c=>'\\u'+('000'+c.charCodeAt(0).toString(16)).slice(-4));
  window.__dmfIdx=s;
  if(s.length<=PART)return s;
  return JSON.stringify({stored:true,length:s.length,parts:Math.ceil(s.length/PART),hash:fnv(s),summary:summary||null});
}
// items: {kind:'text',text,href,pos} | {kind:'br',pos}. Each line gets its keyword,
// its dated links, and 'strip': its text with every link dated on or after SINCE
// removed together with one separating comma ('drop' when nothing else is left).
function toLines(items,start,end){
  const raw=[];let cur={items:[],start};
  for(const it of items){if(it.kind==='br'){cur.end=it.pos;raw.push(cur);cur={items:[],start:it.pos+1};}else cur.items.push(it);}
  cur.end=end;raw.push(cur);
  return raw.map(l=>{let kw='',strip='',win=0,kept=0;const links=[];
    for(const it of l.items){
      if(it.href){const t=it.text.trim();const key=dkey(t);links.push({text:t,slug:slugOf(it.href),pos:it.pos,key});
        if(key!==null&&key>=SINCE){win++;strip+='\u0000';}else{kept++;strip+=it.text;}}
      else{if(!links.length)kw+=it.text;strip+=it.text;}}
    strip=clean(strip.replace(/\u0000\s*,\s*/g,'').replace(/\s*,\s*\u0000/g,'').replace(/\u0000/g,''));
    return {start:l.start,end:l.end,kw:clean(kw).replace(/,$/,'').trim(),links,full:l.items.map(i=>i.text).join(''),strip,drop:win>0&&kept===0};});
}
function summarize(paras){
  const letters=paras.filter(p=>p.letter);let links=0,newest=null,top=0;const entries=[],digest={},dup=[];
  for(const p of letters){if(digest[p.letter])dup.push(p.letter);const body=[];
    for(const l of p.lines.slice(1)){
      for(const k of l.links){links++;if(k.key&&k.key>top){top=k.key;newest=k.text;}
        if(k.key!==null&&k.key>=SINCE)entries.push([l.kw,k.text,k.slug,p.letter]);}
      if(!l.drop&&l.strip)body.push(l.strip);}
    digest[p.letter]=fnv(body.join('\n'))+'/'+body.length;}
  return {letterParagraphs:letters.length,firstLetter:letters.length?letters[0].letter:null,links,newest,entries,digest,dupLetters:dup};
}
"""

JS_LIVEREAD = r"""
function readLive(){
  const body=document.querySelector('.body.markup')||document.querySelector('.available-content');
  if(!body)return null;const paras=[];
  for(const p of body.querySelectorAll('p')){const items=[];
    const walk=(n,href)=>{for(const c of n.childNodes){if(c.nodeType===3)items.push({kind:'text',text:c.textContent,href});else if(c.nodeName==='BR')items.push({kind:'br'});else if(c.nodeName==='A')walk(c,c.getAttribute('href'));else walk(c,href);}};
    walk(p,null);const lines=toLines(items,0,0);const t=clean(lines[0].full);
    paras.push({letter:/^[A-Z]$/.test(t)?t:null,lines});}
  return paras;
}
"""

JS_EDREAD = r"""
function findEditor(){let best=null;for(const e of document.querySelectorAll('.ProseMirror')){const ed=e.editor;if(ed&&ed.state&&(!best||ed.state.doc.content.size>best.state.doc.content.size))best=ed;}return best;}
function readEditor(ed){const paras=[];
  ed.state.doc.forEach((p,off)=>{const items=[];
    p.forEach((n,o)=>{const pos=off+1+o;if(n.type.name==='hardBreak')items.push({kind:'br',pos});else if(n.isText){const lm=n.marks.find(m=>m.type.name==='link');items.push({kind:'text',text:n.text,href:lm?lm.attrs.href:null,pos});}else items.push({kind:'text',text:'',href:null,pos});});
    const end=off+1+p.content.size;const lines=toLines(items,off+1,end);const t=clean(lines[0].full);
    paras.push({letter:/^[A-Z]$/.test(t)?t:null,lines,off,end});});
  return paras;
}
"""

JS_LIVE = r"""(()=>{
const SINCE=__SINCE__,SINCE_ISO=__SINCE_ISO__;
__CORE__
__LIVEREAD__
const paras=readLive();
if(!paras)return store({ok:false,error:'no post body on this page',title:document.title});
const s=summarize(paras);
const error=s.dupLetters.length?'letter blocks repeat: '+s.dupLetters.join(','):s.letterParagraphs<20?'fewer than 20 letter blocks: not the Index, or the layout changed':null;
return store({ok:!error,error,where:'live',since:SINCE_ISO,title:document.title,...s},{ok:!error,error,newest:s.newest,entries:s.entries.length});
})()"""

JS_EDITOR = r"""(()=>{
const SINCE=__SINCE__,SINCE_ISO=__SINCE_ISO__;
__CORE__
__EDREAD__
const ed=findEditor();
if(!ed)return store({ok:false,error:'no editor on this page'});
const s=summarize(readEditor(ed));
const error=s.dupLetters.length?'letter blocks repeat: '+s.dupLetters.join(','):s.letterParagraphs<20?'fewer than 20 letter blocks: not the Index editor, or the layout changed':s.firstLetter!=='A'?'the first letter block is '+s.firstLetter+', not A':null;
return store({ok:!error,error,where:'editor',since:SINCE_ISO,...s},{ok:!error,error,newest:s.newest,entries:s.entries.length});
})()"""

JS_BLOCK = r"""(()=>{
const SINCE=__SINCE__,L=__LETTER__,ON=__ON__;
__CORE__
__LIVEREAD__
__EDREAD__
let paras=null;if(ON==='editor'){const ed=findEditor();if(ed)paras=readEditor(ed);}else paras=readLive();
if(!paras)return store({ok:false,error:'no '+ON+' Index on this page'});
const p=paras.find(x=>x.letter===L);
if(!p)return store({ok:false,error:'no '+L+' block'});
const lines=p.lines.slice(1).filter(l=>!l.drop&&l.strip).map(l=>l.strip);
return store({ok:true,where:ON,letter:L,lines},{ok:true,lines:lines.length});
})()"""

JS_APPLY = r"""(()=>{
const SINCE=__SINCE__,ADD=__ADD__,DRY=__DRY__;
__CORE__
__EDREAD__
const ed=findEditor();
if(!ed)return store({ok:false,applied:false,error:'no editor on this page'});
const doc=ed.state.doc,schema=ed.schema||ed.state.schema;
const paras=readEditor(ed);const letters={};for(const p of paras)if(p.letter)letters[p.letter]=p;
if(Object.keys(letters).length<20)return store({ok:false,applied:false,error:'not the Index editor'});
const before=summarize(paras).digest;
let tmpl=null;
for(const p of paras){if(!p.letter||tmpl)continue;for(const l of p.lines.slice(1)){for(const k of l.links){const n=doc.nodeAt(k.pos);const lm=n&&n.marks.find(m=>m.type.name==='link');if(lm){tmpl=lm.attrs;break;}}if(tmpl)break;}}
if(!tmpl)return store({ok:false,applied:false,error:'no date link to copy attributes from'});
const have=new Set();for(const p of paras)for(const l of p.lines)for(const k of l.links)if(k.slug)have.add(k.slug);
// A new keyword is near an existing line when the two match with spaces and
// punctuation removed, match after a plural ending is dropped, or one is the
// other plus more words (datacenters / data centers, fertility / fertility collapse).
const sq=x=>x.replace(/[^a-z0-9]/g,''),stem=x=>sq(x).replace(/(ies|es|s)$/,'');
const near=(a,b)=>a!==b&&(sq(a)===sq(b)||stem(a)===stem(b)||a.startsWith(b+' ')||b.startsWith(a+' '));
const errors=[],actions=[],segs={},seen=new Set(),groups={};
const push=(pos,prio,order,nodes)=>{(segs[pos]=segs[pos]||[]).push({prio,order,nodes});};
for(const s of ADD){
  if(have.has(s.slug)){errors.push({story:s.slug,error:'already linked in the editor'});continue;}
  if(seen.has(s.slug)){errors.push({story:s.slug,error:'listed twice in this plan'});continue;}
  seen.add(s.slug);
  const key=nk(s.display||s.keyword);
  if(!/^[a-z]/.test(key)){errors.push({story:s.slug,error:'keyword does not start with a letter'});continue;}
  const L=key[0].toUpperCase();const p=letters[L];
  if(!p){errors.push({story:s.slug,error:'no '+L+' block'});continue;}
  const g=groups[L+'|'+key]=groups[L+'|'+key]||{p,key,stories:[]};g.stories.push(s);
}
for(const g of Object.values(groups)){
  const entryLines=g.p.lines.slice(1);
  const real=entryLines.filter(l=>l.links.length||clean(l.full));
  const matches=real.filter(l=>nk(l.kw)===g.key);
  if(matches.length>1){errors.push({keyword:g.key,error:'more than one line carries this keyword'});continue;}
  const st=g.stories.slice().sort((a,b)=>dkey(b.date)-dkey(a.date));
  if(matches.length===1){
    const line=matches[0];
    if(!line.links.length){errors.push({keyword:g.key,error:'existing line has no dated links'});continue;}
    for(const s of st){
      const k=dkey(s.date);const older=line.links.find(x=>x.key!==null&&x.key<k);
      if(older){push(older.pos,0,-k,[['L',s.date,s.slug],['T',', ']]);actions.push({story:s.slug,action:'existing line',keyword:line.kw,place:'before '+older.text});}
      else{push(line.end,0,-k,[['T',', '],['L',s.date,s.slug]]);actions.push({story:s.slug,action:'existing line',keyword:line.kw,place:'at the end'});}
    }
  } else {
    const disp=(st.find(s=>s.display)||{}).display;
    if(!disp){errors.push({keyword:g.key,error:'new line needs a display keyword (casing)',stories:st.map(s=>s.slug)});continue;}
    const close=real.filter(l=>near(nk(l.kw),g.key));
    if(close.length&&!st.every(s=>s.newline)){errors.push({keyword:g.key,error:'near an existing line',near:close.map(l=>l.kw),stories:st.map(s=>s.slug)});continue;}
    const nodes=[['T',disp+', ']];st.forEach((s,i)=>{if(i)nodes.push(['T',', ']);nodes.push(['L',s.date,s.slug]);});
    const next=real.find(l=>nk(l.kw)>g.key);const last=entryLines[entryLines.length-1];
    if(next){push(next.start,0,g.key,[...nodes,['BR']]);actions.push({stories:st.map(s=>s.slug),action:'new line',keyword:disp,place:'before '+next.kw});}
    else if(last&&!last.links.length&&!clean(last.full)){push(last.start,1,g.key,[...nodes,['BR']]);actions.push({stories:st.map(s=>s.slug),action:'new line',keyword:disp,place:'end of '+g.p.letter+' (before its closing break)'});}
    else{push(g.p.end,1,g.key,[['BR'],...nodes]);actions.push({stories:st.map(s=>s.slug),action:'new line',keyword:disp,place:'end of '+g.p.letter});}
  }
}
if(errors.length)return store({ok:false,applied:false,errors,actions},{ok:false,applied:false,errors:errors.length});
const mk=spec=>spec[0]==='T'?schema.text(spec[1]):spec[0]==='BR'?schema.nodes.hardBreak.create():schema.text(spec[1],[schema.marks.link.create({...tmpl,href:'https://www.dailymicrofiction.com/p/'+spec[2]})]);
const positions=Object.keys(segs).map(Number).sort((a,b)=>b-a);
if(DRY)return store({ok:true,applied:false,dryRun:true,actions,inserts:positions.length},{ok:true,dryRun:true,actions:actions.length,inserts:positions.length});
let tr=ed.state.tr;
for(const pos of positions){const list=segs[pos].sort((a,b)=>a.prio-b.prio||(a.order<b.order?-1:a.order>b.order?1:0));const nodes=[];for(const s of list)for(const n of s.nodes)nodes.push(mk(n));tr=tr.insert(pos,nodes);}
ed.view.dispatch(tr);
const after=readEditor(ed);const afterDigest=summarize(after).digest;
const untouched=JSON.stringify(before)===JSON.stringify(afterDigest);
const check=[];
for(const s of ADD){let found=null,count=0;for(const p of after)for(const l of p.lines)for(const k of l.links)if(k.slug===s.slug){count++;found={kw:l.kw,date:k.text,line:l.full.slice(0,140)};}
  check.push({story:s.slug,ok:count===1&&found.date===s.date&&nk(found.kw)===nk(s.display||s.keyword),count,...(found||{})});}
const ok=untouched&&check.every(c=>c.ok);
return store({ok,applied:true,untouched,actions,check},{ok,applied:true,untouched,checked:check.length,bad:check.filter(c=>!c.ok).map(c=>c.story)});
})()"""

JS_UNDO = r"""(()=>{
const SINCE=0;
__CORE__
__EDREAD__
const ed=findEditor();
if(!ed)return store({ok:false,error:'no editor on this page'});
if(ed.commands&&typeof ed.commands.undo==='function'){const r=ed.commands.undo();return store({ok:!!r,via:'editor.commands.undo'});}
return store({ok:false,error:'this editor has no undo command; click inside the Index body and press ctrl+z once'});
})()"""

JS_VERIFY = r"""(()=>{
const SINCE=__SINCE__,WANT=__WANT__,DIGEST=__DIGEST__;
__CORE__
__LIVEREAD__
const paras=readLive();
if(!paras)return store({ok:false,error:'no post body on this page'});
const check=WANT.map(s=>{let f=null,count=0;for(const p of paras)for(const l of p.lines)for(const k of l.links)if(k.slug===s.slug){count++;f={kw:l.kw,date:k.text};}
  return {story:s.slug,ok:count===1&&f.date===s.date&&nk(f.kw)===nk(s.display||s.keyword),count,...(f||{})};});
const s=summarize(paras);const matchesDraft=JSON.stringify(s.digest)===JSON.stringify(DIGEST);
const ok=matchesDraft&&check.every(c=>c.ok);
return store({ok,matchesDraft,check,links:s.links,newest:s.newest},{ok,matchesDraft,checked:check.length,bad:check.filter(c=>!c.ok).map(c=>c.story),newest:s.newest});
})()"""

JS_READ = r"""(()=>{
const s=window.__dmfIdx;
if(typeof s!=='string')return 'NOTHING STORED: run the payload again on this page load';
return s.slice(__K__*__PART__,(__K__+1)*__PART__);
})()"""


def _slim(rows):
    return [{k: r.get(k) for k in ("keyword", "display", "newline", "date", "slug")} for r in rows]


def _ascii(s):
    """Escape everything past ASCII as \\uXXXX, valid in JS strings, regexes and comments."""
    out = []
    for ch in s:
        o = ord(ch)
        if o < 128:
            out.append(ch)
        elif o <= 0xFFFF:
            out.append("\\u%04x" % o)
        else:
            o -= 0x10000
            out.append("\\u%04x\\u%04x" % (0xD800 + (o >> 10), 0xDC00 + (o & 0x3FF)))
    return "".join(out)


def _fill(tpl, **vals):
    parts = {"__CORE__": JS_CORE, "__LIVEREAD__": JS_LIVEREAD, "__EDREAD__": JS_EDREAD}
    for k, v in parts.items():
        tpl = tpl.replace(k, v)
    vals.setdefault("PART", str(PART))
    for k, v in vals.items():
        tpl = tpl.replace(f"__{k}__", v)
    if re.search(r"__[A-Z_]+__", tpl.replace("__dmfIdx", "")):
        raise SystemExit("internal error: unfilled payload slot")
    return _ascii(tpl)


def _since(arg):
    if not arg:
        raise SystemExit("this payload needs --since YYYY-MM-DD (from the since command)")
    d = dt.date.fromisoformat(arg)
    return str(dkey(d)), json.dumps(d.isoformat())


def build_js(kind, path=None, since=None, letter=None, on=None, dry_run=False, part=None):
    if kind in ("live", "editor"):
        sk, si = _since(since)
        return _fill(JS_LIVE if kind == "live" else JS_EDITOR, SINCE=sk, SINCE_ISO=si)
    if kind == "block":
        sk, _ = _since(since)
        if not (letter and re.fullmatch(r"[A-Z]", letter)) or on not in ("live", "editor"):
            raise SystemExit("block needs --letter X (one capital) and --on live|editor")
        return _fill(JS_BLOCK, SINCE=sk, LETTER=json.dumps(letter), ON=json.dumps(on))
    if kind == "undo":
        return _fill(JS_UNDO)
    if kind == "read":
        if part is None or part < 0:
            raise SystemExit("read needs --part K (0 for the first part)")
        return _fill(JS_READ, K=str(part))
    if not path:
        raise SystemExit(f"js {kind} needs plan.json")
    data = json.load(open(path, encoding="utf-8"))
    sk, _ = _since(data["since"])
    if kind == "apply":
        if data.get("needs_url"):
            print("note: the plan still lists needs_url stories; they are not in this payload",
                  file=sys.stderr)
        return _fill(JS_APPLY, SINCE=sk, DRY="true" if dry_run else "false",
                     ADD=json.dumps(_slim(data["add"]), ensure_ascii=False))
    if kind == "verify":
        return _fill(JS_VERIFY, SINCE=sk,
                     WANT=json.dumps(_slim(data["add"] + data["staged"]), ensure_ascii=False),
                     DIGEST=json.dumps(data["digest_editor"]))
    raise SystemExit(f"unknown js kind {kind}")


# ---------------------------------------------------------------- cli

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    w = sub.add_parser("since")
    w.add_argument("--from", dest="start")
    w.add_argument("--newest")
    w.add_argument("--today")
    n = sub.add_parser("normalize")
    n.add_argument("raw")
    n.add_argument("-o")
    j = sub.add_parser("js")
    j.add_argument("kind", choices=["live", "editor", "apply", "undo", "block", "verify", "read"])
    j.add_argument("path", nargs="?")
    j.add_argument("--since")
    j.add_argument("--letter")
    j.add_argument("--on", choices=["live", "editor"])
    j.add_argument("--part", type=int)
    j.add_argument("--dry-run", action="store_true")
    jn = sub.add_parser("join")
    jn.add_argument("out")
    jn.add_argument("parts", nargs="+")
    jn.add_argument("--length", type=int, required=True)
    jn.add_argument("--hash", dest="digest", required=True)
    p = sub.add_parser("plan")
    p.add_argument("stories")
    p.add_argument("live")
    p.add_argument("editor")
    p.add_argument("--include", default="", help="comma-separated slugs: check rows the user confirmed are missing")
    p.add_argument("--exclude", default="", help="comma-separated slugs to leave out of this run")
    p.add_argument("-o")
    a = ap.parse_args()
    if a.cmd == "since":
        today = dt.date.fromisoformat(a.today) if a.today else eastern_today()
        start = dt.date.fromisoformat(a.start) if a.start else None
        print(json.dumps(window(today, start, a.newest), indent=1))
    elif a.cmd == "normalize":
        res = normalize(json.load(open(a.raw, encoding="utf-8")))
        text = json.dumps(res, indent=1, ensure_ascii=False)
        if a.o:
            open(a.o, "w", encoding="utf-8").write(text)
        print(f"{len(res['stories'])} stories, {len(res['skipped'])} skipped")
        for s in res["stories"]:
            flag = f"  issues={s['issues']}" if s["issues"] else ""
            print(_ascii(f"  {s['date']}  {s['keyword']}  ({s['title']}){flag}"))
        for s in res["skipped"]:
            print(_ascii(f"  skipped: {s['subject']}: {s['why']}"))
    elif a.cmd == "js":
        print(build_js(a.kind, a.path, a.since, a.letter, a.on, a.dry_run, a.part))
    elif a.cmd == "join":
        data = join(a.out, a.length, a.digest, a.parts)
        keys = ", ".join(list(data)[:6])
        print(f"joined {len(a.parts)} parts into {a.out} ({a.length} characters; keys: {keys})")
    elif a.cmd == "plan":
        res = plan(json.load(open(a.stories, encoding="utf-8")),
                   json.load(open(a.live, encoding="utf-8")),
                   json.load(open(a.editor, encoding="utf-8")),
                   _split(a.include), _split(a.exclude))
        if a.o:
            open(a.o, "w", encoding="utf-8").write(json.dumps(res, indent=1, ensure_ascii=False))
        print_plan(res)


if __name__ == "__main__":
    main()
