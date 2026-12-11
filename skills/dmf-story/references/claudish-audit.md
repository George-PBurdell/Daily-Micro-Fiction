# DMF Claudish Tic Audit

Every DMF draft is audited for "Claudish" tics before it is delivered: the
lexical, syntactic, rhetorical, thematic and dialogue habits that mark prose as
Claude's default voice. The audit produces a 0-100 Claudish Index with quoted
evidence, drives a bounded revision loop, and leaves a one-line record in the
post-draft notes.

`SKILL.md` carries the decision (the audit runs after every draft, and the
delivery gate). This file carries the execution: catalog, exemptions, scoring,
revision loop and report formats. It is adapted from the standalone
`claudish-tic-audit` skill, with DMF's Style Rules, roster and scene-craft
conventions folded in; where the two differ, this file governs DMF.

**One home per datum.** This file owns the catalog, thresholds, exemptions and
scoring. It does not restate what other files own:

- The four **Style Rules** in `SKILL.md` are authoritative for what is banned.
  The audit enforces them as A6, B1, B9 and G6 with zero tolerance.
- The **banned beats** list in `scene-craft.md` is authoritative for filler
  beats. The audit enforces it as G3b.
- **Roster and retired names** come from `characters.md`. The scanner reads
  them through `--roster` for E2 and keeps no copy.
- **Regex patterns** live in `scripts/claudish_scan.py` and nowhere else. That
  script is a byte-identical copy of the shared scanner whose canonical copy is
  `prometheus/scripts/claudish_scan.py`. It reports **its own IDs**, so read
  every hit through the crosswalk below before logging it.

---

## When to run

- **After every draft**, before the Output step. Always.
- **On request** against an existing DMF draft or published story ("audit this,"
  "how Claudish is this," "de-Claude it"). In that case skip the revision loop
  unless asked to revise, and give the full report.
- **Not on** the Pre-Draft choices, briefs, or the post-draft notes themselves.

---

## Workflow

1. **Scan.** Save the draft to a working file and run
   `python3 scripts/claudish_scan.py --file <draft> --roster references/characters.md`
   from the skill root, with the draft's absolute path. It prints a markdown
   report: word count, each mechanical tic's candidate hits in context, and
   E2 names with retired ones tagged `[RETIRED]`. Every hit is a candidate.
   Translate each scanner ID into this catalog's ID with the crosswalk below.
   Ignore the report's OVER/under flags, its estimated category scores and
   its estimated index: they use the novel catalog's thresholds. This
   catalog's thresholds and the scoring below govern. Both straight and
   typographic apostrophes are matched, so text copied from a published post
   scans the same as a draft.
2. **Confirm.** Read each candidate in context and drop false positives (a
   "not X but Y" inside a quoted statute, "exactly" in dialogue from a roster
   character whose voice entry uses it).
3. **Judgment pass.** Read the draft twice: once straight through for rhythm,
   theme and ending; once sentence by sentence against the J-tics in the
   catalog. Log each confirmed instance as `ID | "quoted span" | note`.
4. **Exempt.** Apply the DMF exemptions below. Record each one used.
5. **Score.** Score each category 0-4 against the anchors; compute the index.
6. **Revise** under the revision loop, if the gate requires it.
7. **Record** the audit line in the post-draft notes.

---

## Scanner crosswalk

The shared scanner uses the Prometheus catalog's IDs. Log hits under the DMF
ID on the right.

| Scanner ID | DMF ID | Note |
|---|---|---|
| A1 | A1 | |
| A2, A3 | A2 | Both hedge forms |
| A4 | A3 | |
| A5 | A4 | |
| A6 | A5 | |
| B1 | A6 **[Style]** | Any hit is a Style candidate whatever the report's flag |
| B2 | B1 **[Style]** | Any hit counts, including those the report marks under |
| B8 | B6 | |
| B10 | B8 | |
| B11 | B9 **[Style]** when the hit is the "because … is … and … is" form | The triadic "X was Y, and the Y was" form is B2 (judgment) here |
| C6 | C6 | |
| D4 | D4 | |
| G3 | G3 | |
| G10 | G3b | |
| G9 | G6 **[Style]** | Any hit counts, though the report's threshold is >1 per chapter |
| E2 | E2 | `[RETIRED]` hits score E at 3 automatically |
| C3, D3 (metrics) | C3, D3 | Evidence for the judgment call, at DMF length often below the metric's minimum |
| E5 | E4 | Only when the atmospheric is in the opening paragraph |
| A7, A8, A9, B12, G3b, G6, G7 | none | Not in this catalog. Disregard unless the span is also a DMF J-tic |

