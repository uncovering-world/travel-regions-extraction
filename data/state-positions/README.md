# Positions of states on disputed political territories

What states that are not parties to a dispute say about whose a political territory is: who recognised whom, who rejects a change of control, who takes no side. A few rows are a party's own claim that needs more than the one passage the register holds (`state` and `country` are the same). Otherwise the parties' claims are in the [register of disputed areas](../disputed-areas/README.md).

| File | Edited by | Content |
|---|---|---|
| `recognition.csv` | `collect.py` | Who recognises whom, from Wikipedia's lists at the revisions in `pins.json`: `recognises`, `withdrew`, `not_recognised` (no recognition took place; the state need not have said anything) |
| `votes.csv` | `collect.py` | How every UN member voted on the newest resolution about a disputed political territory (UN Digital Library), and the country the resolution's title gives it to |
| `stated.csv` | `collect.py` | Whose the land is by the state's own words, where two complete lists made by different people both say so (Taiwan) |
| `lists.json` | hand | Which lists, sentences and resolutions `collect.py` reads |
| `LISTS.md` | `collect.py` | Totals, where a list's own total differs from its rows, and the states on which two lists of statements differ |
| `positions.csv` | `check.py --add` | One row per statement, with the speaker, the passage and its source |
| `check.py` | — | Checks the table, takes new rows only when their passage is on the page, re-opens every source |
| `VERIFICATION.md` | `check.py --verify` | Passages that could not be found or read again |
| `cache/` | `check.py` | Pages as read; not committed |

`positions.csv` holds only what needs reading. How to collect and what each column and value means: the [`ctr-positions` skill](../../.agents/skills/ctr-positions/SKILL.md). Nothing is entered from memory, and a state for which nothing was found is recorded as `not_found`, never guessed.

**How they turn into a view:** a state that does not recognise a breakaway entity counts its political territory as the claiming country, marked as inferred (R065, D084). How statements, recognitions and votes count, and in what order, is R066 (D085); where nothing applies the view is unknown. `experiments/release-draft/positions.py` applies this and writes `release/views.csv`. A position changes no political territory and no boundary. A row of `stated.csv` counts as a statement unless `positions.csv` has the state's own words; where the two lists differ and nobody opened the state's own words, its view is unknown.
