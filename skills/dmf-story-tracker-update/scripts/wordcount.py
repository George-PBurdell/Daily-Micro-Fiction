"""Word count for DMF newsletter bodies.

Reproduces the figure the publication's archive reports. Derived and verified
against six entries whose archive counts were already recorded; see
references/word-count.md.

Rule: split on whitespace, hyphens, en/em dashes and colons, then drop tokens
carrying no alphanumeric character. Apostrophes do not split.
"""

import re
import sys

_SPLIT = re.compile(r"[\s\-–—:]+")
_ALNUM = re.compile(r"[0-9A-Za-zÀ-ɏ]")

_STRIP_HEAD = re.compile(r"^\s*View this post on the web at\s+\S+\s*", re.I)
_STRIP_TAIL = re.compile(r"\n\s*Unsubscribe\s+https://substack\.com/redirect/.*\Z", re.S | re.I)
_STRIP_INLINE = re.compile(r"\[\s*https?://\S+\s*\]")


def strip_email(body):
    """Remove the newsletter chrome from a plaintext email body."""
    text = _STRIP_HEAD.sub("", body)
    text = _STRIP_TAIL.sub("", text)
    text = _STRIP_INLINE.sub("", text)
    return text.strip()


def count(text):
    """Count words in already-stripped story text."""
    return len([t for t in _SPLIT.split(text.strip()) if _ALNUM.search(t)])


def count_email(body):
    """Strip newsletter chrome, then count."""
    return count(strip_email(body))


def calibrate(cases):
    """cases: iterable of (label, body_or_text, expected). Returns (ok, rows)."""
    rows = []
    ok = True
    for label, text, expected in cases:
        got = count_email(text)
        rows.append((label, got, expected, got - expected))
        ok = ok and got == expected
    return ok, rows


if __name__ == "__main__":
    for path in sys.argv[1:]:
        with open(path, encoding="utf-8") as fh:
            print(path, count_email(fh.read()))
