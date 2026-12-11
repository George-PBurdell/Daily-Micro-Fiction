# Daily Micro Fiction

Claude skills behind [Daily Micro Fiction](https://www.dailymicrofiction.com), a daily speculative fiction publication.

## The DMF flow

| Skill | Version | Where it lives | What it does |
|---|---|---|---|
| writing-topic-generation | 4.0 | [writing-topic-generation](https://github.com/George-PBurdell/writing-topic-generation) | Builds the monthly topic slate |
| dmf-story-brief | 7.0 | [DMF-story-brief](https://github.com/George-PBurdell/DMF-story-brief) | Daily run: pitches, picks and briefs a story, hands it to dmf-story |
| dmf-story | 15.0 | `skills/dmf-story` | Writes the story |
| dmf-substack-publish | 8.0 | `skills/dmf-substack-publish` | Queues the story on Substack |
| dmf-index-update | 3.0 | `skills/dmf-index-update` | Adds published stories to the Index page |
| dmf-story-tracker-update | 5.0 | `skills/dmf-story-tracker-update` | Updates the story tracker workbook |

Each skill folder holds `SKILL.md`, a `VERSION` file and a `CHANGELOG.md` with its full history. Earlier packaged zips of dmf-story are in this repository's history.

## License

CC0 1.0