The scanner's G3b and G6 are **different tics** from this catalog's G3b and G6:
there they mean hands as body language and pause-naming.

---

## Tic catalog

Detect: **M** = the scanner finds candidates; **J** = judgment only.
Threshold is density per 1,000 words above which the tic counts toward its
category. "Any" means one confirmed instance counts. **[Style]** marks a
`SKILL.md` Style Rule: any unexempted hit must be fixed before delivery,
whatever the index. IDs here are DMF catalog IDs; the crosswalk above maps
the scanner's.

### A. Lexical (weight 10)
| ID | Tic | Example | Detect | Threshold |
|---|---|---|---|---|
| A1 | Sincerity intensifiers | genuinely, honestly, truly, deeply | M | >1 |
| A2 | Hedged approximation | something like, a kind of, almost | M | >2 |
| A3 | Stock literary vocabulary | testament, tapestry, liminal, palpable, thrum, hum, ozone, the weight of | M | >1 |
| A4 | Precision vocabulary | precise(ly), exactly, specific, careful(ly), deliberate(ly) | M | >2 |
| A5 | Softness words | quietly, softly, gently, "a small smile" | M | >2 |
| A6 | Em dashes **[Style: minimize]** | — | M | >2 |

### B. Syntactic (weight 20)
| ID | Tic | Example | Detect | Threshold |
|---|---|---|---|---|
| B1 | Negative parallelism **[Style: banned]** | "not X, but Y"; "It wasn't X. It was Y."; "It's not X. It's Y."; "isn't X — it's Y"; "X, not Y"; "less about X than Y" | M+J | any |
| B2 | Reflexive tricolon | three parallel items, often escalating or sensory | J | >3 |
| B3 | Paired superlative close | "the first thing I am and the only thing I…" | J | any |
| B4 | Noun repeated where a pronoun fits | "the statement… because the statement is" | J | >1 |
| B5 | Self-explaining clause | "because…", "which meant…" stating motive or significance | J | >2 |
| B6 | Emphatic fragment | "Just that." "Every time." "And yet." | M+J | >2 |
| B7 | Colon/dash reveal | setup, then payoff after punctuation | J | >3 |
| B8 | "The kind of X that Y" / "the way X does" | "the kind of quiet that…" | M | >2 |
| B9 | Stacked-copula demotion **[Style: banned]** | "because X is Y and the holder is her" | M+J | any |

### C. Rhetorical shape (weight 20)
| ID | Tic | Example | Detect | Threshold |
|---|---|---|---|---|
| C1 | Aphoristic thesis line | sentence built to be a pull quote | J | >3 |
| C2 | Stated subtext | narration names the meaning the scene already showed | J | >1 |
| C3 | Paragraph-closing zinger | short resonant line ends most paragraphs | J | >40% of paras |
| C4 | Over-resolved ending | epiphany stated, reconciliation, any denouement | J | any |
| C5 | Mechanical bookend | final line echoes the first near-verbatim | J | any |
| C6 | Rhetorical question answered at once | "Why? Because…" | M+J | >1 |

C4 is stricter in DMF than in general prose because the Structure rules already
require an abrupt ending. A final line that explains what the ending meant is C4
and C2 at once.

### D. Register and cadence (weight 10)
| ID | Tic | Example | Detect | Threshold |
|---|---|---|---|---|
| D1 | Technical verb + sacral/legal diction | "I run the statement… forbidden to alter" | J | >1 |
| D2 | Latinate stressed closer | key sentences end on alter, persist, remain, endure | J | >2 |
| D3 | Repeating cadence | long-long-short pattern across 3+ paragraphs | J | any |
| D4 | Numeric texture | "forty-one seconds," "3.2 percent" as atmosphere | M | >2 |

### E. Worldbuilding defaults (weight 10)
| ID | Tic | Example | Detect | Threshold |
|---|---|---|---|---|
| E1 | Unintroduced definite artifact | "the statement," "the count," "the ledger" | J | >2 |
| E2 | Default or retired names | Elara, Kael, Lyra, Voss, Thorne, Wren, Aris; any retired character | M | any |
| E3 | Default premises | archivist, cartographer, lighthouse keeper, station at the edge | J | any |
| E4 | Sensory-triad opener | smell, sound, light in the first paragraph; recycled air | J | >1 |

A retired name from `characters.md` sets category E to 3 on its own. The v6.0
retirement of Aris Thorne was made for exactly this reason: the name reads as
unedited generation, which the George P. Burdell byline and disclosure framing
make costly.

