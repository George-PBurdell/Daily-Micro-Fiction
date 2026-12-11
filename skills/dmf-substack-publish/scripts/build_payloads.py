#!/usr/bin/env python3
"""Build the JavaScript payloads dmf-substack-publish runs in the browser.

Usage:
    python scripts/build_payloads.py body      <draft.md>   # Substack body paste
    python scripts/build_payloads.py painting  <draft.md>   # ChatGPT turn 1
    python scripts/build_payloads.py lettering "<TITLE>"    # ChatGPT turn 2
    python scripts/build_payloads.py claudia-fix            # Claudia cover repair
    python scripts/build_payloads.py overlay                # full-window capture
    python scripts/build_payloads.py check     <draft.md>   # counts to verify against

The draft is plain text: paragraphs separated by blank lines, *single
asterisks* for italics, straight or curly quotes, and at most a few markdown
links, [text](https://...), which is how dmf-story writes the credit link on an
[external] character's first mention. A draft carrying Claudia's credit link
gets the Claudia addendum appended to its painting prompt automatically. Output goes to stdout; pass
it to javascript_tool unchanged. The prompt wording lives here and in
references/cover-image.md; change both in the same edit.
"""
import html
import json
import re
import sys

PAINTING_PROMPT = (
    "Generate a bright, vivid, minimalist abstract painting inspired by the "
    "key scene of the following story: "
)

LETTERING_PROMPT = (
    "While maintaining the brightness of the image, Superimpose the title "
    "\u201c{title}\u201d as if it\u2019s a book cover, with the author listed as "
    "\u201cDaily Micro Fiction\u201d. Make it in the style of contemporary "
    "typography, with a horizontal aspect ratio. Use sans-serif typeface with "
    "squared corners and uniform stroke weight for the title and for the author "
    "use a smaller, similarly clean sans-serif font, also uppercase, but with "
    "thinner strokes and wider tracking.\n\n"
    "The title should be centered vertically, occupying the middle of the "
    "picture. Its scale should be dominant but controlled, asserting authority "
    "without clutter. The spacing between letters should be tight enough to "
    "feel cohesive, yet open enough to maintain legibility at a distance, "
    "reinforcing its function as a book cover rather than decorative art. There "
    "should be a subtle white glow and high contrast against the darker "
    "background, making the title feel illuminated, as if backlit by a screen "
    "or HUD.\n\n"
    "The author credit should be positioned near the bottom. It should feel "
    "understated and professional, almost like a publisher imprint or system "
    "label."
)

CHATGPT_COMPOSER = "[contenteditable=\"true\"].ProseMirror"

LINK = re.compile(r"\[([^\]]+)\]\((https?://[^)\s]+)\)")
CLAUDIA_URL = "claudia.gallery"

# Appended to turn 1 when the draft carries Claudia's credit link. Fixed text,
# like the two house prompts: change it here and in references/cover-image.md
# in the same edit. Her owner's terms require an adult, recognizable Claudia.
CLAUDIA_ADDENDUM = (
    "If Claudia appears in the painting, she is a grown woman of 28 with an "
    "angular adult face, defined cheekbones and a strong jaw, pale skin with "
    "light freckles, a glossy black blunt jaw-length bob with heavy straight "
    "bangs, exactly one clay-orange streak through the bangs on her right side, "
    "and a small flat clay-orange eight-pointed star clip above her left ear. "
    "No other orange on her."
)

CLAUDIA_FIX = (
    "Keep everything else exactly as it is. Claudia must be a grown woman of "
    "28 with an adult face, exactly one clay-orange streak through her bangs "
    "on her right side (the viewer's left), and the small clay-orange "
    "eight-pointed star clip above her left ear."
)


def strip_links(text):
    """[text](url) -> text, for prompts and counts."""
    return LINK.sub(r"\1", text)


def read_paragraphs(path):
    text = open(path, encoding="utf-8").read().strip()
    return [p.strip() for p in re.split(r"\n\s*\n", text) if p.strip()]


def curl(text):
    """Straight quotes to typographic, matching the published posts."""
    text = text.replace("'", "\u2019")
    text = re.sub(r'(^|[\s(\[\u2014])"', "\\1\u201c", text)
    return text.replace('"', "\u201d")


