# Positions of states on disputed regions

What states that are not parties to a dispute say about whose a region is: who recognised whom, who rejects a change of control, who takes no side. The parties' own claims are in the [register of disputed areas](../disputed-areas/README.md).

| File | Edited by | Content |
|---|---|---|
| `positions.csv` | `check.py --add` | One row per statement, with the speaker, the passage and its source |
| `check.py` | — | Checks the table, takes new rows only when their passage is on the page, re-opens every source |
| `VERIFICATION.md` | `check.py --verify` | Passages that could not be found or read again |
| `cache/` | `check.py` | Pages as read; not committed |

How to collect and what each column and value means: the [`ctr-positions` skill](../../.agents/skills/ctr-positions/SKILL.md). Nothing is entered from memory, and a state for which nothing was found is recorded as `not_found`, never guessed.

**Not decided yet:** how these statements turn into a country's point of view (whether recognising a state counts as "belongs to it", what a rejection, a vote or two conflicting statements show). Until the owner decides, the release's view columns do not read this table. A position changes no region and no boundary.
