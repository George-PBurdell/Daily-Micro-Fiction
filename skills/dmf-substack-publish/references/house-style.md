# DMF Post Anatomy

What a published DMF post looks like, read off the live posts (CHIMP, 19 Nov
2026; Letters from the Sky, 20 Nov 2026) and the editor's settings panel. This
file is the authority for the post's shape. Prose style inside the story
belongs to `dmf-story`.

## Fields

| Field | House value | Notes |
| --- | --- | --- |
| Title | The story's title, title case | Two to four words is the norm. No quotes, no trailing period. An arc episode takes its own title, with no "Part II" or shared marker (the editor's decision, 24 Nov 2026). |
| Subtitle | `<Keyword> \| <Model>` | `<Keyword>` is the topic in title case. `dmf-index-update` reads the text before ` \| ` and files it on the Index page by its `references/index-format.md`. |
| Subtitle, automated path | `<Keyword> \| <Model> (automated)` | Every story whose prompt came from `dmf-story-brief` rather than the editor's hand. |
| Model | The model that drafted the story, as marketed | `Opus 5.5`, `Fable 5.2`. Name the drafting model, which is the one running `dmf-story`. |
| Byline | George P. Burdell | The account default. Never change it. |
| Audience | Everyone | The default. Paid tiers are off for the publication. |
| Section | Daily Micro Fiction | Two sections carry this name; use the first. A post with no section cannot be scheduled. |
| Tags | None | Not used by recent posts. |
| Delivery | Send via email and the Substack app | The default; leave it on. |
| Email header / footer | Untouched | The publication's defaults apply. |

## Body

- The story text, one paragraph per block, and nothing before it. No epigraph,
  no "a story by," no model disclosure in the body; the subtitle carries that.
- Curly quotes and apostrophes throughout, matching every published post.
  `scripts/build_payloads.py` converts straight ones.
- Italics where the draft marks `*text*`: interior speech, a quoted document
  title, an on-screen line. No bold, no headings.
- **No links, with one exception:** the credit link on the first mention of an
  `[external]` roster character, which `dmf-story` writes into the draft as
  `[Name](url)`. Today that is only Claudia, linked to
  `https://claudia.gallery/claudia/`. It stays a plain inline link on her
  name: no credit sentence, no footnote, nothing after the Share button.
- Bracketed system lines, as in CHIMP, stay as plain paragraphs.
- **Forms.** A draft written in one of `dmf-story`'s forms (`forms.md`) keeps
  its layout as plain paragraphs: `SPEAKER:` lines, ALL-CAPS section titles,
  numbered paragraphs opening `1.`, italic date or sender lines, a `NOTES`
  line and bracketed note numbers. Each is one block, so the paragraph count
  `build_payloads.py check` reports includes them, and italic header lines
  count toward the italic total. Nothing else changes: no bold, headings,
  lists, tables or monospace.
- **No spark credit** (the editor's decision, 24 Nov 2026). A story built from
  an outside spark (a comic, a post, a paper) carries no credit line; the idea
  is the only thing it takes.
- After the last paragraph, exactly two blocks: a plain divider (`<hr>`), then a
  **Share post** button whose label reads **Share**. Nothing after the button.

## Cover

The social preview image, made in ChatGPT by `references/cover-image.md`: a
bright painting of the story's key scene with the title set across the middle
in white, squared, glowing sans-serif capitals and "DAILY MICRO FICTION" in
small, widely tracked capitals near the bottom. Every cover carries its title.
Substack shows the image as the post thumbnail in lists, the email header image
and the share card.

## Schedule

- **Slot:** 8:00 AM Eastern, one story per calendar day. Published posts land
  at 8:01 to 8:03 because the send runs a minute or two after the scheduled
  time.
- **Next open slot:** the first day, from tomorrow on, with no post published
  that day and none in the Scheduled tab for it. Today's slot counts as taken
  once anything has published today.
- **Date convention:** a post carries the date of the day it was intended for.
  The scheduled date is that date.
- **Time zone:** the dashboard shows `Time zone: EST`; enter 08:00 AM as shown
  and the post goes out at 8:00 Eastern.
