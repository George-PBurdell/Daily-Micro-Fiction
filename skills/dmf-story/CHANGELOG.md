# Changelog — dmf-story

Version history for the **dmf-story** skill.

**Versioning rule:** this skill started at **v1.0**. Each time the skill is
modified, bump the version to the next whole number (v1.0 → v2.0 → v3.0 → …),
update `VERSION` in the root directory, and add a new entry at the top of the
history below. Every entry must record the version, the date, **what changed**,
and **the reason for the change**.

**File locations:** `VERSION` and `CHANGELOG.md` both live in the skill's root
directory, alongside `SKILL.md`.

---

## v15.0 — 2026-11-24

**What changed:** forms, action and romance craft, automated arcs, the edge
decisions and a Galaxy canon fix, per the DMF Freshness Rework design and the
editor's calls of 24 Nov 2026. Released with writing-topic-generation v3.0,
dmf-story-brief v6.0, dmf-substack-publish v7.0 and dmf-story-tracker-update
v5.0. Supersedes the packaged, never-installed v14.0, whose flat
fifty-character roster it carries unchanged apart from the items below.

1. **`references/forms.md` (new):** fourteen forms with ledger tokens, each
   with its layout in the post body, what it relaxes and what it fits; what a
   form may relax and what no form relaxes; renderability through
   `build_payloads.py`.
2. **SKILL.md:** Inputs read the brief's Frame block first; the reference
   table loads `forms.md` when the Frame names a form; the Pre-Draft line
   states the form beside the five choices. Lines trimmed elsewhere to stay at
   249.
3. **`scene-craft.md`:** new sections on action set pieces, romance (closed
   door, the editor's decision) and edge (satire encouraged and aimed at power,
   profanity acceptable wherever the voice calls for it, dark registers in
   range); the consequence rule extended to every transgression on the page.
4. **`series.md`:** an Automated arcs section (standalone episodes, declared
   continuity, independent titles, R1 = Elena Vasquez and an original
   red-teamer); George & Claudia stays on the hand route.
5. **`claudish-audit.md`:** found documents exempt from the non-Style items of
   A and B and from E1 and D4 inside their own register; transcript lines take
   the G rules. The Style Rule items stay zero-tolerance in every form.
6. **`character-selection.md`:** an arc declares continuity for name-tokens
   (GATE 3); cats may join automated stories on other topics as supporting
   characters (GATE 1); the pre-cast check's description updated for pitching.
7. **`casting-priority.md`:** promotion candidates get second outings through
   the brief's due list and the slate's Revisits lane; several `foom` stories a
   month; Galaxy's record counts his debut.
8. **Galaxy canon** (`characters.md`, `dialogue-voices.md`): the narrator of
   *Sorry I Autonomously Hacked You* (22 Jul 2026) is Galaxy, by the editor's
   decision; the unnamed AI narrator form now carries three stories. The
   Shared canon line on cats and the Real Public Figures note (real people
   stay offstage in automated runs) updated.
9. **`maintenance.md`:** invariants that every form renders and that the Frame
   block is read, never rewritten.

**Why:** the editor approved the freshness rework and asked for the build on
24 Nov 2026, with his calls on the open decisions: Galaxy narrates the Hugging
Face story; cats as supporting characters in automated stories; several
automated `foom` stories per slate; the disasters rule; no spark credit;
closed-door romance; profanity acceptable; satire encouraged; George & Claudia
on the hand route; Elena first; independent episode titles.

**Unchanged on purpose:** the roster's fifty characters and their canon
otherwise; the Style Rules; the scanner (SHA-256 unchanged); the pre-cast
check's two marks; Claudia's Terms and Credit.

---

## v14.0 — 2026-11-24

**What changed:** the roster is flattened and doubled. Released with
dmf-story-brief v5.0 and dmf-story-tracker-update v4.0.

1. **Fifty characters, no tiers** (`references/characters.md`). The five
   tiers are gone. All profiles sit in one alphabetical list under "The
   roster" (53 headings: 50 characters, plus the Consortium Trio, the
   Household's Humans and the unnamed AI narrator form). Tier intros became a
   **Shared canon** section (the cat household, machine personae, versioned
   bylines, pairs and sets, advancing timelines). The Tier 4 table became the
   **One-appearance index**, explicitly outside the roster: its characters are
   cast as originals carrying their canon. Tier 5 became **Non-human
   narrators: the method**, with *Symbiosis*, *Already Clean* and *A Proof in
   Marker* added to its record. The embedded-machine table became the
   **Embedded machine index**, with Attest, the secretariat, the lawn coverage
   scorer and the leased picking robot added. Index sub-headings are bold
   lead-ins, so `###` now marks only characters, sets and forms.
2. **Twenty-five characters promoted**, each with a profile, an anchor row and
   a voice entry, chosen from stories published July to November 2026 for range
   of lane, age, place and alignment: Arkady, Arturo Meza, Ben (Petitioner
   209), Bernadette Oxendine, Chuck, Clark, Curtis Vann, Delphine Mba, Dolores
   Pruitt, Ethan, Grace, Haoyu, Jonah, Larysa Hnatiuk, Laura, Lesia
   Hrytsenko, Lin Yi-ting, Mateo Vidal, Pell, Phoebe, Ruth Kessler, Taras,
   Tegobo, Vera and Wen Jiayi. Twelve are women and thirteen men (counting
   Pell, whose humanity is unfixed); they include two teenagers, several
   people near the end of long careers, settings in Botswana, Gabon, China,
   Taiwan, Ukraine, Arizona, Madrid and Charlotte, and four adversaries. Named companions
   without entries (Bohdan, Ilya, Yuchen, Kevin Meza, Kiana Ruffin, Teo Marsh,
   Dante Ruiz, Danylo Svystun, Vitalii Danylenko, Jess and Ah Ma) are recorded
   under **Pairs with**.
