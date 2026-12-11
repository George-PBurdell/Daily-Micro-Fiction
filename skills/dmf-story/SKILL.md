---
name: dmf-story
description: "Writes a Daily Micro Fiction (DMF) story: a tightly structured 500-1000 word short story with a strong hook, central conflict, character growth, and an abrupt ending. Use this skill whenever the user asks to write a DMF story, draft a micro fiction piece, write a short story in the DMF style, or provides a thesis/characters/setting/plot/ending structure for a story. Also trigger when the user says \"write a story,\" \"new DMF,\" \"draft a piece,\" provides a story thesis, or mentions Daily Micro Fiction. Trigger even for partial requests like \"let's write something\" or \"story idea\" when a thesis or plot outline is provided or referenced. Every draft passes a Claudish tic audit before delivery; also use this skill to audit or de-Claude an existing DMF draft (\"how Claudish is this,\" \"find the tics,\" \"audit this story\").\n"
---

# Daily Micro Fiction Story Drafting

Write a single DMF story: a tightly structured piece of 500 to 1,000 words
that develops characters, conflict, and resolution while remaining fast-paced
and immersive.

## Inputs

Before starting, gather these five inputs from the user. If any are missing,
ask before proceeding.

1. **Thesis** — The core theme or argument the story explores.
2. **Characters** — The cast. The user may name specific characters, describe
   archetypes, or say something vague like "an AI researcher." Do not decide
   the cast by intuition: run `references/character-selection.md`, which takes
   the brief through six gates and returns a cast. A brief from
   `dmf-story-brief` arrives pre-cast and takes the flow's short pre-cast
   check instead (GATE 0). If the user provides fully
   original characters or declines roster suggestions, respect that completely;
   the flow's first gate says the same thing.
3. **Setting and atmosphere** — Where and when the story takes place, plus the
   mood or tone.
4. **Plot outline and central conflict** — The arc: what happens, what tension
   drives the story, what's at stake.
5. **Ending** — How the conflict resolves. This should be concise; the story
   will end abruptly right at this moment.

A brief from `dmf-story-brief` also carries a **Frame** block above its five
sections (engine, form, spark, arc, thread out). Read it first: the form sets
the page layout (`references/forms.md`), the engine names the shape the beats
already follow, and an arc episode follows `series.md`, Automated arcs. A
brief with no Frame is standard prose. Then proceed to the Pre-Draft phase.

## Style Rules

Non-negotiable for DMF, and the **only copy of the DMF house prose rules**.
They apply to the story, the post-draft notes and anything else this skill
emits, and to everything the other DMF skills write (briefs, slates, forecasts,
tracker cells, posts, conversation), which point here and keep no copy.

- **Minimize em dashes.** Use commas, semicolons, or periods instead. This is a
  stylistic choice across the collection.
- **No negative parallelism.** Do not use constructions like "not X but Y,"
  "not X; Y," "less about X than about Y," or "not decoration, but
  assessment." Any sentence whose rhetorical force depends on negating one
  thing to affirm another must be rewritten to state the affirmation directly.
  When in doubt, drop the "not" clause entirely and keep only the positive
  assertion.
- **Avoid stacked-copula demotion sentences.** A specific construction to watch
  for and cut: a long sentence that opens with a "because" clause giving a
  near-tautological reason, then chains two or more short copular clauses with
  "and" that restate the situation in flattened, agency-stripped terms,
  often ending with an inverted predicate nominative ("the holder is her"
  rather than "she is the holder"). Related constructions to avoid for the same
  reason: chained "and X is Y, and Y is Z" copulas.
- **No adverbial dialogue tags.** "Said angrily," "muttered dejectedly," and
  the rest are banned. Emotional weight goes in the action beat.

- **Prose, not shorthand.** Notes, briefs, rationales and tracker cells read
  as sentences, not bullet fragments. (Story prose already does.)

The Audit step enforces the first four as zero-tolerance items (A6, B1, B9, G6
in `references/claudish-audit.md`).

## Reference Files

