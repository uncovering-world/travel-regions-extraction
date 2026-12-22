# Positions of states on disputed regions

What states that are not parties to a dispute say about whose a region is: who recognised whom, who rejects a change of control, who takes no side. The parties' own claims are in the [register of disputed areas](../disputed-areas/README.md).

| File | Edited by | Content |
|---|---|---|
| `recognition.csv` | `collect.py` | Who recognises whom, from Wikipedia's lists at the revisions in `pins.json`: `recognises`, `withdrew`, `not_recognised` (no recognition took place; the state need not have said anything) |
| `votes.csv` | `collect.py` | How every UN member voted on a resolution about a disputed region, and the country the resolution's title gives it to |
| `lists.json` | hand | Which lists, sentences and resolutions `collect.py` reads |
| `LISTS.md` | `collect.py` | Totals, and where a list's own total differs from its rows |
| `positions.csv` | `check.py --add` | One row per statement, with the speaker, the passage and its source |
| `check.py` | — | Checks the table, takes new rows only when their passage is on the page, re-opens every source |
| `VERIFICATION.md` | `check.py --verify` | Passages that could not be found or read again |
| `cache/` | `check.py` | Pages as read; not committed |

`positions.csv` holds only what needs reading. How to collect and what each column and value means: the [`ctr-positions` skill](../../.agents/skills/ctr-positions/SKILL.md). Nothing is entered from memory, and a state for which nothing was found is recorded as `not_found`, never guessed.

**Not decided yet:** how these statements turn into a country's point of view (whether recognising a state counts as "belongs to it", what a rejection, a vote or two conflicting statements show). Until the owner decides, the release's view columns do not read these files. A position changes no region and no boundary.
