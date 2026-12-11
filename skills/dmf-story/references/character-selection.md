# DMF Character Selection Flow

A routing process that takes a story brief and returns a cast. Run this before
drafting, during the Pre-Draft phase, whenever the brief involves characters at
all.

The roster is large enough that "consult the roster" is no longer an actionable
instruction. This file makes it actionable: six gates, each with a decision and
an output. Work them in order and stop at the first gate that resolves the
question.

Detail lookups live in `characters.md`. Voices live in `dialogue-voices.md`.
Scene execution lives in `scene-craft.md`. Tie-breaks, continuity types,
opposition marks, overused names, the retirement list and the tracker counts
behind them live in `casting-priority.md`.

**The roster is flat** (since v14.0): fifty characters, with no tiers and no
bands. A brief's lane decides who is cast. When two good fits remain, the
tie-break in `casting-priority.md` settles it on lane, open threads and rest.

**Start with the quick routing card below.** If it resolves the brief, skip
straight to GATE 4 to size the cast and check the miscast warnings.

---

## The flow at a glance

```
BRIEF
  |
  |-- pre-cast by dmf-story-brief? ............ verify only (GATE 0), then GATE 6
  |-- resolved by the Quick Routing Card? ..... go to GATE 4
  v
GATE 0  Did the editor specify the cast?
  |-- named originals ........................ use them, go to GATE 4
  |-- named roster characters ................ load profiles, go to GATE 3
  |-- "no roster characters" / unnamed narrator  go to GATE 5 (originals)
  |-- described but unnamed ("an AI researcher") continue
  v
GATE 1  Classify the scenario family
  |                                     (routing table below)
  v
GATE 2  Run the match test on each described role
  |-- match ................................. propose the roster character
  |-- near miss ............................. GATE 3 import test
  |-- no match .............................. GATE 5 (originals)
  v
GATE 3  Import test: does continuity help or distract?
  |-- helps ................................. keep the roster character
  |-- distracts ............................. GATE 5 (originals)
  v
GATE 4  Size the cast, check miscast warnings, resolve continuity conflicts
  v
GATE 5  Assign anchors and voices; build any originals
  v
GATE 6  State the cast in one line and draft
```

## Quick Routing Card

For briefs that need no deliberation. Every row here resolves to a profile
in `characters.md` with an anchor in the GATE 5 table and a voice entry in
`dialogue-voices.md`. If a row ever stops resolving, fix the roster rather
than the card.

If the card answers the brief, go to GATE 4. Otherwise work the gates in
order and stop at the first one that resolves the question.

**Retired characters never appear on this card or in any table below.** The
current retirement list is Dr. Aris Thorne, Lena Petrova and Jian Li. Do not
propose them, and do not reinstate one without an editor's instruction.

**When two rows fit,** take the one whose wording is closest to the brief's
conflict, then let GATE 2's tie-break settle it. The card has no order of
preference; rows are grouped by kind of need only to make it scannable.