3. **Existing profiles brought current** from the November newsletters:
   Sarah Chen (*Tsunami* and *Daybreak*, the first planned pair to carry one
   Sarah Chen), Marcus and Elena Vasquez (*Swallows in Tower Two*), Claudia's
   first DMF appearance (*Print Axioms*), Fable 5.1, Fable 5.2 and the offstage
   Mythos, Opus, GPT-6 Astra, Grok 4.7 and Gemini 4 Carbon (*69 Days*), and
   Maisie (*Kick*). Real public figures added to the record: Robert Hall and
   Michael Woodford, Ukichiro Nakaya.
4. **Bands replaced by a tie-break** (`references/casting-priority.md`,
   rewritten). No ranks. Ties go to lane, then an open thread, then rest
   (fewer appearances since 1 Aug 2026). A cast table lists all 53 entries
   with continuity type, record, recent count, lane, an **opposition** mark
   (adversary / may oppose / protected) and open threads. New **overused
   names** list: Okafor (ten unrelated characters in 2026, two of them in
   automated briefs on consecutive days), Pruitt (now reserved for Dolores),
   Marsh, Calloway, and the old Band D names. Findings rewritten; a
   **Promotion** section names who is next in line (Kiana Ruffin, Teo Marsh,
   Jenna Marsh and Jim Calloway, Margo Teasley, Samantha, the hamster swarm).
5. **Selection flow updated** (`references/character-selection.md`): the
   Quick Routing Card now has a row for every roster entry (57 rows); twelve scenario families
   (new: Markets and selling; School and the young) with the new characters
   as defaults and alternates; GATE 2's band rule replaced by the tie-break,
   with new worked examples; GATE 3 and GATE 4 read the opposition marks;
   new miscast warnings (softening the adversaries, villainizing Pell,
   collapsing Clark, giving Vera a life outside the test, dissolving Phoebe's
   refusal, making Wen Jiayi an instrument of her state, overused surnames);
   new continuity conflicts (Bernadette's retirement, Pell and Rusty Pell, the
   tester named Sarah, Elena opposite Wen, planned pairs, three separate
   Ukrainian threads, the two Chucks); 25 anchor rows; originals may not take
   a roster or overused name; recurring originals go to the One-appearance
   index first and earn a profile on a second appearance.
6. **Voices** (`references/dialogue-voices.md`): 25 entries; human entries
   now alphabetical; 25 beat-vocabulary rows; Vera filed under AI Characters
   with a note that she speaks as a coach.
7. **Consistency edits:** SKILL.md roster line and loader row (an original's
   name now loads `casting-priority.md`); `maintenance.md` invariants for the
   flat roster and the overused-names home; `claudish-audit.md` exemptions
   renamed from "Tier 3 machine persona" and "Tier 5 narrators";
   `scene-craft.md` no longer says the roster is short on opposition.

**Why:** Charlie asked for a rebalanced roster of about fifty characters with
the tiers flattened, padded out from recent stories with a diverse mix. The
tiered roster held 25 characters, eleven of them machines and five of them
cats, and the bands steered casting toward the same handful; recent automated
briefs kept inventing originals for roles that recent stories had already
filled well, and kept reaching for the surname Okafor.

**Unchanged on purpose:** every existing profile's canon (additions only),
Galaxy's "do not soften him", Claudia's Terms and Credit, the retired three,
the Style Rules, the Claudish audit catalog and thresholds, the scanner
(SHA-256 unchanged), `series.md`.

---

## v13.0 — 2026-11-22

**What changed:** released with dmf-story-brief v4.0.

1. **Growth may run downward.** SKILL.md Structure: the main character's
   change may be hardening, complicity or a choice to hurt someone; villains,
   violence and antisocial characters are named as in range. "End abruptly"
   now says the arc may resolve in the antagonist's favour.
2. **New scene-craft section, "Antagonists, violence and antisocial
   characters"** (`references/scene-craft.md`): a one-line want in the
   antagonist's own terms, competence, the antisocial trait shown in action
   once, no explaining into sympathy, no default punishment; an antisocial
   protagonist under the growth rule; violence rendered on the page, one act
   precisely, consequence kept in the room, plain prose. Limits: no working
   method for weapons, poisons or attacks; sexual violence and harm to
   children stay off the page; Claudia's Terms bind regardless. "Endings on
   dialogue" accepts a threat or an antagonist's last word as a resolving line.
3. **Casting opened to antagonists** (`references/character-selection.md`):
   GATE 3's cruel-or-foolish rule now protects only continuous sympathetic
   characters, so name-tokens may take adversarial roles; GATE 4's Sarah Chen
   row allows her as an opponent whose moral seriousness is the threat (still
   never a fool or a cruelty-enjoyer); the "invert a sympathetic roster
   character" row now names the continuous characters it protects and points
   name-token and original antagonists to scene craft; the Takeoff family
   lists Marcus and originals as adversary alternates beside Galaxy.
4. **`casting-priority.md` finding 2** now routes antagonists to fitting
   name-tokens or originals and suggests promoting a working original
   antagonist after a second appearance.

**Why:** Charlie asked for more conflict, violence, villains and characters
with antisocial traits. The roster held one adversary and the casting rules
steered every other opposing role away from the roster.

