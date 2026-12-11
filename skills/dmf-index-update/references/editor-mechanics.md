# Index Editor Mechanics

Pages, selectors, payloads and failure modes for editing the Index through
Claude in Chrome, as observed on 18 and 22 Nov and 2 Dec 2026. When the editor changes,
update this file in the same edit as `SKILL.md` and bump the version.

## Hosts and pages

| Purpose | URL |
| --- | --- |
| Public Index | `https://www.dailymicrofiction.com/p/index` |
| Index editor | `https://www.dailymicrofiction.com/publish/post/177115133` |

Use the `www` host for every path; the bare custom domain returns Not Found for
`/publish` paths. The editor's tab title reads `Editing " " - Substack` and its
social preview reads "The DMF Index". If the editor URL stops opening the
Index (a 404, another post, or `js editor` returning `ok:false`), open the
public Index while signed in and use the page's own edit control, or find "The
DMF Index" on the dashboard's Published list; record the new id here in the
same edit.

## Browser and sign-in

- Claude in Chrome, in the user's own Chrome, which is signed in to Substack.
  The cloud browser met Substack's reCAPTCHA on 17 Nov 2026 and is no route.
- Get tab context once, then work in tabs this run creates.
- If `list_connected_browsers` shows no browser, or the extension does not
  answer, stop and ask the user to open Chrome with the Claude extension.
- A sign-in form or robot check on either page is a stop for the user. The
  skill does not sign in or work a check.

## Reading the pages

- The live page body is `.body.markup` (fallback `.available-content`).
  `js live` walks its paragraphs and `<br>`s.
- The editor is a tiptap editor. A `.ProseMirror` element carries it as
  `.editor`, with `.state`, `.view`, `.schema` and `.commands`. Other fields on
  the page can carry small editors of their own, so the payloads take the one
  with the largest document. The Index document is 20-plus paragraphs, one per
  letter; inline nodes are `text` (with a `link` mark on dates, `bold` on the
  letter) and `hardBreak`. Its schema's marks include `link`, `bold` and
  `italic`.
- Page code returns counts, keywords, dates, slugs and digests. Long URL
  strings come back from the extension as `[BLOCKED: Cookie/query string
  data]`, so the payloads leave full URLs out.
- Substack's `/api/v1/...` endpoints stay uncalled, signed in or not. A 22 Nov
  2026 run called one, which `dmf-substack-publish`'s invariants forbid; the
  newsletter carries every URL this skill needs.

## Reading results

`javascript_tool` cuts a result at about 1,000 characters and appends
`[TRUNCATED]` (2 Dec 2026: the live and editor reads ran 1,318 and 1,274
characters, the read after an insert 2,260). So every payload keeps its full
result in the page as `window.__dmfIdx`, escaped to ASCII, and returns:

- the JSON itself when it is 900 characters or less; or
- `{"stored": true, "length", "parts", "hash", "summary"}`. The summary says
  whether the payload worked (`ok`, `error`, `untouched`, `bad` and the like),
  which is often all a step needs.

To rebuild a stored result, run `js read --part K` for `K` from 0 to
`parts - 1` on the same page load (a reload or navigation empties
`window.__dmfIdx`, and `js read` then answers `NOTHING STORED`). Save each
part's text exactly as returned, one file per part, leaving out the
`Tab Context` lines the tool appends after it. Then

    python scripts/index_tool.py join live.json --length N --hash H part0.txt part1.txt

checks the length and the hash before it writes the JSON. A mismatch names the
part sizes; re-read the part that is not 900 characters long (the last may be
shorter). Payloads print ASCII only, so they paste unchanged.

## The window and the draft comparison

Every read in a run takes the same `--since` day, from `index_tool.py since`.

- **Entries** dated on or after that day come back as `[keyword, date, slug,
  letter]`, for matching stories against the page.
- **Digests:** in each letter block, every line is reduced to its text with
  the window's own date links taken out (each with one separating comma), and
  a line left with no links is dropped. The block's lines are hashed together
  and sent as `"hash/lines"`.
  `plan` compares the live and editor digests letter by letter; a difference
  is a `draft_diff`.
