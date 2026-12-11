# DMF Forms

The shapes a story can take on the page. A brief from `dmf-story-brief` names
its form in the Frame block; a hand brief may name one too, and the default is
standard prose. This file is the only home of the forms, their layouts and what
each relaxes. A form rule overrides the general drafting guidance only where it
says so, the same pattern `series.md` uses.

## What a form may relax

The 500-word floor (to 150 for a single sentence, 300 for a found document),
the four-scene cap, and where growth happens: in a found document it may sit
in the reader's understanding instead of the protagonist.

## What no form relaxes

A hook in the first line; a conflict the reader can name by the end of the
first third; an abrupt ending; the Style Rules, in narration and inside
documents alike; the anchor rule for named characters; and the audit gate.

## The catalogue

| Token | Form | How it sits in the post body | Relaxes | Fits |
| --- | --- | --- | --- | --- |
| `prose` | Standard prose | Paragraphs, as always | Nothing | Anything |
| `epistolary` | Letters, emails, messages | One message per paragraph run, each headed by an italic line: `*From Lesia, 14 March*` | Point of view per message | Distance, secrets, a relationship over time |
| `transcript` | Transcript | `SPEAKER:` in capitals at the start of each paragraph; stage notes in square brackets, as in *CHIMP* | Narration becomes optional | Hearings, interviews, cockpit recorders, eval logs |
| `document` | Found document | Section titles as ALL-CAPS lines; numbered items as paragraphs opening `1.` | Growth may sit with the reader; the protagonist may never appear; floor 300 words | Postmortems, an FDA Form 483, a deviation report, a recall notice, terms of service, a changelog, an obituary |
| `second-person` | Second person | Paragraphs | Nothing | Instruction that turns into accusation |
| `we` | First person plural | Paragraphs | A chorus as protagonist | A lab, a swarm, a town |
| `reverse` | Reverse chronology | Numbered sections counting down, each opened by a line holding only its number | The ending is the first event | A disaster or a decision traced back |
| `braided` | Braided timelines | Two eras alternating, each section opened by an italic date line: `*1987*` | Two protagonists | Generational and inheritance stories |
| `single-sentence` | Single sentence | One paragraph, 150 to 400 words | The word floor; the scene cap | Panic, a chase, a confession |
| `mosaic` | Micro-mosaic | Five to seven numbered fragments of about 100 words, each opening `1.` | The scene cap | A system seen from many seats |
| `footnoted` | Footnoted | The story told partly in the notes: bracketed numbers `[1]` in the text, then a paragraph reading `NOTES`, then one paragraph per note opening `[1]` | Narration may be dry | An academic or legal surface over a personal story |
| `constrained` | Constrained | Paragraphs; a lipogram, abecedarian or univocalic | The audit's constrained-forms exemption | Language and machine-text stories |
| `non-human` | Non-human narrator | Paragraphs, by the method in `characters.md` | Nothing new | Organisms, objects, places, abstractions |
| `unnamed-ai` | Unnamed AI narrator | Paragraphs, the form's voice in `dialogue-voices.md` | Nothing new | First-person machine pieces |

## Form notes

- **Person and tense.** A form may fix them: `second-person` and `we` fix the
  person, `transcript` drops narration, `document` speaks in an institution's
  voice. State the form in the Pre-Draft line beside tense and person.
- **The Style Rules hold inside documents.** An institution's voice still
  avoids em dashes, negative parallelism, stacked copulas and adverbial tags.
  Documents carry numbers and name things; `claudish-audit.md` exempts that
  register from the non-Style items of categories A and B and from E1 and D4.
- **Transcript lines are dialogue** and take the G rules.
- **Real documents stay fictional.** A form borrowed from a real institution
  (a Form 483, a recall notice) names a fictional company as the wrongdoer.
- **Choose by fit.** No quota; standard prose stays the largest share. The
  monthly Review watches voice and form and steers when one passes 40%.

## Renderability

Every form must survive `dmf-substack-publish`'s `build_payloads.py`, which
splits paragraphs on blank lines, curls quotes, turns `*text*` into italics and
keeps the one Claudia credit link. House style allows no bold, headings, lists,
tables or monospace in the body, so ALL-CAPS lines, bracketed lines, numbered
paragraphs and italic date lines carry every layout above as plain paragraphs,
the way *CHIMP*'s system lines already do. Choose-your-path stories, tables and
code listings are out until a publish release supports them.
