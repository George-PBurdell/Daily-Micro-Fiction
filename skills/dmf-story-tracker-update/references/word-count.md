# The word-count rule

The Word Count column holds the figure the publication's own archive reports.
For entries built from the newsletter, that figure has to be reproduced rather
than approximated, or the column stops being comparable across rows.

## The rule

Split the story body on **whitespace, hyphens, en dashes, em dashes and
colons**, then discard any token carrying no alphanumeric character.

    tokens = re.split(r"[\s\-–—:]+", text.strip())
    count  = len([t for t in tokens if re.search(r"[0-9A-Za-zÀ-ɏ]", t)])

Apostrophes do **not** split, curly or straight. `people's` is one word.

`scripts/wordcount.py` is the implementation. Import `count`, do not re-derive
it.

## What to strip before counting

1. The first body line, `View this post on the web at <URL>`.
2. Everything from `Unsubscribe https://substack.com/redirect/` onward.
3. Inline link artifacts the email renderer leaves in the prose, in the form
   `[ https://substack.com/redirect/... ]`. These sit inside sentences where the
   published post shows a hyperlink, and they inflate the count if left in.

Keep everything else the story shows, including a leading version line or
dateline when the story's form is a document rather than a scene.

## Calibrating, every session

Do this before writing any row. It is a gate, not a formality.

1. Pick every email in the pull window whose story already has an archive word
   count in the sheet. Starting the enumeration one day early guarantees at
   least one.
2. Strip and count each with `scripts/wordcount.py`.
3. Compare against the sheet.

Exact agreement is the expected result. The rule reproduced six entries exactly
on 24 Aug 2026:

| Date | Title | Sheet | Rule |
| --- | --- | --- | --- |
| 2026-07-25 | A Green Dog, or a Horse | 435 | 435 |
| 2026-07-26 | 43 Steps | 646 | 646 |
| 2026-07-28 | [sic] | 737 | 737 |
| 2026-07-29 | Black Box | 872 | 872 |
| 2026-07-30 | Pace | 669 | 669 |
| 2026-07-31 | The Eighth Shelf | 1001 | 1001 |

A discrepancy of a word or two means something was left in or taken out of the
body. Fix the stripping and re-run. Do not write rows against a rule that has
not reproduced a known figure in this session.

## Why the rule looks like this

Each element was forced by a specific miss during derivation, and each is worth
keeping:

- **Hyphens split.** `43 Steps` came in four words short until `left-handed` and
  three instances of `forty-three` counted as two each.
- **Colons split.** `A Green Dog, or a Horse` came in short until `6:40` and
  `7:04` counted as two each.
- **En and em dashes split.** `[sic]` needed `Erdős–Turán` to count as two.
- **Punctuation-only tokens drop.** `Black Box` ran six long until the six
  standalone `·` characters in its fragmented passages stopped counting as
  words.

## Sanity band

DMF stories run 500 to 1,000 words, with occasional outliers. A count outside
400 to 1,200 deserves a second look at the stripping before it goes in the
sheet. Genuine outliers exist: `Within Tolerance` is a novelette and
`Her Thoughts` publishes a reasoning transcript, and the Summary sheet reports
an average both with and without entries over 2,000 words.
