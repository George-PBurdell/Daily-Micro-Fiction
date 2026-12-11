# Substack Editor Mechanics

Selectors, payloads and failure modes for driving the Substack editor through
Claude in Chrome, as observed 20 Nov 2026. When the editor changes, update this
file in the same edit as `SKILL.md` and bump the version.

## Hosts and pages

| Purpose | URL |
| --- | --- |
| New post | `https://www.dailymicrofiction.com/publish/post?type=newsletter` |
| Scheduled list | `https://www.dailymicrofiction.com/publish/posts/scheduled` |
| Published list | `https://www.dailymicrofiction.com/publish/posts/published` |
| A published post | `https://www.dailymicrofiction.com/p/<slug>` |

The bare `dailymicrofiction.com/publish/...` returns a plain "Not Found". Use the
`www` host for every dashboard path. Opening a new-post URL creates a draft
immediately and redirects to `/publish/post/<id>`.

## Reading the site

Fetching Substack's JSON endpoints (`/api/v1/...`) from page JavaScript is
refused by the session's permission checks, even when signed in. Read
everything from the dashboard and the post pages through `get_page_text`,
`find` and screenshots.

JavaScript results that contain URLs or long strings can come back as
`[BLOCKED: Cookie/query string data]`. Return counts, tag names and short
slices instead, and strip URLs with `.replace(/https?:[^"]*/g,'URL')` when you
need attributes.

## Title and subtitle

`find` returns `textbox "title"` and `textbox "Add a subtitle..."`. Click each
and type. Typing gives the same result as the editor's own input and triggers
the autosave.

## Body

The body is the last `.ProseMirror` on the page. Paste formatted HTML into it
by dispatching a `ClipboardEvent('paste')` whose `DataTransfer` carries
`text/html`; the editor's own paste handler builds the paragraphs and keeps
`<em>`. `scripts/build_payloads.py body` emits the whole call.

The call's return value is unreliable, since it runs before the editor
re-renders. Verify afterwards with the snippet below, which picks the editor
with the most paragraphs:

```js
const b=[...document.querySelectorAll('.ProseMirror')].sort((a,c)=>c.querySelectorAll('p').length-a.querySelectorAll('p').length)[0];
[b.querySelectorAll('p').length, b.querySelectorAll('em').length, b.querySelectorAll('a[href]').length, (b.innerText.match(/<first five words>/g)||[]).length].join(',')
```

Expect the draft's paragraph count, its italic count, its link count (from
`build_payloads.py check`; 0 unless an `[external]` character appears) and
`1`. A link count of 0 when the draft had one means the paste dropped the
link: select the name and add it with the editor's link button.

## Divider and Share button

With the cursor in the last paragraph, press `ctrl+End` then `Return`.

- **More** (toolbar, far right) → **Divider**.
- **Button** → **Share post**. The button's label is **Share**. "Share post w/
  caption" and "Share publication" are the wrong blocks.

The editor leaves an empty paragraph after the button. One `BackSpace` removes it
and selects the button, without deleting it. Do not press anything else while
the button is selected. Check the last three blocks:

```js
[...b.children].slice(-3).map(e=>e.tagName+'.'+(e.className||'')).join(' | ')
```

Expect `P. | HR. | P.button-wrapper ...`.

## Settings panel

The **Settings** button sits bottom right of the editor. The panel holds audience,
**This post belongs in...**, tags, test email, the secret draft link, **Social
preview** and SEO options, closed with **Done**.

**Section.** The section control is a native `<select>`
(`combobox "Choose a section..."`). Clicking an option in the rendered list does
not register. Set it with `form_input` and the value `Daily Micro Fiction`.
A **Save / Cancel** pair then appears under the select; click **Save**, and
zoom to confirm the select still reads Daily Micro Fiction. The editor's own "Choose a section" button above the title
updates to match.

## Publish dialog

**Continue** (top right) opens **Publish**, which repeats audience, section and
social preview, then Delivery, Scheduling and Text Analysis.

- The footer button reads **Send to everyone now** until scheduling is ticked.
  Clicking it sends the post at once. It is never part of this skill.
- **Opening the dialog.** After closing Settings with **Done**, wait a second
  and find **Continue** by `find`. A click by position during the panel's close
  transition is swallowed and the dialog does not open (observed 20 Nov 2026).
- Tick **Schedule time to email and publish**. A `datetime-local` field appears,
  prefilled with tomorrow at the current minute, with `Time zone: EST` under it.
- **Set the date with `form_input`.** `find` returns it as a textbox whose name
  is its current value (`2026-11-21T11:00`). Pass `2026-11-23T08:00`. This
  updates the field, the zone label and the footer button in one step.
- **Typing is the fallback.** Clicking the month segment and typing
  `MMDDYYYY0800A` produced `12/31/0260 08:00 AM` on 20 Nov 2026, with the zone
  label reading `GMT-4:56:02` (the local mean time the browser uses for year
  260) and the button reading **Send to everyone in a few seconds**. If typing
  is used, check the year before anything else.
- Move the mouse off the field and zoom on it before confirming. Three checks,
  all required: the date and `08:00 AM`; the zone label reading exactly `EST`;
  the footer button reading **Send to everyone in N days**, with N matching the
  slot. Any other zone label means the date is wrong.

### When scheduling fails

A publish request that fails shows a native browser alert. A post with no
section produces **"Please choose a section."** That alert blocks the
extension's later commands until the user clicks OK, and screenshots do not show
it; the dialog looks unchanged and the button returns to its label. Diagnose
with `read_console_messages` and the pattern `error|fail|publish`; the console
logs `Error publishing: {"error":"Please choose a section."}`. Fix the cause,
ask the user to dismiss the alert if commands time out, and retry once.

A successful schedule redirects the tab to
`/publish/posts/detail/<id>/share-center`. The Scheduled tab then lists the post
with "Scheduled for <Mon DD> • George P. Burdell", and the Published count is
unchanged.

## Editing a scheduled post

`/publish/post/<id>` for a scheduled post opens the normal editor with
"Scheduled for <Mon DD> at 8:00 am / Send email to everyone · Edit" in the
header. Changes to the body, settings and social preview autosave into the
scheduled version. Leave Continue alone; the header line is the check that
the schedule survived.

## Tabs

Get tab context once, then work in tabs this run creates. The ChatGPT tab and any
verification tab are closed before reporting. A tab can take several seconds to
answer after the schedule click; if a screenshot times out, check the Scheduled
list from a fresh tab rather than clicking again.
