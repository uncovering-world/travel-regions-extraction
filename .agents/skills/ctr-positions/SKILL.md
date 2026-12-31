---
name: ctr-positions
description: Collects and re-checks, with a source and a quoted passage for every row, what states that are not parties to a dispute say about whose a disputed region is. Use when the canon needs to know whose a disputed region is in the eyes of a state that is not a party to the dispute — who recognised whom, what a third country says about Crimea, Kosovo, Western Sahara and the like, filling or re-checking data/state-positions, or an empty or doubtful cell in a country's point of view.
---

# Positions of states on disputed regions

`data/state-positions/positions.csv` holds one row per **statement a state made**, with its proof. It records what was said; which country a view shows is computed from it elsewhere. A state with no statement stays without one: unknown is an answer.

## What the script already knows

`python3 data/state-positions/collect.py --latest --date <today>` reads who recognises whom (Kosovo, Palestine, the Sahrawi republic, Abkhazia, South Ossetia, Northern Cyprus, Somaliland, Transnistria, Taiwan, North Korea) and the UN roll calls on Crimea, the Golan, East Jerusalem and Georgia into `recognition.csv` and `votes.csv`; and, where two complete lists by different people say what every state says about whose the land is (Taiwan), what both agree on into `stated.csv`. `LISTS.md` names the states on which the two differ: open their own words. Before you search state by state, look for such lists. Do not collect these by hand; a missing list or resolution is added to `lists.json`. After `--latest`, compare `recognition.csv` with the version before it (`git diff`) and open the history of the article for every state whose `status` changed. If an edit took a state out or moved it without a source newer than the one it replaced, put the last revision before that edit into `pins.json` and run `collect.py` without `--latest`. `positions.csv` is for what only reading can give: statements about whose a region is, and statements that contradict or explain a list.

## One row

| Column | Content |
|---|---|
| `region_id` | the id in `experiments/stage1-list/outputs/regions.csv` (`area/crimea`, `EH`, `TW`). A statement about a wider territory gives one row for each region inside it (Western Sahara: `EH` and `area/western-sahara-moroccan-controlled`); `note` says what it covers |
| `state`, `country` | ISO code; Kosovo as a state is `XK`, the Sahrawi republic `EH`; any other de facto state is its region id (`area/abkhazia`) |
| `position` | from the table below |
| `speaker` | the office or person speaking for the state, with the role held on that day; `not named` if the source names nobody |
| `voice` | `own` — a text the state published, or the verbatim record of its speech (UN records); `quoted` — the speaker's words in quotation marks in someone's report; `reported` — a report saying that the state holds this; `relayed` — the same, or a quotation, that reaches you only through a party to the dispute, its officials, media or supporters |
| `regime` | `fallen` if the regime that spoke was since overthrown or the state replaced (an election is not that); `note` then says when, with the page that says so. Otherwise `same` |
| `stated_on` | the day of the statement, not of the article about it; `YYYY-MM` or `YYYY` if the source gives no more |
| `source_url`, `quote` | the page, and the passage copied from its visible text in the original language. The passage itself shows the state, the region and the position; "we" is not enough. |
| `evidence` | `primary` only for `own`; otherwise `secondary` |
| `read_on`, `note` | the day you read it; anything a reader must know |

## Which position

| The source says that the state… | `position` | `country` |
|---|---|---|
| calls the region part of X, or X's | `belongs_to` | X |
| recognises X as a state, and X is or claims the region | `recognises` | X |
| does not recognise X as a state, or does not recognise or condemns X's rule there, and does not say whose it is | `rejects` | X |
| took back its recognition of X | `withdraws` | X |
| says it takes no side, or that the status is open or undetermined | `no_position` | — |
| speaks about the region's status without saying whose it is or rejecting anyone ("we do not call it an annexation", "our position is unchanged"), or backs a plan for settling it, even one "under X's sovereignty" | `unclear` | — |
| nothing found | `not_found` | — (`note`: where you looked) |

- Take the state's position from the speaker's words. In "Merkel said the absorption of *Ukraine's Crimea region* broke international law", the words in italics are the reporter's: this is `rejects` RU.
- Trade, a visit, a consulate or "territorial integrity" without the region's name gives no row. Name it in `note`.
- "Supports Serbia's territorial integrity and does not recognise Kosovo" is `rejects` XK: it does not say in terms that Kosovo is Serbia's.
- A journalist's own sentence about a state's position is `reported`; without a date of the statement, `stated_on` is the article's date and `note` says so.
- When every statement found is `fallen`, add `not_found` for the present government.
- Two statements that disagree are two rows. Do not choose between them.

## Work

1. Take one region and about ten states at a time; if you run short of effort, leave states out and name them in the report instead of searching less for each. Read the states' rows in `recognition.csv` and `votes.csv` first. Wikipedia's "International recognition of …" and "Political status of …" articles are the way in; follow their footnotes to the state's own text and quote that. Quote Wikipedia (`oldid` link, `reported`) only when the text behind it cannot be opened.
2. For each state look for the **latest** statement: after the one you have, search once in English and once in the state's language for anything newer or a withdrawal, then stop. An old statement stays valid until you find another.
3. `python3 data/state-positions/check.py --show <word> <url> …` prints each page as the checker reads it, or why it cannot be read (quote URLs that contain `?`). "0 hits" on a page whose beginning looks like a robot check means it was not read. Copy passages from there.
4. Write your rows to a CSV of your own with the table's header, then
   `python3 data/state-positions/check.py --add <file.csv>`
   It opens every source and takes only the rows whose passage is on the page. For each row left out, fix the passage, find another source, or drop it. Agents working in parallel each pass their own `--table <copy>`; merge with `--add`.
5. Read every accepted row once more: does the passage alone, without what you know, support `position` and `country`?
6. `python3 -m pytest -q tests/test_state_positions.py`, then commit table and report together.

A page that refuses automated reading is left alone: no browser disguise, no way around the refusal. Use another source, and list the page in your report so that a person can open it.

For the yearly release run `check.py --verify`, then repeat step 2 for rows whose `read_on` is older than a year.

A web search that the program refuses because the session's limit is used up is not a search made: the row is not `not_found`. Leave the state out, name it in the report, and make it up later. For more than about 100 states in one session, see "Before you begin" in `process/README.md` first.

## Report

Say how many states have a statement, how many are `not_found`, which rows conflict, which pages refused, and which rows rest on `reported` or `relayed` only. The rows are facts; what a view shows for `recognises`, `rejects`, a vote or a conflict is the owner's rule (`ctr-decide`).