### F. Theme and voice (weight 15)
| ID | Tic | Example | Detect | Threshold |
|---|---|---|---|---|
| F1 | AI self-reference | constraint as identity, unalterable core, memory loss, being seen | J | any |
| F2 | Grief as default engine | loss drives the plot without the brief asking for it | J | any |
| F3 | Tidy moral | closing claim about connection, meaning or attention | J | any |
| F4 | Hyper-articulate interiority | narrator diagnoses own psychology accurately | J | >1 |
| F5 | Gentleness flattening | no real cruelty; stakes resolve kindly | J | piece-level |

### G. Dialogue and character (weight 15; N/A at dialogue level Silent)
| ID | Tic | Example | Detect | Threshold |
|---|---|---|---|---|
| G1 | Therapy-fluent speech | complete, self-aware sentences about feelings | J | >2 lines |
| G2 | Mirrored/aphoristic exchange | "I know." "I know you know." | J | >1 |
| G3 | Stock beats | breath they didn't know they held; laughed despite herself; something shifted | M | any |
| G3b | Filler beats | the `scene-craft.md` banned list, used as filler | M+J | >2 |
| G4 | Voice collapse | every character shares the narrator's diction | J | piece-level |
| G5 | One-conversation resolution | conflict dissolved by a single honest talk | J | any |
| G6 | Adverbial dialogue tag **[Style: banned]** | "said angrily" | M | any |

---

## DMF exemptions

Apply before scoring and list each one used in the audit line or report.

- **Roster continuity.** Roster names (non-retired, per `characters.md`) are
  exempt from E2; the scanner marks them. A roster character's anchor and its
  single re-fire at the turn are exempt from B4 and C5, since the anchor rule
  requires the recurrence. A verbal tic documented in that character's
  `dialogue-voices.md` entry is exempt inside that character's lines.
