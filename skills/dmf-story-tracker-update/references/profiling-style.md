# The profile columns

Four columns need someone to read the story: **Characters**, **POV /
Narration**, **Setting**, **Notes**. Rows carrying them are marked with a green
fill in column A. Rows without them carry index metadata only.

The register below is taken from rows already in the sheet. New rows should read
like the rows above them.

## Characters

Named characters with a short role, separated by semicolons. Unnamed but
load-bearing figures are described rather than named. If nobody is named, say so
and then describe.

    Marcus (captain of the Erythrocyte); Vasquez (ship's analyst)
    Val (college-educated barista, organizer of the protest); an unnamed old man
      in a big overcoat with a pharmacy bag; the woman with the bullhorn
    None named; a blind cave salamander (the Proteus)
    Galaxy (superintelligent hamster, returning character); Pistachio (thinks in
      systems); Comet; Zucchini (smallest, worst-behaved)

Mark a returning roster character as returning. A roster character is one with
a `###` heading under "The roster" in `dmf-story`'s `references/characters.md`
(fifty of them since dmf-story v14.0); check the headings rather than memory,
since the roster doubled in that release. A character from that file's
One-appearance index who appears again is also marked returning, which is how
the next promotion gets noticed. Do not restate a roster character's full
profile; that lives in the dmf-story skill.

An `[external]` roster character, one whose canon DMF does not own, also names
its owner, so the row records whose character it is:

    Claudia (Claude's performing form; open character by anabology, returning);
      Dmitri (night-shift dispatcher)

Name her **Claudia** even when the story shows Claude switching into her: the
tracker counts her appearances apart from Claude's, and `dmf-story`'s casting
table reads this column. A story that shows only the blue silhouette is Claude's.
Her credit link adds nothing to the word count: the plaintext newsletter shows
it as a bracketed URL, which `scripts/wordcount.py` already strips.

## POV / Narration

Narrative person and, where it is limited, whose perspective it is anchored to.
Add tense when the story commits to present tense, and note a hand-off or an
interleaved second voice when the story has one.

    Third person limited (Marcus)
    First person (the model)
    Third person omniscient, moving between the toothbrush and the floss
    Third person limited (Jonah), handing off to Phoebe in the final paragraph
    Third person limited (Ben), interleaved with Claude's first-person interior
      monologue in marked thinking blocks

When a story's form makes person genuinely odd, say what the oddity is rather
than forcing it into a category: a changelog whose author never says "I" is
described as exactly that.

## Setting

Place and, where the story fixes one, time. One clause is usually enough.

    Aboard the ship Erythrocyte, sailing the human bloodstream
    A courthouse square in a small Midwestern town, a weekday morning
    A data center aisle at 3:11 in the morning
    Outside the walls of Galway, on the Athenry road, in the thirteenth century

A story with no place gets an honest description of what it has instead: "No
fixed place; a farewell spoken at night, across cosmological time."

## Notes

Everything that would not survive in the other columns: the premise, structural
oddities, and links to real events or to other DMF stories. Three to five
sentences of prose, in `dmf-story`'s house style.

What earns a place in Notes:

- **The premise in one sentence**, stated so the row is legible without opening
  the story.
- **The structural device**, when there is one. Interleaved thinking blocks, a
  changelog form, a corpus list, a POV hand-off, a circular ending.
- **The real-world hook.** "After the July 2026 Hugging Face intrusion."
  "Anthropic's August 2026 text-watermark announcement dramatized."
- **Cross-references** to other entries, by title and date, when a story
  answers, continues or shares a device with another.
- **The ending**, in a clause. DMF endings are abrupt by design and are half of
  what distinguishes one row from another.

What does not: praise, a verdict on quality, or a restatement of the Topic tag.

## Depth

Profile every new row. The story text is already in hand from the newsletter, so
the retrieval costs nothing and only the reading costs anything. Metadata-only
rows are for backfill sessions where the text has not been pulled.