def body_html(paras):
    out = []
    for p in paras:
        links = []

        def hold(m):
            links.append((m.group(1), m.group(2)))
            return f"\x00{len(links) - 1}\x00"

        p = LINK.sub(hold, p)
        p = html.escape(curl(p), quote=False)
        p = re.sub(r"\*(.+?)\*", r"<em>\1</em>", p)
        for i, (text, url) in enumerate(links):
            a = (f'<a href="{html.escape(url, quote=True)}">'
                 f"{html.escape(curl(text), quote=False)}</a>")
            p = p.replace(f"\x00{i}\x00", a)
        out.append(f"<p>{p}</p>")
    return "".join(out)


def body_js(paras):
    return (
        "const eds=[...document.querySelectorAll('.ProseMirror')];"
        "const body=eds[eds.length-1];body.focus();"
        "const dt=new DataTransfer();"
        f"dt.setData('text/html',{json.dumps(body_html(paras))});"
        "dt.setData('text/plain','x');"
        "body.dispatchEvent(new ClipboardEvent('paste',"
        "{clipboardData:dt,bubbles:true,cancelable:true}));"
        "'pasted; verify with the check snippet'"
    )


def chatgpt_paste_js(text, first, last):
    """Paste plain text into a fresh ChatGPT composer and count two phrases."""
    return (
        f"const el=document.querySelector('{CHATGPT_COMPOSER}');el.focus();"
        "const dt=new DataTransfer();"
        f"dt.setData('text/plain',{json.dumps(text)});"
        "el.dispatchEvent(new ClipboardEvent('paste',"
        "{clipboardData:dt,bubbles:true,cancelable:true}));"
        "await new Promise(r=>setTimeout(r,800));const t=el.innerText;"
        f"[(t.match(/{re.escape(first)}/g)||[]).length,"
        f"(t.match(/{re.escape(last)}/g)||[]).length,t.length].join(',')"
    )


def painting_js(paras):
    story = [curl(strip_links(p)).replace("*", "") for p in paras]
    text = PAINTING_PROMPT + "\n\n".join(story)
    last = " ".join(story[-1].split()[-3:])
    if any(CLAUDIA_URL in p for p in paras):
        text += "\n\n" + CLAUDIA_ADDENDUM
        last = "orange on her"
    return chatgpt_paste_js(text, "Generate a bright", last)


def lettering_js(title):
    return chatgpt_paste_js(LETTERING_PROMPT.format(title=title),
                            "While maintaining", "system label")


OVERLAY_JS = (
    "const imgs=[...document.querySelectorAll('img')].filter(i=>i.naturalWidth>800);"
    "const im=imgs[imgs.length-1];"
    "const c=document.createElement('div');c.id='__cap';"
    "c.style.cssText='position:fixed;inset:0;background:#000;z-index:2147483647;"
    "display:flex;align-items:center;justify-content:center';"
    "const i2=document.createElement('img');i2.src=im.currentSrc||im.src;"
    "i2.style.cssText='max-width:100vw;max-height:100vh;object-fit:contain';"
    "c.appendChild(i2);document.body.appendChild(c);"
    "[imgs.length,im.naturalWidth,im.naturalHeight].join('x')"
)


def check(paras):
    italics = sum(len(re.findall(r"\*(.+?)\*", strip_links(p))) for p in paras)
    links = sum(len(LINK.findall(p)) for p in paras)
    words = sum(len(strip_links(p).split()) for p in paras)
    opening = " ".join(strip_links(paras[0]).split()[:4])
    return (f"paragraphs={len(paras)} italics={italics} links={links} "
            f"words={words} opening='{opening}'")


def main(argv):
    modes = {"body", "painting", "lettering", "overlay", "check", "claudia-fix"}
    if len(argv) < 2 or argv[1] not in modes:
        sys.exit(__doc__)
    mode = argv[1]
    if mode == "overlay":
        print(OVERLAY_JS)
        return
    if mode == "claudia-fix":
        print(chatgpt_paste_js(CLAUDIA_FIX, "Keep everything", "left ear"))
        return
    if len(argv) < 3:
        sys.exit(f"{mode} needs an argument\n\n{__doc__}")
    if mode == "lettering":
        print(lettering_js(argv[2]))
        return
    paras = read_paragraphs(argv[2])
    print({"body": body_js, "painting": painting_js, "check": check}[mode](paras))


if __name__ == "__main__":
    main(sys.argv)