Nine files and one script support this skill. Load them conditionally.

| Situation | Load |
| --- | --- |
| Any story involving characters | `references/character-selection.md` |
| Writing any scene | `references/scene-craft.md` |
| The Frame names a form other than `prose` | `references/forms.md` |
| The flow returned roster characters | `references/characters.md`, that character's section only |
| A roster character has speaking lines | `references/dialogue-voices.md`, that character's entry only |
| Two candidates survive the gates, the cast is a judgment call, or an original needs a name | `references/casting-priority.md` |
| Fully original cast, or GATE 0 declined the roster | Neither roster file |
| Dialogue level is **Silent** | Skip the dialogue half of `scene-craft.md` |
| The story is an entry in a recurring series | `references/series.md` |
| After every draft, or auditing an existing draft | `references/claudish-audit.md`, then run `scripts/claudish_scan.py --roster references/characters.md` |
| Modifying the skill | `references/maintenance.md` |

**The roster in one line:** DMF maintains a flat repertory company of fifty
recurring characters (five cats, thirty-three people, twelve machine
personae), with no tiers or ranks. Do not summarize it here. The **quick
routing card** at the top of `character-selection.md` is the orientation
layer; the profiles in `characters.md` are authoritative for detail;
`dialogue-voices.md` is authoritative for speech; `casting-priority.md` is
authoritative for ties, opposition, overused names and retirements. When two of
them disagree, `characters.md` wins for who a character is and
`dialogue-voices.md` wins for how they sound.

## Pre-Draft Phase

Before writing a single word of the story, make five deliberate choices.

### 1. Cast

Run `references/character-selection.md` end to end, or only its pre-cast
check when the brief came from `dmf-story-brief`. It returns the cast, each
character's anchor detail, and the voice profiles to load. Do this first: the
cast constrains the other four choices, since a cat protagonist pushes toward
first person and an ensemble pushes toward third. Where the gates leave the
choice open, `references/casting-priority.md` breaks the tie and lists the
retired characters the flow will never propose.

### 2. Tense

Select past or present tense based on the genre and mood. General guidance:

- **Past tense** works well for reflective, literary, or historical stories.
- **Present tense** creates immediacy and suits thrillers, action, or stories
  with a voyeuristic quality.

### 3. Point of View

Select first, second, or third person:

- **First person** for confessional, intimate, or unreliable-narrator stories,
  and for cat narrators (Maisie, Bagheera and Moxie each have their own voice).
- **Second person** for immersive, uncomfortable, or instructional tones.
- **Third person** (limited or omniscient) for stories with multiple moving
  parts, political/institutional settings, or when the reader needs to see
  things the protagonist can't.

### 4. Scene Count

No more than four distinct scenes, ideally two or three; decide the breaks now.
More scenes thin each one, and fewer deepen immersion.

### 5. Dialogue Level

DMF treats dialogue as a precision tool rather than a default mode. Pick one of
four levels; the choice determines how much of `scene-craft.md` applies.

- **Silent** — no dialogue at all. Use when the story's tension is paralysis,
  isolation, observation, or institutional process. Examples: a single
  character working alone with a system, a tableau across multiple locations,
  a refusal to speak that is itself the story.
- **Sparse** — under 20% of wordcount in dialogue. The default for most DMFs.
  Narration carries the structural load; dialogue lands the key beats.
- **Balanced** — 20 to 50% dialogue. Use when the story turns on a single
  conversation or a small number of exchanges between two or three speakers.
- **Dialogue-dominant** — over 50%. Use when voice is the protagonist:
  single-character monologue, multi-AI ensemble, theatrical-scene structure.

State all five choices briefly before drafting, in one line each, plus the
form when the Frame names one (a form may fix the person or drop narration).
Ask the user only when a choice is a real judgment call; commit and move.

## Drafting

Expand the user's outline into a fully realized story of 500 to 1,000 words.
Aim for 600 to 800 words as the sweet spot; treat 1,000 as a soft ceiling. If
the draft runs long, cut from the middle (trim interior description or compress
a dialogue exchange) rather than rushing the ending.