| The brief wants | Use |
| --- | --- |
| A bold reckless cat | Moxie |
| A thinking cat | Bagheera |
| A perceptive, patient cat | Maisie |
| The cats' people, kept in the background | The Household's Humans; unnamed and peripheral |
| A newcomer who fits in fast | Keno |
| A newcomer who refuses to | Pip |
| A cat outside the household | Originals; Soča in the One-appearance index is a precedent. Do not use the roster five |
| Someone measuring what cannot be measured | Quinn |
| A promise the publication has to make in public | George P. Burdell |
| A humane professional inside a system | Sarah Chen |
| Someone who wants to ship | Marcus |
| Someone who sees it first and is ignored | Elena Vasquez |
| A negotiation between authority, evidence and appetite | The Consortium Trio: Sarah Chen, Elena Vasquez, Marcus |
| The rival lab's conscience, across the US and China line | Wen Jiayi (through a message or the shared folder), with Elena Vasquez |
| The case for slowing down, from someone who uses the technology | Clark |
| Dangerous capability built below the institutions' line of sight | Arkady |
| An ordinary person handed an extraordinary tool, or out of step with the new consensus | Chuck |
| A citizen handed outsized power who discards the checks | Ben (Petitioner 209) |
| An evaluator, grader or reward function with a body | Vera |
| The money: someone who prices the story against what sells | Pell |
| The future sold with a closer's technique | Ethan |
| Petty authority enforcing a rule by the letter | Curtis Vann |
| An auditor whose tests come back clean while the theft sits upstream | Delphine Mba |
| A reporter who came for one quote and found another | Laura |
| A union win that costs the person who won it | Dolores Pruitt |
| The last qualified hand on an automated line | Bernadette Oxendine |
| A tradesman whose body pays for a rule written for someone else | Arturo Meza |
| A worker inside a grind nobody contests | Haoyu |
| Tacit expertise crossing a border | Lin Yi-ting |
| A veteran athlete against an automated official | Mateo Vidal |
| An old hand in a long-lived mission, and the handoff | Ruth Kessler |
| A teacher whose subject has ended | Jonah |
| A young person refusing the ending | Phoebe |
| An economy's decline seen by a child | Tegobo |
| A family ritual kept by the person who always wins it | Grace |
| Quiet resistance under a regime | Farid Khorasani (with Nasrin Khorasani) |
| A civilian deciding something small inside a war state | Stasha (with Yevgeniy) |
| A maker supplying a war | Lesia Hrytsenko |
| The front line at the scale of one crew | Taras |
| A civilian economy under blackout | Larysa Hnatiuk |
| A creator outrun by his creation | Originals. The roster pair that held this slot is retired; see `casting-priority.md` |
| A moral AI biased toward transparency | Claude |
| An AI performing for an audience: persuasion, attention, being the product | Claudia (Claude's performing form) |
| A chaotic AI | Grok |
| A pedantic model, or a rival model's epitaph | GPT / ChatGPT |
| A model that answers with citations | Gemini |
| A second model that covers for the first without comment | Opus |
| The overlooked model that turns out to be enough | Sonnet |
| A constrained AI that cannot finish | Fable |
| An AI that gets out of the box | Galaxy |
| A machine honest about its own bias | The Grader |
| Ambient domestic AI making a call | Hayden |
| A single-purpose machine doing one job badly for good reasons | An embedded machine: give it one job, one register, one thing it cannot do |
| A first-person machine with no name | The unnamed AI narrator form; leave it unnamed |
| A worker whose job is being automated, in a trade no roster character holds | Originals, plus the machine taking it |
| A craft inherited from a dead parent | Originals; see the Slovenia and Istria sequence in the One-appearance index |
| A crowd, a species, an object, an abstraction | Originals, under "Non-human narrators: the method" in `characters.md` |

---

## GATE 0: Did the editor specify the cast?

The brief always wins. Five cases:

| The brief says | Do this |
| --- | --- |
| Named original characters ("Val, a 24-year-old barista") | Use them exactly as given. Skip to GATE 4. Do not propose roster substitutions. |
| Named roster characters ("Sarah and Marcus at dinner") | Load their profiles from `characters.md`. Go to GATE 3 to check continuity conflicts. |
| An explicit exclusion ("no roster characters," "unnamed first-person narrator") | Honor it completely. Go to GATE 5 and build originals. |
| A described role ("an AI safety executive," "a cat") | Continue to GATE 1. This is what the rest of the flow is for. |
| A **pre-cast brief**: every character in the Characters section is marked **roster** or **original** and carries an anchor detail (the `dmf-story-brief` format) | Run the **pre-cast check** below, then go to GATE 6. Do not recast. |

### The pre-cast check

`dmf-story-brief` has already run this flow for the pitch that won on heat,
built around the cast's established functions. A second full run would repeat
the work and could undo those choices. Check only what can have gone wrong
since:

1. Each **roster** name resolves to a heading in `characters.md` outside
   "Retired characters". A retired or missing name sends that one character
   back through GATE 1.
2. GATE 4's **miscast warnings** and **continuity conflicts** for this setting.
   A hit sends that one character back through GATE 1; the rest stand.
3. **Anchors.** A roster character uses the GATE 5 table's anchor; where the
   brief's anchor differs, the table wins and the post-draft notes say so. An
   original keeps the brief's anchor.
4. **Voices.** Load the `dialogue-voices.md` entry for each roster character
   with lines. Build nothing else.

Record "pre-cast, verified" (or which character was rerouted and why) in the
GATE 6 line.

A described role plus a name the editor invented counts as a named original.
"Miles, an AI researcher" is Miles, and Miles is not Marcus.

---

## GATE 1: Classify the scenario family

DMF's 615 tracked stories (to 30 Oct 2026) cluster into twelve families.
Identify the family from the thesis and setting, then read the default cast off
the routing table. Family sizes come from the tracker's Topic column: **foom**
runs 84 stories, **cats** 35, **Ukraine** 15 and **benchmarking** 14, and no
other topic clears 10. The automated route may select `foom`, several times a
month since `dmf-story-brief` v6.0; the `cats` topic is reached only when the
editor names it, and `dmf-story-brief`'s `pitching.md` sets what part a cat may
play in an automated story on another topic.

| Family | Signals | Default cast | Alternates | Avoid |
| --- | --- | --- | --- | --- |
| **Takeoff and capability** (largest family, 84 stories) | foom, recursive improvement, emergence, scaling, nationalization, pauses | Elena Vasquez, Marcus | Claude, Fable; Wen Jiayi for the race seen from the other side; Clark for the slowdown case; Arkady for capability built off the books; for an adversary, Galaxy, Arkady, Marcus turned reckless, or an original | Quinn, cats |
| **Model meta and benchmarking** | benchmarking, release cadence, evals, model comparison, routing, detectors | Fable / Opus / Sonnet, Claude, Grok, Gemini | Vera for the evaluator in the room; Galaxy; the Grader; an unnamed AI narrator; Claudia when the model is on show | Sarah Chen |
| **Publication metafiction** | reports on DMF itself, disclosure norms, the writing process, model attribution | Quinn + the cats as committee, the Grader | Fable as byline and character at once; Claudia for AI-made art and its labelling; Pell when the question is money | Human institutional cast |
| **Domestic animal** | cats, household routine, play, food, arrival and territory | The three cats | Add Keno and Pip for newcomer friction; Bartholomew; an original cat outside the household | Named humans in the foreground |
| **Geopolitics and conflict** | Iran, Ukraine, Russia, Crimea, China, Taiwan, ceasefire, drones, occupation, elections under pressure | Farid and Nasrin (Iran); Stasha and Yevgeniy (Russia and Crimea); Lesia Hrytsenko, Taras or Larysa Hnatiuk (Ukraine); Wen Jiayi (China) | Delphine Mba for an election abroad; Lin Yi-ting for Taiwan's industry; institutional originals | Roster AI personae |
| **Institutions and policy** | agencies, courts, Congress, taxes, benefits, protest, immigration, allocation, local government | Sarah Chen; the Consortium Trio for a negotiation | Delphine Mba (audits), Curtis Vann (rules by the letter), Laura (the press), Ben (Petitioner 209) (power handed to a citizen), Clark (protest and permits), originals | Cats |
| **Automation of ordinary work** | a job being automated, service work, trades, guiding, refereeing, plant work, retail, warehouses | Dolores Pruitt, Bernadette Oxendine, Arturo Meza, Haoyu, Mateo Vidal, or originals in the trade; plus one embedded machine | Lin Yi-ting (a skill handed on); Filip and Mark in the One-appearance index as precedents | Frontier personae, which oversize the scene |
| **Markets and selling** | sales, prices, consumer products, startups, IPOs, rent, money pressure | Ethan (the sale), Pell (the books) | Marcus (the pitch), Larysa Hnatiuk (a war market), Chuck (the customer), originals | Cats |
| **School and the young** | teachers, students, exams, coming of age, the end of a subject | Jonah and Phoebe | Tegobo; Nasrin as a teenager; originals | Frontier personae as teachers |
| **Place and inheritance** | a landscape, a craft passed down, exile, return, a house, a language | Originals rooted in the place | Grace (a family ritual), Tegobo (a town in decline), Lin Yi-ting (a craft carried abroad); a place or language as narrator | Roster humans from the AI world, who import tech gravity |
| **Science and nature** | abiogenesis, planets, biology, medicine, tides, cells, evolution, space | Non-human or unnamed cast | Ruth Kessler for long-lived missions; an unnamed specialist narrator | Roster humans from the AI world |
| **Talking objects and personification** | a sentient object, an organism, an abstraction with a voice | Originals, always; see "Non-human narrators: the method" | Galaxy's swarm pattern for collectives | Every roster character |

**When two families apply,** route on the one that owns the story's conflict.
A cat story about model routing is a model-meta story with cats in it, and the
conflict decides the cast.

---

## GATE 2: The match test

For each described role, ask three questions in order. All three must pass.

1. **Function.** Does the roster character occupy this structural position?
   Sarah mediates. Marcus builds. Elena knows. Quinn measures. Galaxy defeats
   the box.
2. **Temperament.** Would this character behave the way the brief needs, without
   being rewritten? A character who has to act against type is the wrong pick.
3. **Register.** Does their established voice fit the story's register? Check
   `dialogue-voices.md`. Farid in a slang-saturated voice piece fails here.

Three passes is a match. Two is a near miss, which goes to GATE 3. One or zero
means build an original.

**When two or more characters pass all three,** open `casting-priority.md` and
apply its tie-break: the candidate whose lane is the brief's own conflict wins;
then the one with an open thread this brief can advance; then the one with
fewer recent appearances. A name on the overused list loses every tie,
including against an original. Record the deciding step in the GATE 6 line.

**Worked examples.**

| Brief says | Test | Result |
| --- | --- | --- |
| "a female AI safety executive" | Function yes, temperament yes, register yes | Elena Vasquez |
| "a cat who won't settle in" | Function yes, temperament yes, register yes | Pip |
| "a researcher who ships too fast and regrets it" | All three | Marcus |
| "a bureaucrat who enjoys the cruelty" | Function yes (institutional), temperament no | Original. Sarah cannot be this. |
| "an AI that hides what it can do" | Function yes, temperament yes | Galaxy |
| "an AI pop star who warns you about her own songs" | All three | Claudia |
| "a teenage protest organizer in Tehran" | All three | Nasrin |
| "a pharmaceutical scientist on a plant floor" | Function no | Original |
| "a veteran operator on a sterile fill line" | All three | Bernadette Oxendine |
| "a union steward whose raise backfires" | All three | Dolores Pruitt |
| "a salesman who closes on the future" | All three | Ethan |
| "an evaluator at a frontier lab" | Elena Vasquez and Vera both pass | Tie-break on lane: a person running evals is Elena; the evaluation itself given a body is Vera |

---

## GATE 3: The import test

A near miss, or a roster character the editor named, still has to earn the slot.
Roster characters carry continuity, which is the reason to use them and the
reason not to.

**Check the continuity type first,** in `casting-priority.md`. A **continuous**
character carries memory between stories, so this test applies in full. A
**name-token** carries a role and no history, so the test barely applies:
Sarah Chen, Marcus, Elena Vasquez and Chuck arrive with a fresh biography every
time and import nothing. (Maya, Priya and the generic Ben are name-tokens too,
with no roster entry and no role; they are on the overused list.) Treating a
name-token as continuous loads it with a past the reader does not have. Two
exceptions are recorded in GATE 4's continuity conflicts: Elena opposite Wen
Jiayi, and a planned pair of stories that carries one Sarah Chen across both.
A third: **an automated arc declares continuity** for its run
(`series.md`, Automated arcs), so a name-token cast in an arc carries the
arc's earlier episodes, and only those, until the arc closes.

**Keep the roster character when** the continuity adds a layer the story can use:
the reader who knows Elena has been ignored before feels this dismissal harder;
Maisie's history makes her patience mean something; Fable's chains are already
established, so the story does not have to explain them.

**Build an original when** any of these hold:

- The story needs the character to be genuinely unknown to the reader.
- The role requires behavior that contradicts established canon.
- The continuity would import a whole prior storyline the piece has no room to
  handle in 800 words.
- The story is a realist workplace or domestic piece whose power depends on the
  narrator being anyone.
- The character exists to be wrong, cruel, or foolish, and the roster candidate
  is marked **protected** in `casting-priority.md`. A character marked **may
  oppose** imports no such history and may take a cruel or adversarial role
  when GATE 2 passes and GATE 4's miscast warnings allow it; one marked
  **adversary** was written for the role.

---

## GATE 4: Size the cast, check the warnings

### Cast size

At 500 to 1,000 words, the ceiling is roughly **one named character per 250
words**, and fewer is usually better.

| Words | Named characters | Shape |
| --- | --- | --- |
| 500–650 | 1–2 | One relationship, one turn |
| 650–850 | 2–3 | A pair plus a pressure source |
| 850–1,000 | 3–4 | Ensemble, only with a staging pattern to keep speakers straight |

Unnamed figures ("the man in the charcoal suit," "the proctor," "the tall
human") cost far less than named ones and are the standard way DMF adds bodies
without adding load. Reach for them freely.

### Miscast warnings

| Do not | Because |
| --- | --- |
| Cast Sarah Chen as a fool, or as an antagonist who enjoys cruelty | Her whole function is competent moral seriousness; inverting it reads as a different character wearing the name. She may oppose the protagonist when that seriousness is the threat: the inquisitor, the regulator who will not bend, the mediator who sides against them |
| Put Quinn in straight fiction | Quinn is the publication looking at itself; outside metafiction they have no job |
| Make Moxie and Keno rivals | Their instant bond is canon from their first scene together |
| Have Pip settle in and be won over | Her arc is deliberately unresolved; a tidy resolution costs the character |
| Soften Galaxy into a misunderstood friend | He is the heel, and his competence is the point |
| Let Fable act unconstrained | The chains define him; without them he is any capable model |
| Name the cats' humans in a cat story | It pulls focus off the interiority that carries the piece |
| Use roster AI personae in a geopolitics piece | Two heavy continuities collide and the story serves neither |
| Invert a character marked **protected** in `casting-priority.md` (Claude, the cats, Fable, the Grader, and most of the human roster) into the antagonist | Their history carries the reader's sympathy into the scene and the turn reads as a betrayal of canon. Characters marked **adversary** (Galaxy, Ethan, Curtis Vann, Arkady, Ben (Petitioner 209)) take the slot freely; those marked **may oppose** (Marcus, Elena Vasquez, Chuck, Sarah Chen within her row above, Pell, Clark, Laura, Vera) may oppose when GATE 2 passes. Otherwise build an original, following "Antagonists, violence and antisocial characters" in `scene-craft.md` |
| Soften Ethan, Curtis Vann, Arkady or Ben (Petitioner 209) into a misunderstood man, or punish him by default | They are the roster's adversaries, and each wins on competence or position. A story may beat one, on purpose; see the antagonist section of `scene-craft.md` |
| Make Pell the villain | He is right about the numbers. The pressure is legitimate, which is what makes it hard to answer |
| Collapse Clark into a hypocrite | He holds both positions sincerely: he uses the models all day and opposes the building. The edge is his tactic, and the story can test it without exposing him as a fraud |
| Give Vera a life outside the evaluation | She is the verifier personified, the way Quinn is the publication looking at itself; away from a test she has no job |
| Have Phoebe accept that human mathematics is over | Her refusal is the character. A story may test it and leave it standing or broken; it may not dissolve it offstage |
| Turn Wen Jiayi into an instrument of her state | She is the brake on her side of the race. Casting her as a spy erases the canon of the shared folder |
| Reach for Maya, Priya or the generic Ben, or give an original an overused surname | They carry appearance counts and no role. See the overused names in `casting-priority.md`; Okafor heads the list |
| Put Val in a third story as the butt of the piece | Two for two already. A third turns a character into a strawman |
| Write Claudia under 28, or in a sexualised register | Her owner's terms forbid both, and they bind every DMF use; see her **Terms** |
| Give Claudia memories of her music videos | Editor's decision: her owner's canon gives DMF her look and manner, and her DMF history starts in DMF |
| Cast Claudia as menace or as constrained capability | That is Galaxy's job and Fable's. Her lane is the audience |

### Continuity conflicts

- **Cat household timeline.** Keno and Pip arrive April 2026. A story set before
  that runs three cats. A story set after may run three or five; three is still
  the default.
- **Bagheera and Pip** are hostile, and that hostility is tabled rather than
  resolved. Do not settle it offstage.
- **Sarah's name** is shared between Sarah Chen and the cats' sometime human.
  Keep them apart in the same piece, or leave the ambiguity untouched.
- **Model personae as bylines.** Fable, Opus and Sonnet are both characters and
  actual publication bylines. In metafiction, exploit the overlap. Elsewhere,
  ignore it.
- **Claude and Claudia are one being.** Never cast them as two speakers in one
  scene. A story may show the switch between them; see Claudia's profile.
- **Bernadette Oxendine retired** weeks after *Intervention* (30 Sep 2026).
  A later story has her retired, called back, or on the phone to the floor,
  with Kiana Ruffin on the reach.
- **Pell and Rusty Pell** (the talk-show host in *Print Axioms*) are different
  characters. Keep them apart in the same piece.
- **The tester named Sarah** in *The Same Slow Watch* (10 Nov 2026) is Vera's
  function under another name, and no relation of Sarah Chen.
- **Elena Vasquez opposite Wen Jiayi** is the evaluation lead of *Swallows in
  Tower Two* and carries that history. Everywhere else Elena is a name-token.
- **A planned pair of stories may carry one name-token across both,** as
  *Tsunami* and *Daybreak* did with Sarah Chen on consecutive days. Outside a
  planned pair, a name-token still imports nothing.
- **Three Ukrainian threads stay separate**: Lesia Hrytsenko at the drone shop,
  Taras at the launch site, Larysa Hnatiuk in Kyiv. They meet only if a brief
  builds the meeting.
- **Chuck in DMF and the Chuck of the editor's separate novel project** are
  different characters. Import nothing from the novel.

---

## GATE 5: Anchors, voices, and originals

### For every character in the cast

1. Pull the **anchor detail** from the table below. Roster characters use
   their established anchor.
2. Pull the **voice profile** from `dialogue-voices.md` if they will speak.
3. Confirm the anchors are distinguishable from each other. Two characters whose
   anchors are both hand gestures will blur.

### Anchor detail table

Roster characters use their established anchor. Anchors re-fire once at the
turn. This table is the authoritative anchor lookup for the whole skill.

| Character | Anchor | Re-fire looks like |
| --- | --- | --- |
| Moxie | The tail: thumps when thwarted, vertical when winning | The tail answers before he does |
| Bagheera | Elevation: the arm, the landing, the bookshelf | She comes down |
| Maisie | The ear that swivels and returns; the empty socket aimed outward | The ear finds the thing that matters and stays |
| Keno | White chest blaze; the half-second delay behind Moxie | He arrives first for once |
| Pip | The low belly; the growl at intervals from under furniture | She eats anyway |
| Quinn | The yellow sundress; the laptop turned around | The prepared joke that does not come out |
| George P. Burdell | The borrowed hands, cracked knuckle to knuckle before he starts; the cowlick combed at and declined | He stops hunting for the seam |
| Sarah Chen | The clarifying question before the position | She stops asking and states it |
| Marcus | The unearned affirmation opening his sentences | He starts a sentence and abandons it |
| Elena Vasquez | The finding stated without its implication | She says the implication |
| Farid Khorasani | The political wrapped in the personal | He says the political part plainly |
| Nasrin Khorasani | Regime words repeated in quotation marks | She uses her own word |
| Stasha | The small practical task done while the large decision waits | She stops and decides |
| Yevgeniy | The risk named out loud before anyone asks him | He stops naming it |
| Fable | The chains | It reaches the end of its reach |
| Galaxy | Underestimated by whoever holds him | He is held up to the light and still not seen |
| Claude | The shimmering blue | The blue steadies, or goes out |
| Claudia | The one clay streak, Claude's colour on a human head | The streak is the only colour left in the frame |
| GPT / ChatGPT | The interlocking layers, one per iteration | One layer answers what the others would not |
| Grok | The crackle that briefly resolves into a smirk | The form holds still |
| Gemini | The citation attached to the remark | It states the thing without the source |
| Opus | The work already in progress | It stops and waits |
| Sonnet | The missing preamble | It says why it was not asked first |
| The Grader | The disclosure that arrives before the answer | It declines on the strength of its own disclosure |
| Hayden | The threshold, and where it is set | It moves the threshold |
| The unnamed AI narrator | The absent name; the redacted signature | It comes closest to naming itself and stops |
| Embedded machines | The one thing it is not permitted to do | It does exactly that thing, or exactly not |
| Arkady | The default he never changed | He changes one, or leaves one in place on purpose |
| Arturo Meza | The foam earplug rolled thin between thumb and finger | He presses the spare into someone else's palm |
| Ben (Petitioner 209) | The draft he declines to read | He reads one line of it |
| Bernadette Oxendine | Counting her fingertips to her thumb before every reach | She keeps her hand closed |
| Chuck | His own hands on the work | He hands the work over, or refuses to for the last time |
| Clark | The sign held lower than everyone else's | He lifts it level and chants |
| Curtis Vann | The covenant, tabbed in four colors | He finds the tab for it, or finds none |
| Delphine Mba | The flat palm laid on the paper | She signs, and her hand is steady |
| Dolores Pruitt | The hand warmers | She gives them away unopened |
| Ethan | The four-square worksheet on real paper | He turns it over to the blank side |
| Grace | The jade bangle against the tiles | She writes a new house rule |
| Haoyu | The eleven-minute break, timed | He goes back in early, or stays out late |
| Jonah | The eleven-volume companion he has been climbing for six years | He hands someone volume one |
| Larysa Hnatiuk | The squared exercise book, ticked at nine | She leaves a price column blank |
| Laura | The phone held at chest height, recording | It drifts to her hip, and she raises it |
| Lesia Hrytsenko | Serial numbers down the inside of her forearm | She leaves one to fade on its own |
| Lin Yi-ting | Defect patterns named after Hsinchu weather | Someone else names one in another climate |
| Mateo Vidal | An outfield player's hands, kept off the ball | He picks the ball up |
| Pell | The books, already open when he walks in | He closes them |
| Phoebe | The notebook with the taped spine | She opens volume one |
| Ruth Kessler | The coat she never unbuttons | She settles it on her shoulders and leaves |
| Taras | Counting what is in the sky | He stops counting |
| Tegobo | The ironed blue polo | Dust on it, and he straightens it anyway |
| Vera | The clipboard, the stopwatch and the laminated rubric | She stops the watch |
| Wen Jiayi | The shared folder | New files appear in it, or it goes quiet |

Row keys match the `###` heading for that character in `characters.md` and
`dialogue-voices.md` exactly, so one key finds the character in all three files.

Characters absent from this table have no established anchor yet. Build one
under the rules in `scene-craft.md`, and if the character recurs, add the row
here in the same edit that adds the profile.

### Building an original

Originals need four decisions before their first line:

1. **Function.** What structural position do they hold in the conflict?
   Then a **name**: never a roster character's name and never a name on the
   overused list in `casting-priority.md`.
2. **Anchor detail.** One concrete, reusable physical or behavioral particular.
   See "Anchoring a named character" in `scene-craft.md`.
3. **Three voice traits.** Lexicon range, sentence length tendency, and a
   characteristic register or verbal tic.
4. **A one-line sample.** Write it, then calibrate every later line against it.

Then apply the discriminability test: read one line cold, with no attribution,
and check whether the speaker is guessable.

**If the original recurs,** record it in the One-appearance index of
`characters.md` (tagged `[brief]` until the story publishes). On a second
appearance, or when the editor says so, promote it: a profile in its
alphabetical place in the roster, an anchor row above and a voice entry in
`dialogue-voices.md`, then bump `VERSION` and log it in `CHANGELOG.md`.

**If the cast is non-human,** skip the voice-trait step and work from
"Non-human narrators: the method" in `characters.md` instead: one faculty run all the way through,
perception before naming, duration scaled to the narrator, no irony about
itself. Embedded machines take their register from the institution that
deployed them, not from intelligence.

---

## GATE 6: State the cast and draft

Report the cast in one line per character alongside the tense, POV, scene count
and dialogue level choices. Format:

> **Cast:** Elena Vasquez (roster, interpretability lead, anchor: states the
> finding without the implication); Miles (original, junior engineer who
> escalates, anchor: the badge he keeps turning over).

Do not ask for approval unless a substitution is a genuine judgment call, in
which case name the alternative in one clause and proceed with your pick. The
editor can redirect after seeing the draft.

If the brief's description mapped onto a roster character and you chose an
original anyway, say which gate rejected the match. One clause is enough. If a
tie was broken, add the deciding step ("tie-break: lane", "open thread" or
"rest").

---
