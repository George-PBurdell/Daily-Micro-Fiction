# DMF Skill Maintenance

Read this before modifying any file in the skill. Nothing here is needed to
write a story, which is why it lives outside `SKILL.md` (moved in v8.0 to keep
`SKILL.md` under its line ceiling as the audit was added).

## Versioning

The skill is versioned with one whole-number increment per modification
(v1.0 → v2.0 → v3.0 …). The first line of `VERSION` in the root directory is
authoritative; the full history is `CHANGELOG.md`, also in the root.

Whenever the skill is modified:

1. Bump the version to the next whole number.
2. Update the first line of `VERSION`, its commentary block, and the version
   reference in the "Version control and maintenance" section of `SKILL.md`.
3. Add a new entry at the top of `CHANGELOG.md` recording the new version, the
   date, **what changed**, and **the reason for the change**.

A version bump without a changelog entry is an incomplete change. If the
modification touches characters, update `references/characters.md` and
`references/dialogue-voices.md` in the same edit so the roster and the voices
stay in sync.

## Structural invariants

These keep the skill from re-accumulating the problems the v4.0 restructure
removed.

- **One authoritative home per datum.** A "use when" clause lives in
  `characters.md` and nowhere else. Do not re-summarize the roster in
  `SKILL.md`.
- **One heading per character**, with identical text in `characters.md` and
  `dialogue-voices.md`, so a character can be looked up by the same key in both.
- **SKILL.md has a hard ceiling of 250 lines.** Anything that pushes past it
  goes to `references/`.
- **Every quick routing card row resolves** to a profile with an anchor and a
  voice entry.
- **The roster is flat.** No tiers in `characters.md` and no ranked bands in
  `casting-priority.md`. Profiles sit alphabetically under "The roster", human
  voice entries alphabetically under "Human Characters", and ties are broken by
  the rules in `casting-priority.md` (lane, open thread, rest). A new grouping
  goes in a bold lead-in or a table column, never in a ranked section.
- **Overused names have one home**, the list in `casting-priority.md`. GATE 5
  of `character-selection.md` points there when naming an original.
- **Tracker-derived content lives in one file.** Counts and judgments drawn
  from the tracker go to `casting-priority.md`. Raw cast rows stay in the
  tracker; `story-index.md` was retired in v12.0 and is not to be rebuilt.
  Regenerate `casting-priority.md` quarterly as its own release.
- **The Style Rules are the DMF house prose rules.** Every other DMF skill
  (`dmf-story-brief`, `dmf-substack-publish`, `dmf-story-tracker-update`,
  `writing-topic-generation`) points to the Style Rules section here and keeps
  no copy. A rule change here needs no edit in those skills.
- **Series rules live in `series.md`.** Editorial status (which entries exist
  and what published) stays in the DMF Project's Series & Canon Register.
- **A pre-cast brief is verified, not recast.** The pre-cast check in GATE 0
  of `character-selection.md` depends on the brief format `dmf-story-brief`
  writes (each character marked roster or original, with an anchor). If that
  format changes, update the check in the same release.
- **Retired characters stay in `characters.md` under "Retired characters"** and
  appear in no routing table, no quick routing card, and no anchor row.
- **The audit has three homes and no fourth.** The catalog, thresholds,
  exemptions, scoring, revision loop and scanner crosswalk live in
  `references/claudish-audit.md`. Regex patterns live in the shared scanner,
  `scripts/claudish_scan.py`. The Style Rules live in
  `SKILL.md`. When a Style Rule is added or changed, update its audit ID in
  `claudish-audit.md` and its pattern in the canonical scanner in the same
  release (see "The shared scanner" below).
- **Every form renders.** Each row of `forms.md` names its layout in the post
  body, and a fixture in that layout passes `dmf-substack-publish`'s
  `build_payloads.py check` with the expected paragraph, italic and link
  counts. A form whose layout needs bold, headings, lists, tables or
  monospace waits for a publish release that supports it.
- **The Frame block is read, never rewritten.** A brief from `dmf-story-brief`
  carries a Frame (engine, form, spark, arc, thread out) above its five
  sections. If its format changes, update the Inputs section of `SKILL.md` in
  the same release.
- **External characters keep their owner's constants.** An `[external]`
  profile's look, age and **Terms** come from the owner's canon and change only
  when that canon does. Their **Credit** line stays in the profile and nowhere
  else.
- **The scanner reads the roster; it does not copy it.** Roster and retired
  names come from `characters.md` through `--roster` at run time. Keep the
  `## Retired characters` heading and the `### <Name> [retired]` heading
  format, since the scanner parses both.

## The shared scanner

`scripts/claudish_scan.py` is a byte-identical copy of the Claudish scanner
whose canonical copy is `prometheus/scripts/claudish_scan.py`. Do not edit
this copy. To change a pattern:

1. Edit the canonical copy in `prometheus`, run its `--selftest`, and bump
   `prometheus`.
2. Copy the file here unchanged and bump this skill in the same release.
3. Record the new SHA-256 below and in `prometheus/references/maintenance.md`
   (`sha256sum scripts/claudish_scan.py`). The two lines must match.
4. If an ID or label changed, update the crosswalk in `claudish-audit.md`.

Current SHA-256: `ddea7aef87e3040df950217c49a2f68497e545a51f509305284a4095248c3915`

## Testing the scanner

After any scanner update, run `python3 scripts/claudish_scan.py --selftest`
from the skill root. It checks the target and control sentences for every
pattern with cases (the DMF negative-parallelism and em-dash cases among them),
the sentence splitter and the chapter-heading pattern, and exits non-zero on
any miss or false alarm. Both straight and typographic apostrophes are
matched.