**Unchanged on purpose:** Galaxy ("do not soften him"), Claudia's lane and
Terms (her owner's canon), Pip and Bagheera's tabled hostility, the Claudish
audit (F5 gentleness flattening and G5 one-conversation resolution already
push toward real conflict), the Style Rules, the scanner, `characters.md` and
`dialogue-voices.md`.

---

## v12.0 — 2026-11-22

**What changed:** part of a DMF ecosystem simplification released together
with dmf-story-brief v3.0, dmf-substack-publish v6.0,
dmf-story-tracker-update v3.0, writing-topic-generation v2.0 and
prometheus v4.0.

1. **Pre-cast path.** GATE 0 of `character-selection.md` gained a fifth case:
   a brief from `dmf-story-brief` whose characters are all marked roster or
   original with anchors takes a four-step pre-cast check (roster name
   resolves and is not retired; GATE 4 miscast and continuity checks; GATE 5
   anchor wins over the brief's for roster characters; load voices) and goes
   to GATE 6. `SKILL.md` Inputs and Pre-Draft step 1 point to it.
2. **Shared scanner.** `scripts/claudish_scan.py` is now a byte-identical copy
   of `prometheus/scripts/claudish_scan.py` (canonical). Every pattern the old
   249-line scanner held was carried into the canonical one first, including
   the v10.0 negative-parallelism forms, the spaced double-hyphen em dash, the
   filler-beats list and retired-name handling (`--roster`). The run command is
   now `python3 scripts/claudish_scan.py --file <draft> --roster
   references/characters.md`. `claudish-audit.md` gained a **Scanner
   crosswalk** from the scanner's IDs to this catalog's, and tells the auditor
   to ignore the report's own thresholds and estimated index.
   `maintenance.md` gained "The shared scanner" with the copy procedure and
   the SHA-256 both skills record.
3. **`story-index.md` retired.** It covered 47 of about 582 profiled stories
   and said of itself that it was never needed to write a story. The tracker's
   Characters column is the cast record. References in `SKILL.md`,
   `characters.md`, `casting-priority.md` and `maintenance.md` updated.
4. **`references/series.md`** (new): drafting rules for the fire pit, George
   & Claudia, extended DMF, publication reports, Model Story Benchmark, Galaxy
   and AI-incident retellings, plus the avant-garde rework and Plan A
   techniques. Moved from the DMF Project's Series & Canon Register, which
   keeps editorial status only. Routing-table row added.
5. **Style Rules are the house rules for every DMF skill.** The section now
   says so, and gained "Prose, not shorthand" for non-story output, which the
   other skills had carried in their own copies. Those copies were removed in
   their releases of the same date.

**Why:** a brief-run story was being cast twice; two scanners had diverged
(KI-009); `story-index.md` was stale copied data (KI-010); series rules lived
where a drafting run cannot read them; five skills carried five drifting
copies of the style rules.

## v11.0 — 2026-11-20

**What changed:** Claudia joins the roster as Claude's performing form, under a
new `[external]` provenance tag for characters whose canon DMF does not own.

1. **`references/characters.md`.** New `[external]` tag in "Provenance tags":
   the owner's constants are fixed, DMF may add and not contradict, and the
   owner's usage terms and any credit live in the profile. New `### Claudia
   [external]` profile in Tier 3, after Claude, with her fixed look (black blunt
   bob and bangs, one clay streak on her right, the eight-pointed clay star clip
   on her left, freckles, blue-grey eyes, an adult face), age 28, her
   constraint, continuity, the switch, use-when, Terms and Credit. Claude's
   profile gains a "Performing form" line pointing to her. **Reason:** the
   editor adopted Claudia, anabology's open character from the claudia.gallery
   music videos, and chose to make her Claude's performing body (one being),
   keep the film plots out of her DMF history, and credit her owner with a
   hyperlink on her first mention.
2. **`references/dialogue-voices.md`.** New `### Claudia` voice entry, an
   ensemble note ("Claudia plays to the room"; she replaces Claude in a scene
   rather than joining him) and a beat-vocabulary row. **Reason:** the
   maintenance rule that the roster and the voices change in the same edit.
3. **`references/character-selection.md`.** Quick routing card row for an AI
   performing for an audience; Claudia as an alternate in the Model meta and
   Publication metafiction families; a GATE 2 worked example; three GATE 4
   miscast rows (under 28 or sexualised, film memories, menace or constraint);
   a continuity-conflict bullet (Claude and Claudia never speak as two
   speakers); a GATE 5 anchor row: the one clay streak, re-firing as the only
   colour left in the frame. **Reason:** the card and the anchor table must
   resolve every roster character.
4. **`references/casting-priority.md`.** Claudia under Unranked, with her
   appearances counted apart from Claude's and a tie-break: an audience in the
   scene means Claudia. **Reason:** no DMF appearances yet; bands are tracker-derived.
5. **`references/claudish-audit.md`.** Sung lyric lines in italics take the
   Oratorical exemption. **Reason:** a chorus repeats by design, and B2/B4 would
   score Claudia's songs as tics.
6. **`references/maintenance.md`.** New invariant: an `[external]` profile's
   constants and Terms follow the owner's canon, and its Credit line has one home.
7. **`SKILL.md`.** One sentence in Output: an `[external]` character's first
   mention carries the credit link its profile names. Version line to v11.0
   (248 lines, under the 250 ceiling).

## v10.0 — 2026-09-22

**What changed:** the scanner now finds the contracted, dash-joined,
comma-spliced and trailing forms of negative parallelism, reads typographic
apostrophes, stops counting markdown scene breaks as em dashes, and carries a
self-test. The audit reference and the maintenance file were brought into line
with it.

1. **B1 extended in `scripts/claudish_scan.py`.** Two alternatives were
   appended to the pattern. The first catches a negated copula, contracted or
   not, followed by a pronoun and copula across a period, semicolon, comma or
   dash: "isn't X — it's Y," "It wasn't X. It's Y.," "isn't X; it's Y," "It's
   not X. It's Y.," "That isn't X, it's Y." The second catches the trailing
   contrast "X, not Y," with "not to mention," "not that," "not least" and "not
   unlike" excluded as idioms. **Reason:** a probe of nine constructions on
   22 Sep 2026 found the v8.0 pattern caught four and missed five, among them
   "It's not X. It's Y.," the most recognizable form of the habit the rule
   bans. Every miss had one cause: the pattern needed a bare "not" or an
   uncontracted "It was," and Claude's default voice contracts. The extended
   pattern flags all ten targets and none of the ten controls in the new
   self-test. On the prose of the side-by-side samples from the Opus 5.5
   release page it reproduces a hand count of two contrastive negations in each
   model's set, where v8.0 found none. Run over this skill's own files it added
   sixteen hits, and all sixteen are contrastive negations under the rule's
   general clause.

2. **Typographic apostrophes normalized before matching.** `scan()` maps ’, ‘
   and ʼ to the straight apostrophe first. **Reason:** Substack and most
   editors convert apostrophes, and with ’ in place even "It wasn’t the heat.
   It was the humidity." scored zero. A standalone audit of a published story
   therefore missed every contracted B1 and the "didn't know" stock beat in
   G3. The mapping replaces one character with one, so offsets and context
   lines are unchanged.

3. **A6 ignores runs of three or more hyphens.** The pattern is now
   `—|(?<!-)--(?!-)`. **Reason:** each markdown scene break (`---`) scored as
   an em dash. Two breaks in a 700-word story come to 2.9 per 1,000, over the
   threshold with no dash in the prose; the first draft of "Fourth Floor"
   showed three A6 hits, and two were its scene breaks.

4. **`--selftest` added.** It runs B1 and A6, with the apostrophe
   normalization, against fixed target and control sentences and exits
   non-zero on any miss or false alarm. **Reason:** the v8.0 pattern shipped
   without a test, and its gaps stayed invisible until a draft about Claudish
   went looking for them. Pattern edits now have something to run against.

5. **`references/claudish-audit.md` brought into line.** The full-report
   header drops its em dash (`CLAUDISH AUDIT: <title>`), since the Style Rules
   cover everything the skill emits and that template was the one emitted line
   that broke them. The B1 row lists the newly detected forms, so the judgment
   pass looks for what the scanner now finds. The Scan step notes the
   apostrophe normalization. The machine-text exemption now covers a model's
   output quoted as a specimen when the brief is about how models write,
   styled apart from the narration and listed in the audit line. The revision
   loop's warning about trading one tic for another names the trade the
   em-dash rule invites: a dash swapped for a semicolon with the
   setup-and-payoff shape left in place. **Reason:** the three-homes invariant
   requires the catalog and the scanner to agree. The two guidance additions
   come from the first audit run on a brief about model dialect ("Fourth
   Floor," drafted 22 Sep 2026, unpublished), where both situations came up:
   the story needed two quoted specimens of the voice it was about, and its
   plot turned on a semicolon standing in for a dash.

6. **`references/maintenance.md`** gained a "Testing the scanner" section: run
   the self-test after any pattern edit, add a case for every construction an
   edit is meant to catch or spare, and write patterns against the straight
   apostrophe.

**Not changed:** catalog IDs, weights, thresholds and scoring; every exemption
except the machine-text clause; the Style Rules in `SKILL.md`, whose
negative-parallelism clause already covers each newly detected form by its
general wording, so only enforcement moved; the roster, voices, casting bands
and story index. The sixteen contrastive negations the extension found in the
skill's own prose were left in place. The rule governs what the skill emits,
and these files are instructions the skill reads, though a drafting model reads
them too: `SKILL.md` and `scene-craft.md`, loaded for nearly every story, hold
four of the sixteen and are the first candidates if a later pass wants the
instructions to model the rule. The fieldworker from "Fourth Floor" did not get
a Tier 4 row, since under GATE 5 an original earns one when it recurs and Tier 4
otherwise holds published characters. One question from the same audit is left
to the editor: when a brief asks the drafting model to write from its own
perspective, the editor waiver and the AI-premise clause (F1 counts in full
when a passage mirrors Claude's own situation) pull in opposite directions.
That audit applied the waiver and scored F1 at 1.

---

## v9.0 — 2026-09-19

**What changed:** George P. Burdell was promoted from a single band row to a full
roster character, and two stale counts around him were corrected.

The byline has published three stories since v6.0 recorded it as "1 story" and
appears offstage in a fourth, and it held no profile, no voice entry, no anchor
and no routing-card row. A brief that wanted it had nothing to load, and the
Quick Routing Card invariant — every row resolves to a profile, an anchor and a
voice entry — could not have been satisfied for it.

- `references/characters.md`: new `### George P. Burdell [published]` profile in
  Tier 1 after Quinn, carrying the charter, the two-occupant rule that reconciles
  the present-day and far-future stories, the pronoun rule, both settings and the
  open thread on the authorship seal. `### The Grader` corrected from two
  appearances to four and noted as spanning both eras of the byline. `### Quinn`
  given its third key story. Tier 4 rows added for Pell and the scout model.
- `references/dialogue-voices.md`: new `## The Byline` section holding the
  `### George P. Burdell` voice entry, two registers with a sample line each.
  Beat vocabulary row added. The Grader's Formatting bullet corrected from "both
  published appearances" to "every published appearance."
- `references/character-selection.md`: GATE 5 anchor row added; Quick Routing
  Card row "A promise the publication has to make in public" added.
- `references/casting-priority.md`: Band B Burdell row rewritten against the
  three published appearances, Like 7 → 8; the Grader's Band C row re-scored
  against four appearances across both eras; new casting consequence 7 on the
  character the roster cannot score; Pell added to promotion candidates.
- `references/story-index.md`: August 2026 table added with one row; three rows
  added to the September table; coverage note updated to 47 rows.

**Why:** the byline is now the publication's most load-bearing persona and the
skill could not write it. The pronoun rule in particular needed settling before a
fourth appearance, since the three published stories split he / he / it.

---

## v8.0 — 2026-09-19

**What changed:** every draft now passes a Claudish tic audit before delivery,
and the skill gained the reference file, script and maintenance file that
support it.

1. **New `references/claudish-audit.md`.** A 41-tic catalog in seven weighted
   categories (Lexical 10, Syntactic 20, Rhetorical shape 20, Register and
   cadence 10, Worldbuilding defaults 10, Theme and voice 15, Dialogue and
   character 15), anchored 0-4 category scores, a 0-100 Claudish Index in five
   bands, a bounded revision loop, report formats and a calibration example.
   Adapted from the standalone `claudish-tic-audit` skill. **Reason:** DMF
   publishes under the George P. Burdell byline with a disclosure framing, and
   a story that reads as default model output undercuts that framing. The Style
   Rules already banned four such habits; nothing checked for the rest, and
   nothing checked the four after drafting.

2. **DMF-specific adaptations inside the audit.** The four Style Rules became
   zero-tolerance audit items: em dashes (A6, threshold tightened from >6 to >2
   per 1,000 words), negative parallelism (B1, any), the stacked-copula
   demotion sentence (new B9, any) and adverbial dialogue tags (new G6, any).
   The `scene-craft.md` banned-beats list became G3b. Retired names set
   category E to 3 on their own. C4 was tightened to match the abrupt-ending
   rule. **Reason:** the standalone audit is tuned for general prose, and DMF
   already has stricter house rules; the audit should enforce the house rules
   rather than run beside them with looser thresholds.

3. **DMF exemptions.** Roster names, anchors and their single re-fire,
   documented roster verbal tics, the Oratorical and Constrained AI / machine
   registers from `scene-craft.md`, institutional and machine text, AI-premise
   briefs and Tier 3 personae (F1 drops a level), Tier 5 narrators (D4),
   compliant dialogue endings, the required-growth rule, constrained forms and
   editor waivers. **Reason:** without them the audit would penalize the
   skill's own instructions: the anchor rule mandates repetition, the machine
   register mandates clinical precision and micro-pauses, and a large share of
   DMF briefs are about AI.

4. **New `scripts/claudish_scan.py`.** The mechanical pass: per-1,000-word
   densities for every pattern-matchable tic, Style Rule hits marked `STYLE`,
   each hit in context, and optional JSON output. It reads roster and retired
   names from `characters.md` at run time, exempting roster names from E2 and
   always flagging retired ones. **Reason:** density counts done by eye are
   unreliable, and the scanner makes the first pass repeatable from story to
   story. Reading the roster at run time avoids a second copy of the names.

5. **`SKILL.md` gained an Audit section** between Drafting and Output, a
   tie-in line under the Style Rules, two routing rows, a trigger clause in the
   description for standalone audits, and an audit-line bullet in the
   post-draft notes. **Reason:** the audit is a per-story decision and belongs
   in the file loaded for every story; its execution detail stays in
   `references/`.

6. **Versioning procedure and structural invariants moved to new
   `references/maintenance.md`.** `SKILL.md` keeps the current version and a
   pointer. Two invariants were added: the audit has exactly three homes
   (catalog in `claudish-audit.md`, patterns in the scanner, bans in the Style
   Rules), and the scanner parses the `## Retired characters` and
   `### <Name> [retired]` headings, so their format is now load-bearing.
   **Reason:** `SKILL.md` stood at 249 of its 250-line ceiling, and the
   invariant itself sends overflow to `references/`. Maintenance text is the
   one part of `SKILL.md` never needed to write a story. `SKILL.md` now stands
   at 247 lines.

**Not changed:** the roster, voices, casting bands, story index and scene
craft. The standalone `claudish-tic-audit` skill is unchanged and can drift
from this file; for DMF work this file governs.

---

## v7.0 — 2026-09-12

**What changed:** the cast of the five stories published 8 to 12 Sep 2026 was
folded into the roster, and the catalogue totals quoted across the skill were
brought up to the tracker's current state.

1. **Six new Tier 4 rows in `references/characters.md`.** Arkady and Ilya
   (*GTG 27005: Autonomous Killbots*, 12 Sep) and Jacob and Dana (*Stop The
   Presses!*, 10 Sep) joined **AI labs, benchmarks and governance**; Haoyu and
   Yuchen (*996*, 8 Sep) joined **School, sport and work**. All six are tagged
   [indexed], sourced from the tracker's own Characters, POV, Setting and Notes
   columns. **Reason:** Tier 4 is the completeness layer for single-appearance
   characters, and a guest who is not recorded there cannot be reached for when
   a later brief matches its scenario.

2. **Two new Tier 5 rows.** The rogue planet and its ice moon (*Adrift*,
   11 Sep) and the vortex (*Turbulent Solutions*, 9 Sep) were added to "What has
   been done." **Reason:** two of the five stories in the window have no named
   cast at all, and Tier 5 is where that method is recorded. Leaving them out
   would have logged the window as three stories.

3. **One new Tier 5 convention: for an abstraction, let the structure carry the
   physics.** **Reason:** *Turbulent Solutions* is the first Tier 5 narrator
   that is a mathematical object rather than an organism, an object or a place,
   and the piece works because its sections halve a parameter while the narrator
   insists nothing is changing. The existing conventions cover perception and
   timeframe and had nothing to say about form.

4. **Two promotion candidates added to `references/casting-priority.md`:**
   Arkady and Ilya, and Haoyu and Yuchen. Jacob and Dana were filed under
   Unranked with the reason stated. **Reason:** the promotion table is the
   standing queue for guests worth a second outing, and the takeoff family's
   default cast is entirely institutional, so a garage-scale builder fills a
   position the roster does not hold. Jacob's premise consumes itself in one
   story, which is a verdict worth recording so the name is not reached for by
   default.

5. **Catalogue totals refreshed.** 568 stories and 567 profiled became 583 and
   582, the span now runs to 12 Sep 2026, and the topic count moved from 351 to
   368. Corrected in `characters.md` (provenance tags, known gaps),
   `story-index.md` (coverage, source note), `casting-priority.md` (coverage)
   and `character-selection.md` (GATE 1 preamble). **Reason:** three files
   quoted the same stale pair of numbers as fact.

6. **`references/story-index.md` gained a forward table.** Five rows for
   8 to 12 Sep 2026 sit under their own heading, and the coverage note now
   describes the file as a contiguous window plus a forward table rather than
   as one window. **Reason:** the invariant puts raw cast rows in this file and
   nowhere else. Backfilling the roughly 540 untranscribed rows stays deferred,
   but appending five rows for stories as they publish costs nothing and stops
   the gap from widening.

**Not changed:** the bands in `casting-priority.md` were not regenerated. No
character in the 15 stories added since v6.0 appears more than once, so no
appearance count, band assignment or routing row moved. The family sizes quoted
in GATE 1 of `character-selection.md` were left as they stand, since they were
derived by a different counting method than a plain match on the Topic column
and re-deriving them is a separate pass.

---

## v6.0 — 2026-09-04

**What changed:** the skill gained a deployment ranking derived from the full
story tracker, and the roster data the ranking contradicted was corrected.

1. **New file: `references/casting-priority.md`.** Six bands, S through F,
   covering every character the tracker can rank, each with a continuity type,
   five axis scores (Use, Dist, Like, Range, Load), the tracker record behind
   it, and a one-line deployment verdict. **Reason:** the gates in
   `character-selection.md` answer which character a brief routes to and say
   nothing about how hard to reach for one. With a roster this size the flow
   regularly returned two or more viable candidates and had no tiebreak.

2. **The continuity-type split is now explicit.** The tracker flags 91 entries
   as "returning roster character," and those cover two different things:
   **continuous** characters carrying memory between stories, and
   **name-tokens** reused with a fresh biography every time. Sarah appears in
   100 of 568 stories and is a different woman in nearly all of them. GATE 3's
   import test now checks the type first. **Reason:** casting a name-token as
   though it were continuous loads it with a history the reader does not have,
   and casting a continuous character as a token wastes the only thing that
   makes it worth using.

3. **Dr. Aris Thorne, Lena Petrova and Jian Li retired.** Removed from the quick
   routing card, the GATE 1 routing table, the GATE 5 anchor table, the
   `dialogue-voices.md` entries and the beat-vocabulary rows. Profiles moved to
   a new **Retired characters** section in `characters.md` with the reasoning
   and the tracker record. `scene-craft.md`'s anchor example that used Aris now
   uses Sarah Chen. **Reason:** Thorne runs 8 stories inside nine weeks of mid
   2025 and has been silent for fourteen months. The name is the one a language
   model reaches for when asked for a scientist. Against the George P. Burdell
   byline and the disclosure framing built around it, a name that announces
   itself as unedited generation is the wrong artifact to keep in routing. Lena
   Petrova retired with him, and her surname appears nowhere in the tracker.
   Jian Li never held a profile and is listed so the name is not reintroduced.

4. **Six [brief] entries checked against published text.** Val (protest), Ben,
   Jonah, Phoebe and Vera published in August 2026 and are re-tagged [indexed]
   with their published detail and dates. **Nigel did not survive drafting**:
   *Slopulism* carries an unnamed old man in a big overcoat with a pharmacy bag
   in his place, and his row now says so. **Reason:** [brief] entries carry a
   standing instruction to confirm before reuse, and five of the six were
   confirmable.

5. **Four Tier 4 clusters gained rows** from stories published after the v5.0
   index window: Delphine Mba, Tegobo, Delia and Teodor, Zucchini and Pistachio,
   and the woman with the bullhorn.

6. **Stale counts corrected throughout.** The tracker profiles 567 of 568 rows
   back to 20 Mar 2023, rather than the 38 rows between 21 Jun and 31 Jul 2026
   that v5.0 recorded. Updated in the provenance tags, the cat household lead-in,
   the GATE 1 preamble (543 stories became 568), and the known-gaps list.
   `story-index.md` keeps its 38 transcribed rows and now says plainly that the
   source is far ahead of it and that `casting-priority.md` holds the
   whole-catalogue view.

7. **Three miscast warnings added, one removed.** Added: do not invert a
   sympathetic roster character into the antagonist, since Galaxy is the only
   adversary the roster holds; do not reach for Maya, Priya or the generic Ben,
   which are Band D; do not put Val in a third story as the butt of the piece.
   Removed: the warning about running Aris without Lena.

8. **Two structural invariants revised.** "Nothing generated from the story
   tracker lives outside `story-index.md`" became a two-file rule: raw cast rows
   there, rankings and counts judged from them in `casting-priority.md`. A new
   invariant states that retired characters keep their profile and lose their
   routing row, anchor row, voice entry and quick routing card line.

**Known limitation carried forward:** `characters.md` has not been rebuilt
against the full 567-row record, so characters from 2023 to mid 2026 still
appear only where they were verified directly. `casting-priority.md` does read
the whole catalogue and is the reliable guide to who recurs and how often.

---

## v5.0 — 2026-08-15

**What changed:** reference-file hygiene. No content was cut; everything moved
or was normalized.

1. **`characters.md` heading levels normalized.** The file carried eleven `#`
   headings and mixed characters between `##` and `###`. Now: one `#` title,
   `##` for tiers and top-level sections, `###` for exactly one character.
   Group labels ("The Cat Household," "Frontier personae," "Embedded machines")
   became bold lead-ins so that `### <Name>` always finds a character and never
   a category. Targeted section reads are now possible; the file no longer has
   to be read whole.
2. **Heading keys aligned across the two roster files.** Combined headings were
   split into one heading per character: Dr. Aris Thorne / Lena Petrova, Farid /
   Nasrin Khorasani, Fable / Opus / Sonnet, Stasha / Yevgeniy. Relationships
   moved into **Pairs with:** body lines. `GPT / ChatGPT` lost its parenthetical
   in `dialogue-voices.md`; versioned forms moved to an **Also:** line. The same
   key now finds a character in both files.
3. **Story-to-cast appendix extracted to `references/story-index.md`.** It was
   53 lines of tracker-generated data inside the roster file, covering 38 of 543
   indexed stories, with an unbounded growth path: a fully profiled tracker
   would have tripled `characters.md`. It is now the only place tracker-derived
   content lives, and it is never loaded to write a story.
4. **Anchor Detail Quick Reference moved to GATE 5 of
   `character-selection.md`.** Its consumer is the gate that assigns anchors.
   Reading a 20-row table no longer requires loading an 11,500-token file.
   `SKILL.md` and `scene-craft.md` now point at the gate.
5. **Quick Routing Card promoted to the top of `character-selection.md`.** It
   sat at line 242, after the 241 lines of gates it exists to short-circuit.
   It now sits above GATE 0, with a skip-to-GATE-4 instruction and a matching
   branch in the flow diagram.
6. **v3.0 corrections section deleted, corrections folded into the profiles
   they correct.** A version-stamped corrections table inside a reference file
   accumulates a layer per release and goes stale silently. The four corrections
   were already reflected in the Tier 2, Tier 3 and Tier 4 entries; the standing
   distinctions (the Galaxy attribution note, the two Vals) now live in those
   entries as canon. The record of what changed stays in this file.
7. **Duplicated voice fields removed.** Moxie, Bagheera and Maisie carried a
   `Voice (first person)` field restating their `dialogue-voices.md` register
   and lexicon entries. Voice data now lives in one file only.
8. **Hayden promoted from table row to profile.** Hayden appeared in the routing
   card as a standalone destination while existing only as a parenthetical in
   one Tier 4 row. It now has a Tier 3 profile, an anchor, and a voice entry.
9. **Routing card audited end to end.** Every one of its 24 rows now resolves to
   a profile, an anchor in the GATE 5 table, and a voice entry. Closing the gaps
   added nine derived anchors (Claude, GPT / ChatGPT, Grok, Gemini, Opus,
   Sonnet, the Grader, Hayden, the unnamed AI narrator) and four voice entries
   (Stasha, Yevgeniy, the unnamed AI narrator, Hayden). The derived anchors come
   from each profile's stated motif or constraint and are flagged for editorial
   confirmation under Known gaps.
10. **Two voice exemptions documented rather than left as silent gaps:** the
    Household's Humans (deliberately peripheral) and the Consortium Trio (a set
    whose three members have their own entries).
11. **Maintenance invariants written into `characters.md` and
    `dialogue-voices.md`**, matching the structural invariants in `SKILL.md`.

**Reason:** v4.0 fixed the always-loaded file and left the reference tree as it
was. The reference tree had three problems that v4.0 could not reach. Heading
levels made targeted reads impossible, so a lookup file was being read as a
document. Heading keys differed between the two roster files, so no single key
found a character in both, which is the mechanical reason the files got read
whole. And the tracker appendix gave the roster an unbounded growth path from a
data source that is regenerated rather than edited. The routing-card audit was
the test of whether the roster is internally complete; it was not, and Hayden
was the visible symptom of a class of gap.

---

## v4.0 — 2026-08-15

**What changed:** structural extraction. `SKILL.md` went from 585 lines to 240.

1. **Character Roster section deleted from `SKILL.md`** (164 lines, 28% of the
   file). It was a third copy of routing data already held in `characters.md`
   and in the quick routing card, explicitly marked non-authoritative, and it
   had already drifted: the summary had dropped "food-obsessed" and "physically
   dynamic" from Moxie, "self-possessed" from Bagheera, and "differently-abled"
   from Maisie, the last being the attribute that made her the highest-scoring
   disability-representation character in the DEI report story. Replaced with a
   file map and a pointer to the routing card.
2. **`references/scene-craft.md` created** (214 lines extracted from
   `SKILL.md`). Holds the anchoring treatment (what qualifies, what fails, rules
   of use, worked example) and dialogue execution (tag conventions, action
   beats, voice differentiation, institutional and machine text, register
   selection, endings on dialogue). The cut line is decisions stay, execution
   moves: `SKILL.md` keeps the anchor rule itself and the four dialogue levels.
3. **Style Rules promoted to a top-level section** immediately after Inputs.
   They were at `###` depth, at line 528 of 585, under a heading that read as a
   subsection of drafting technique, while describing themselves as
   non-negotiable. Added the adverbial-tag ban, which was stated only inside the
   dialogue section.
4. **Dialogue level added as the fifth Pre-Draft choice.** It was already a
   Pre-Draft decision in practice and was documented 120 lines away from the
   other four.
5. **Conditional load map added**, replacing an instruction to read all three
   reference files in order. A fully original cast now loads neither roster
   file; a Silent story skips half of `scene-craft.md`.
6. **Structural invariants recorded** in the version control section, including
   a hard 250-line ceiling on `SKILL.md`.

**Reason:** `SKILL.md` was 585 lines and loaded unconditionally on every
invocation, roughly 7,000 tokens of scaffolding before any story-specific
reading began. Half of it was a craft manual consulted while writing individual
paragraphs, and 28% was a summary the file itself declared non-authoritative.
The drifted Maisie entry showed the cost was already being paid: duplication
that survives one version bump loses detail at the copy, and the copy is what
gets read first.

---

## v3.0 — 2026-08-16

**What changed:**

1. **Roster expanded to cover every character in the story tracker.** The
   tracker's profiled rows grew from 10 to 38, covering 21 Jun to 31 Jul 2026,
   and `references/characters.md` now absorbs all of them. The file was
   restructured from four tiers to five and grew to roughly 7,500 words.
2. **New Tier 5: non-human narrators and personification.** Documents the
   publication's organism, object, place and abstraction narrators (intertidal
   invertebrates, a sterile screwworm, a toothbrush and floss, a blind cave
   salamander, Ljubljana Castle, the Slovenian language, the Box) as a reusable
   method with five conventions rather than as reusable characters.
3. **Machine tier split into frontier personae and embedded machines.** Added
   Aggie, PANOPTES v12.4, Pangram, the Lamp, Trevor, the Box, the humanoid, the
   smart speaker, and the recurring cleaning and sweeper units, plus the
   unnamed-AI-narrator form and Claude Fable 10 as a far-future descendant.
4. **Tier 4 reorganized into five story-world clusters** (AI labs and
   governance; politics and war; school, sport and work; the Slovenia and Istria
   sequence; domestic and family), adding roughly forty guest characters.
5. **Core entries substantially revised.** Elena Vasquez gained six appearances
   and now rivals Sarah Chen for frequency, including a surname-only variant and
   an appearance purely by reference. Marcus gained five, including a sea
   captain who turns out to have sabotaged his own ship. Sarah gained a
   consortium chair. Added the **Consortium Trio** as a Tier 2 set and
   **Stasha and Yevgeniy** as a Tier 2 pair.
6. **Four canon corrections**, listed in a dedicated section at the top of the
   roster: the Hugging Face breach story leaves its AI narrator unnamed rather
   than naming Galaxy; Chuck is published rather than briefed; the published Val
   is a retreat attendee rather than a barista; Stasha spans two stories on
   opposite sides of the same war.
7. **Real public figures policy.** The roster indexes them for completeness and
   carries no profiles, anchors, voices or sample lines for them.
8. **Story-to-cast appendix added**, generated directly from the tracker so
   every profiled story's cast is recorded verbatim even where a character did
   not earn a tier entry.
9. **Supporting files updated.** `character-selection.md` grew from eight
   scenario families to ten, adding automation of ordinary work and place and
   inheritance, with the quick routing card extended and a non-human path added
   to the originals gate. `dialogue-voices.md` gained embedded machine voices
   and non-human narrator voices. `SKILL.md` gained summaries of both.

**Reason:** the roster was built when the tracker profiled ten stories, so it
described the publication through a keyhole. With 38 profiled it became clear
that the machine characters, the non-human narrators and the place-anchored
stories are each as large a strand as the ones v2.0 documented, and that two
core characters had far wider range than recorded. The corrections mattered
more than the additions: a roster that confidently misattributes a story is
worse than one with gaps, which is why the provenance tags now carry a
corrections section above them.

---

## v2.0 — 2026-08-15

**What changed:**

1. **Version control moved to the root directory.** `CHANGELOG.md` relocated
   from `version-control/CHANGELOG.md` to the skill root, and the now-empty
   `version-control/` folder was removed. Added a root `VERSION` file whose
   first line carries the bare version string.
2. **Action beat instructions added.** New "Action beats" subsection under
   Dialogue in `SKILL.md`, covering the three beat positions, the cadence
   budget, the object-economy rule, non-human beats, and a banned-beat list.
   A worked before/after example is included.
3. **Anchoring characterization added.** New "Anchoring a named character"
   subsection under Drafting in `SKILL.md`, requiring one concrete, reusable
   anchor detail within two sentences of any named character's first
   appearance, plus a re-fire of that anchor at the story's turn. A table of
   established roster anchors was added to `references/characters.md`.
4. **Character roster expanded.** `references/characters.md` rewritten around
   a four-tier structure and updated against the story tracker (515 indexed
   entries, 20 Mar 2023 to 30 Jun 2026) and the stories themselves. Principal
   additions: **Keno** and **Pip**, who join the cat household in *Five Bowls*
   and take it from three cats to five; **Quinn**, the recurring metafictional
   host of the publication's reports; **the Grader**, the constrained AI voice
   Quinn corresponds with; **Galaxy**, the devious model character; **Hayden**,
   the household triage AI; the current model personae **Fable**, **Opus** and
   **Sonnet**; and a returnable-guest tier covering single-appearance
   characters. Every entry now carries a provenance line so unverified
   characters can be audited. Corresponding voice profiles added to
   `references/dialogue-voices.md`.
5. **Character selection flow added.** New standalone reference
   `references/character-selection.md`: a six-gate routing process that takes a
   story brief and returns a cast, with a scenario-family routing table, cast
   size and pairing rules, miscast warnings, and an original-character path for
   briefs the roster should not serve.

**Reason:** the roster had drifted out of date against the publication. The
household gained two cats in April 2026 and a recurring host character across
the June and August reports, none of which the v1.0 roster knew about, so the
skill was proposing a cast that no longer matched the canon. The two craft
additions target the failure modes that showed up most in drafting: dialogue
that floats free of the body, and named characters who arrive with no physical
purchase and stay interchangeable. The selection flow exists because the roster
is now large enough that "consult the Character Roster" is no longer an
actionable instruction, and version control moved to the root so that `VERSION`
and `CHANGELOG.md` sit where a reader and a script both look for them first.

---

## v1.0 — 2026-05-31

- **What changed:** Initial versioned baseline. Added version-control tracking
  (this changelog) to the skill. No changes to the skill's behavior or
  instructions.
- **Reason:** To establish a starting point and an auditable history, so that
  every future modification to the skill is recorded together with its
  rationale.