- A `draft_diff` means the draft holds something the live page lacks outside
  this window's entries: usually the user's own unpublished edit, or entries
  a stage-only run left from an older window. `js block --letter X --since D
  --on live` (on the public page) and `--on editor` (in the editor) return
  that block's reduced lines, to show side by side.
- The comparison covers the letter blocks. Edits to the intro paragraph, and
  a keyword change on a line that holds only window dates, fall outside it.

## Inserting

`js apply` builds every insertion from the live editor state, applies them in
one transaction (highest position first, so earlier positions stay valid) and
dispatches it through `editor.view`. This is the editor's own input path: it
autosaves and undoes as one step. The payload re-reads the editor afterwards
and reports `untouched` (every digest unchanged) and a `check` row per story.
Typing and the toolbar's link dialog also work (18 Nov 2026) but take a dozen
clicks per entry and serve as the fallback only.

To roll an insertion back, run `js undo`, which calls the editor's own undo
command. If it reports no undo command, click inside the Index body and press
`ctrl+z` once. Either way, re-read with `js editor` and compare with the
earlier `editor.json`.

After an insertion, the header button cycles **Saving...** → **Saved**. Wait for
**Saved** before reading the editor again or publishing.

## Publishing

The header shows a greyed **Continue** while the draft matches the live page,
and **Update** once it differs (2 Dec 2026); a new post shows **Continue**
throughout. Find **Update** with `find` and click it.

The **Publish** dialog for the Index, as read on 22 Nov 2026:

    Publish | Who can see your full post | Everyone | Anyone who visits |
    Subscribers only | ... | Paid subscribers only | Turn on paid subscriptions |
    Social preview | The DMF Index | A living anthology of AI-written stories. |
    dailymicrofiction.com | Edit | Text Analysis | Scan for AI text |
    Disable AI detection | Cancel | Update now

Read the dialog's text before pressing anything:

1. Audience **Everyone** selected; leave it.
2. No email, send or notify option anywhere in the dialog.
3. The footer button reads exactly **Update now**.

All three hold: locate **Update now** with `find` and press it. Any of them fails: press **Cancel**, leave the draft staged,
report what the dialog showed. A button whose label contains **Send** is
never pressed.

A successful update takes the tab to the public `/p/index`, freshly loaded
(2 Dec 2026); run `js verify` there. The public page can lag a few seconds
behind.

## Failure modes

| Symptom | Cause | Action |
| --- | --- | --- |
| `js editor` returns `no editor on this page` | Editor still loading, or signed out | Wait two seconds and retry once; a sign-in form is a stop |
| `js editor` returns `the first letter block is ...` | The document starts somewhere other than A | Check the page; a missing A block is a stop |
| `js apply` returns `already linked in the editor` | An earlier stage run inserted it | Re-plan; the story is `staged` |
| `js apply` returns `ok:false` with `untouched:false` | The insertion touched more than the window's entries | `js undo`, re-read, stop and report |
| `draft_diff` in the plan | The draft differs from the live page outside the window | Show both sides with `js block`; publish only with the user's yes to those lines |
| `js verify` returns `matchesDraft:false` | The page did not take the whole draft, or it lags | Wait ten seconds, reload, verify again; a second miss is reported |
| A native alert appears | Not seen on the Index so far | The alert blocks later commands and stays out of screenshots; read the console for `error`, ask the user to dismiss it, stop |
| A result ends in `[TRUNCATED]` | A payload from before v3.0, or a result read some way other than `js read` | Run the payload again and read its parts |
| `join` reports a length or hash mismatch | A part was cut or changed while copying | Re-read that part with `js read --part K`; save it exactly as returned |
| `js read` answers `NOTHING STORED` | The page reloaded or navigated since the payload ran | Run the payload again, then read its parts |
| `js apply` dry run returns `near an existing line` | The new keyword resembles a line in its block | The user decides: join that line (`display`) or a new line (`newline`) |
| Commands time out after a click | The tab is busy | Open a fresh tab and check the page before any second click |
