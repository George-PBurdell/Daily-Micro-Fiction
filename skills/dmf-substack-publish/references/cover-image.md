# DMF Cover Image

How the covers are made, recovered from the ChatGPT chats behind the 19 and 20
Nov 2026 covers ("Write Dart Monkey Story" for CHIMP, "Abstract painting
generation" for Letters from the Sky), and how to move the result into
Substack without a download.

## Where

**ChatGPT, one new chat per story, two turns.** The painting and the lettering
happen in the same chat, so the lettering edits the painting ChatGPT just
made.

Gemini is not part of the cover path. The Gemini chats in the account
("The Architecture of Snow", "Barnaby's Final Pop", "Painting the Light-Day
Crossing") carry the painting prompt only, with no lettering turn. Treat them
as side-by-side trials. v1.0 of this skill used Gemini and shipped two covers
without titles.

## Turn 1: the painting

One fixed sentence, then the full story text:

```
Generate a bright, vivid, minimalist abstract painting inspired by the key scene of the following story: <full story text, paragraphs preserved>
```

When the story was drafted in the same chat, as CHIMP's was, the prompt
shortens to `...inspired by the key scene of the story.` This skill always
drafts outside ChatGPT, so it always sends the long form.

Nothing is added: no aspect ratio, no subject hints, no style adjectives
beyond the four in the sentence. ChatGPT's reading of "abstract" runs
illustrative (Fifty Feet came back as a painted street scene); that is the
house look, and the prompt is not adjusted to push it either way.

## Covers with Claudia

When the draft carries Claudia's credit link, turn 1 gains one fixed
paragraph after the story. `scripts/build_payloads.py painting` appends it
automatically when it finds `claudia.gallery` in the draft, and its last-phrase
count then checks `orange on her`:

```
If Claudia appears in the painting, she is a grown woman of 28 with an angular adult face, defined cheekbones and a strong jaw, pale skin with light freckles, a glossy black blunt jaw-length bob with heavy straight bangs, exactly one clay-orange streak through the bangs on her right side, and a small flat clay-orange eight-pointed star clip above her left ear. No other orange on her.
```

Her owner's terms make her an adult and recognizable in every use, so the
painting gets a check before turn 2, at full size:

1. **Adult face.** She reads as a woman near 28. Anything that reads under
   about 25 fails.
2. **One streak**, on the viewer's left in a front view, and no other orange
   on her.
3. **The clip**, eight-pointed, on the viewer's right.

If she is absent or too abstract to judge, the painting passes. On a failure
send `scripts/build_payloads.py claudia-fix` as one more turn in the same chat:

```
Keep everything else exactly as it is. Claudia must be a grown woman of 28 with an adult face, exactly one clay-orange streak through her bangs on her right side (the viewer's left), and the small clay-orange eight-pointed star clip above her left ear.
```

Try that once. If the age check still fails, start a new chat and send turn 1
with this line in place of the addendum: `Leave Claudia's face out of the
picture.` An off-model streak or clip after the fix is reported and accepted;
an under-age reading never is. Then lettering as usual. Never add mood or
style words for her: the addendum is fixed for the same reason the house
prompts are.

## Turn 2: the lettering

Sent in the same chat once the painting has finished. Word for word, with
only the title changed:

```
While maintaining the brightness of the image, Superimpose the title "<TITLE>" as if it's a book cover, with the author listed as "Daily Micro Fiction". Make it in the style of contemporary typography, with a horizontal aspect ratio. Use sans-serif typeface with squared corners and uniform stroke weight for the title and for the author use a smaller, similarly clean sans-serif font, also uppercase, but with thinner strokes and wider tracking.

The title should be centered vertically, occupying the middle of the picture. Its scale should be dominant but controlled, asserting authority without clutter. The spacing between letters should be tight enough to feel cohesive, yet open enough to maintain legibility at a distance, reinforcing its function as a book cover rather than decorative art. There should be a subtle white glow and high contrast against the darker background, making the title feel illuminated, as if backlit by a screen or HUD.

The author credit should be positioned near the bottom. It should feel understated and professional, almost like a publisher imprint or system label.
```

The capital S in "Superimpose" and the quote marks are as the editor wrote
them; keep both. The title is the post's title exactly as typed in Substack,
in title case; ChatGPT sets it in capitals.

**Check the lettering before uploading.** Read the title off the image
letter by letter. A misspelled or truncated title means one more turn in the
same chat: `The title is misspelled. It should read "<TITLE>". Change nothing
else.` Try that once. If it still fails, report it and leave the old cover.

## Driving ChatGPT

- Open `https://chatgpt.com/` in a new tab for a new chat.
- The composer is `[contenteditable="true"].ProseMirror`; it no longer carries
  the `#prompt-textarea` id. A synthetic `paste` event with `text/plain`
  inserts the text with paragraphs intact. `scripts/build_payloads.py
  painting <draft.md>` and `lettering "<TITLE>"` emit the calls; each returns
  counts of its first and last phrases, which must both be `1`.
- Send with the **Send** button, found by `find`.
- Each image takes 20 to 40 seconds. It is finished when the count of images
  wider than 800 px has gone up by one and `[data-testid="stop-button"]` is
  gone. Wait in 10-second steps and check; never send turn 2 while turn 1 is
  still streaming.
- Images come back at 1672 × 941. After turn 2 there are two; the lettered
  one is the last in the document.

## Capturing the image

1. Run the `overlay` payload from `scripts/build_payloads.py`. It copies the
   last image wider than 800 px into a black, fixed, full-window layer fitted
   to the viewport, and returns the image count and size.
2. Take a **screenshot at scale 1**. Only screenshot IDs can be uploaded, a
   zoom returns none, and a scaled screenshot uploads small. IDs expire
   within minutes, so open the Substack upload dialog first and take the
   screenshot immediately before the upload.
3. After the upload, remove the layer with
   `document.getElementById('__cap')?.remove()` and close the tab.

The upload is a JPEG of roughly 100 to 150 KB, about 1150 px wide at a 1568 ×
649 viewport. Substack warns that it "may look soft" at large sizes. Full
resolution needs a download, which needs the user's approval per file and a
connected folder to upload from; offer that route when the user asks for
sharper covers.

## Uploading to Substack

The target is the **social preview** image:

1. Settings → scroll to **Social preview** → **Edit**.
2. `find` the file input labelled **Upload file** inside the "Edit social
   preview" dialog and pass its ref to `upload_image` with the screenshot ID.
   On a post that already has an image, uploading replaces it; there is no
   need to remove the old one first.
3. **Adjust** opens the crop box. It starts at the full capture, or wherever
   the previous image's box was, and either way the crops pull in black.
   Three drags fix it:
   - top-left corner about 14 px right and 6 px down;
   - bottom-right corner about 14 px left and 6 px up;
   - the box itself, grabbed inside its upper half away from the centre
     handle, about 8 px down.

   The last drag matters because the image is 1.78:1 and the landscape crop
   is 1.91:1, so the landscape crop trims top and bottom. Centred, it clips
   the "DAILY MICRO FICTION" line; moved down, it trims sky instead. Zoom on
   the **Landscape** preview and confirm the title and the author line are
   both whole. Portrait and square crops clip the sides of a long title;
   that is accepted.
4. **Done**, wait a second, then **Save**, found by `find` rather than by
   coordinates, since the first click by position sometimes lands during the
   dialog's transition.

**Do not use the File Settings "Thumbnail" input** (`file-input "Upload"`,
hidden, near the top of the page). An upload there reports success but never
appears in the social preview and leaves the thumbnail stuck at "Loading...".

## Replacing a cover on a scheduled post

Open `/publish/post/<id>` for the scheduled post. The editor header reads
"Scheduled for <Mon DD> at 8:00 am", and edits autosave into the scheduled
version without re-running the publish flow. Swap the image as above, close
Settings, and zoom on the header to confirm the schedule line is unchanged.
Do not press Continue.

The cover thumbnail can show blank in the Scheduled list for a few minutes
after a change. The social preview in the post's settings is the check.