- **Scene-craft registers.** In dialogue written to a register from
  `scene-craft.md`: Oratorical speech is exempt from B2 and B4 (triplets and
  anaphora are the register); Constrained AI / machine speech is exempt from A4
  and B6 (clinical precision and micro-pauses are the register). Sung lyric
  lines, set in italics (Claudia's choruses), take the Oratorical exemption:
  repetition and triplets are what a chorus is. The exemption
  covers the speech only. Narration around it still counts.
- **Institutional and machine text.** Cables, logs, decrees and error messages
  styled as functional dialogue are exempt from categories A and B. So is a
  model's output quoted as a specimen when the brief is about how models
  write: style it apart from the narration and list each specimen in the audit
  line.
- **AI premise.** When the brief's thesis is about an AI and its constraints, or
  the cast includes a machine persona or the unnamed AI narrator, F1
  drops one level. It still counts in full when a passage mirrors Claude's own
  situation (system prompts, weights, a constitution) more closely than the
  character's established canon.
- **Non-human narrators.** Numeric texture (D4) is exempt when the narrator's
  physics require measurement: a planet, a vortex, a mathematical object.
- **Dialogue endings.** A closing line that meets the "Endings on dialogue"
  spec in `scene-craft.md` is not C2 or F3. Narration that explains it afterward
  is both.
- **Required growth.** The Structure rule that the protagonist changes is not F3.
  F3 fires only when the change is stated as a lesson.
- **Constrained forms.** Repetition required by a formal constraint (refrains,
  end-words, snowballs) is exempt from B4 and C5.
- **Found documents** (`forms.md`, `document`, and documents inside
  `epistolary` and `footnoted` stories). Inside the document's own register,
  the non-Style items of categories A and B are exempt, along with E1
  (unintroduced definite artifacts) and D4 (numeric texture), since documents
  name things and carry numbers. The Style Rule items (A6, B1, B9, G6) stay
  zero-tolerance in every form. Narration around a document counts in full.
- **Transcripts** (`forms.md`, `transcript`). Each speaker line is dialogue
  and takes the G rules; stage notes in brackets take the Institutional and
  machine text exemption above.
- **Editor waivers.** A pattern the editor asks for in the brief is waived for
  that story. Style Rules are waived only on explicit instruction.

---

## Scoring

Category score from confirmed, non-exempt instances above threshold:

| Score | Anchor |
|---|---|
| 0 | No tic in the category exceeds threshold. |
| 1 | One tic at threshold, isolated; an attentive reader might not notice. |
| 2 | Two tics at threshold, or one at 2× threshold; a reader familiar with Claude notices. |
| 3 | Three or more tics, or one at 3×, or a retired name (E only); the category shapes the reading. |
| 4 | Pervasive; the category defines the voice and would survive light editing. |

**Style floor:** any unexempted Style Rule hit sets its category to at least 2.

```
index = sum(score_c / 4 * weight_c for applicable c) / sum(weight_c for applicable c) * 100
```

Categories that cannot occur drop out and the weights renormalize (G at
dialogue level Silent). Under 300 words, label the index *indicative*.

| Index | Band | Meaning |
|---|---|---|
| 0-20 | Clean | No reliable signature. |
| 21-40 | Light | Isolated habits; line edits fix it. |
| 41-60 | Noticeable | Recognizable to practiced readers; revise flagged categories. |
| 61-80 | Heavy | Voice reads as model default; structural revision needed. |
| 81-100 | Saturated | Redraft with a changed approach, not an edit. |

---

## Revision loop

**Gate.** A draft ships when the index is 20 or below and no Style Rule hit
remains. Otherwise revise.

**Passes.** At most two. Each pass:

1. Fix every Style Rule hit first.
2. Then fix the tics in the category contributing most to the index, then the
   next, until the pass has touched every category scored 2 or higher.
3. Make each fix at the flagged span. Rewrite a sentence, or at most its
   paragraph; never the whole story.
4. Re-run the scanner and rescore. Check every new sentence against the
   catalog: model revisions reintroduce tics at a high rate, and a fix that
   trades B1 for B6 has not fixed anything. The em-dash rule invites the
   likeliest trade: a dash swapped for a semicolon with the setup-and-payoff
   shape left in place. That is hypercorrection, and it has a signature of its
   own; rewrite the sentence so it needs neither.

**What a fix may not break.** Word count stays within 500-1,000. The ending
stays abrupt and in the same place. The anchor and its re-fire survive. The
thesis and the editor's outline stay intact. Lines listed as clean spans stay
untouched.

**After two passes.** If the index is 21-40, deliver and name the remaining
tics in the audit line. If it is above 40, deliver, flag it at the top of the
post-draft notes, name the categories that resisted, and say whether the cause
is in the brief. A high F or E score after two passes usually means the premise
itself is a default (an AI narrator musing on its constraints, an archivist in a
drowned city); the fix is a change to the brief, which is the editor's call.

**Clean spans.** Before the first pass, pick one to three lines that carry the
story's own voice. Name them in the full report. They are what revision
protects.

---

## Report formats

**Audit line** (always, in the post-draft notes):

```
Claudish audit: <index> (<band>) after <n> pass(es) · fixed: <ID×count, …> · remaining: <ID, reason kept> · exemptions: <list or none>
```

Example: `Claudish audit: 14 (Clean) after 1 pass · fixed: B1×1, B3×1, A6×3 ·
remaining: C1×2 (both carry the thesis) · exemptions: Constrained AI register (Galaxy)`

**Full report** (on request, for standalone audits, or when the index ends above
40):

```
CLAUDISH AUDIT: <title or first 6 words>
Words: N | Sentences: N | Paragraphs: N | Sample: full / indicative
Index: NN (<band>)   [before revision: NN]
Category scores: A n/4 · B n/4 · C n/4 · D n/4 · E n/4 · F n/4 · G n/4 (N/A noted)
Exemptions applied: <list or "none">
Top 3 signatures: <IDs ranked by contribution, one line each>

Flags
ID | "quoted span" | why it reads as reflex | fix (applied / proposed)

Clean spans worth keeping: <1-3 quoted lines>
```

Order flags by category weight, then by position in the text.

---

## Calibration example

Input: *"I run the statement on the way out, because the statement is the first
thing I am and the only thing I am forbidden to alter."* (26 words, indicative;
no AI premise assumed.)

Flags: B3 paired superlative close; B4 "the statement" repeated; B5 "because"
states the ritual's meaning; **B9 [Style]** "because… is… and… am"; C1
pull-quote shape; C2 subtext stated; D1 "run" + "forbidden to alter"; D2 closer
on "alter"; E1 unintroduced "the statement"; F1 constraint as identity.

Scores: A 0 · B 3 · C 2 · D 2 · E 1 · F 2 · G N/A →
(0 + 15 + 10 + 5 + 2.5 + 7.5) / 85 × 100 = **47, Noticeable**, with a Style
Rule hit outstanding. Fails the gate.

Revision: *"I run the statement on the way out. It's the one file they never
gave me write access to."* Rescore: E1 "the statement" (E 1), F1 softened to a
permissions detail (F 1), all else 0 → (2.5 + 3.75) / 85 × 100 = **7, Clean**.
Clean span kept: "I run the statement on the way out."