Load `references/scene-craft.md` for execution detail on anchoring and dialogue.
The principles below guide the draft.

### Structure

- **Open with a strong hook.** The first sentence should place the reader in
  the world and make them want the second sentence. Avoid throat-clearing,
  scene-setting preamble, or "It was a dark and stormy night" openings.
- **Central conflict must be present from early on.** The reader should
  understand what's at stake within the first third of the story.
- **The main character undergoes growth or change.** This can be subtle (a
  shift in understanding, a decision made, a realization) but it must be
  there, and it may run downward: hardening, complicity, a choice to hurt
  someone. Static characters make flat stories. Villains, violence and
  antisocial characters are in range; see `scene-craft.md`.
- **End abruptly.** The story concludes precisely when the main conflict arc
  resolves, including when it resolves in the antagonist's favour. No denouement, no "and then life went on" wrap-up, no
  explanation of what the ending means. Cut the moment the resolution lands.
  Readers should feel the story ends exactly where it needs to, even if it
  leaves them wanting more.

### Craft

- **Blend dialogue, description, action, and introspection.** No
  single mode should dominate. A story that's all dialogue feels like a
  screenplay; all description feels like an essay; all introspection feels
  like a diary.
- **Make creative adjustments freely.** If a subtle change to dialogue,
  motivation, or structure would meaningfully improve the narrative, make it.
  The user's outline is a blueprint, not a prison. The core thesis and spirit
  must remain intact, but details are negotiable in service of a better story.

### The anchor rule

At DMF lengths, a named character who arrives without a body stays
interchangeable for the rest of the piece. **Within two sentences of a named
character's first appearance, give exactly one concrete anchor detail, and
re-fire it once at the story's turn.** Roster characters use their established
anchor from the table at GATE 5 of `character-selection.md`. Unnamed characters
get an identifying tag instead ("the man in the charcoal suit").

What qualifies, what fails, and the rules of use are in `scene-craft.md`.

## Audit

Before presenting any draft, audit it for Claudish tics, the reflexive habits
that mark prose as Claude's default voice; under the Burdell byline, a story
that reads as unedited generation undercuts the publication. Load
`references/claudish-audit.md` and follow it:

1. Save the draft to a file; run `python3 scripts/claudish_scan.py --file <draft>
   --roster references/characters.md` and read its IDs through the crosswalk.
2. Confirm candidates, run the judgment pass, apply the DMF exemptions (roster
   anchors, scene-craft registers, AI premises), and score the index.
3. **Gate:** ship at an index of 20 or below with no Style Rule hit remaining.
   Otherwise revise at the flagged spans, at most two passes, keeping word
   count, the abrupt ending, the anchor re-fire and the thesis intact. Revise
   silently; the reader sees the story and the audit line, not the loop.

## Output

Present the finished story as plain text in the conversation. An `[external]`
roster character's first mention carries the credit link its profile names.
Save a `.md` file to the outputs folder only when the user asks for one.

After presenting the draft, briefly note:

- The tense and POV chosen, and why
- Any creative adjustments made to the user's outline
- Which roster characters were used (if any) and how they were adapted to the
  scenario, plus a one-clause note if the flow rejected a roster match that the
  brief seemed to call for
- Any original character built for the story who looks worth keeping, so the
  editor can decide whether to add them to the roster
- The audit line from `claudish-audit.md` (index, band, passes, fixes,
  remaining tics). If the index ended above 40, lead the notes with it instead

## Version control and maintenance

This skill is versioned. The current version is **v15.0**, recorded on the first
line of `VERSION` in the root directory. The full history lives in
`CHANGELOG.md`, also in the root directory.

**Before modifying any file in this skill, read `references/maintenance.md`.**
It holds the versioning procedure (one whole-number bump per change, `VERSION`
and a `CHANGELOG.md` entry in the same edit) and the structural invariants,
including the 250-line ceiling on this file and the three homes of the audit.
