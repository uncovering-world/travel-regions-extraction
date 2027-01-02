# Whose land is it, and where do people travel

This repository makes the map divisions behind [Track Your Regions](https://github.com/uncovering-world/track-your-regions), a place to mark where you have been.

| Name | The question it answers | State |
|---|---|---|
| **political territory set** | Whose land is it, and who says that it is theirs? | made; one edition a year |
| **travel canon** | Into which regions do people travel? | does not exist yet ([#28](https://github.com/uncovering-world/travel-regions-extraction/issues/28)) |

![World map of the 65 political territories that have no ISO 3166-1 entry of their own](docs/releases/2026/map.png)

The **2026 edition** has 314 political territories: [what is in it, and how sure it is](docs/releases/2026.md). Downloads: [releases](https://github.com/uncovering-world/travel-regions-extraction/releases). A separate territory does not mean a separate country, and the set takes no side: it records who runs a land, who claims it, what other states say, and where that is written.

## If you come back after a year

Read this page, then [docs/status.md](docs/status.md): where the work stopped and what is next. Then open Claude Code in this folder and say what you want in plain words. The skills know which page to follow:

| Say | Skill |
|---|---|
| "Where are we?" | `ctr-status` |
| "Prepare the edition of 2027" | `ctr-build` |
| "Is the set ready for release?" | `ctr-check` |
| "Build the report" | `ctr-report` |
| "This rule gives nonsense for X" | `ctr-decide` |

Before an edition, start it with `CLAUDE_CODE_MAX_WEB_SEARCHES_PER_SESSION=4000 claude`: the search for claims needs many more web searches than a session has by default.

Nothing runs by itself. Somebody has to start the yearly work, and only the owner says "release".

## How it fits together

```mermaid
flowchart LR
  web[web pages of states,<br>encyclopaedia, UN] -- "people or agents read,<br>copy the words" --> facts[tables of facts<br>data/]
  rules[rules<br>process/rules.md] --> list
  facts --> list[list of territories<br>experiments/stage1-list]
  open[open maps and GADM] --> land
  list --> land[land of each territory] --> package[the package<br>experiments/release-draft/release]
  package --> checks[checks] --> report[report] --> release[release]
  again[the same made again<br>from nothing, process/] -. compared .-> package
```

**Reading is done by people or agents; everything after it is done by scripts.** So a wrong answer is nearly always mended in a table of facts, and the rest is built again.

## The year, in order

| | Do | With |
|---|---|---|
| 1 | Bring the facts to the new day: new disputes, claims said again, what states say, new versions of the sources | [steps 1 to 9](docs/release-process.md#prepare-the-next-edition); agents, days |
| 2 | Build the package | `make package` (hours: the land is measured again). After a change of facts that moves no border, `make tables` (two minutes); it says so if a border did move |
| 3 | Check it, and look at what the checks found | `make check`, `make check-map`, `make map` |
| 4 | See what changed since the last edition; each change needs a reason | `python experiments/release-draft/changes.py political-territory-set-2026` (the tag of the last edition) |
| 5 | Have the whole set made once more by agents who have not seen it, and explain every difference | [process/README.md](process/README.md), then [Check, kind 3](docs/release-process.md#check) |
| 6 | Show it to people | `make report` |
| 7 | Write the page of the edition, and get the owner's word | [step 13](docs/release-process.md#13-release) |
| 8 | Release: four commands, each stops at the first thing that is wrong | `python tools/release.py` `clean DIR`, `mark 2027`, `pack DIR`, `publish DIR` |
| 9 | Tell Track Your Regions: the owner, or a message to the Claude session that looks after its requirements; its repository is not changed from here. Save the state in `docs/status.md` | `ctr-status` |

If step 3, 4 or 5 finds a mistake, mend it as below and go on from step 2.

Only the commands, on a fresh computer: `git clone`, then `make from-scratch`. It downloads everything and builds the committed edition again, byte for byte, in about three hours ([what it needs](docs/release-process.md#build-the-edition-that-is-in-the-repository)). `make help` lists all commands; each takes `PY=/path/to/python` if you have a Python with the packages already.

## When something is wrong

**One land looks wrong** (its claimants, its holder, its border):

```bash
python tools/why.py hatay      # or an ISO code: GI; for a part of a name it lists the ids
```

It prints every row about the land in the order in which the rows are used: facts, judgements made by hand, what the rules made of them, where the outline comes from, the package. Read from the top. The first row that is wrong is the place to mend; the last lines name a claimant of whom no statement is recorded, which is where a wrong code shows. If the answer was right before, `git log -p -- <table>` shows who changed the row. Never mend a file under `outputs/` or `release/`, the next build overwrites it. Then `make tables`, or `make package` if it tells you that land moved; then `make check`, and look at `git diff`: only what you meant may have changed. Commit; then `make compare` has to say that every file is the committed one.

If every row is right and the answer is still nonsense, the rule is wrong: [docs/deciding.md](docs/deciding.md).

**A command fails.** Look in this order, from cheap to dear:

| | Look | It tells |
|---|---|---|
| 1 | `git status`, `git log -5` | whether tables were changed and not built again |
| 2 | `make check` | which part is broken; each line says what it answers |
| 3 | `make compare` | which built files differ from the committed ones |
| 4 | `experiments/release-draft/cache/make/<step>.log` | why a step of the build stopped. A message that names a row: that row is missing or wrong |
| 5 | `make package ARGS="--from <script>"` | goes on from the step that failed, without the long ones before it |

| You see | Do |
|---|---|
| a download fails, or its checksum does not fit | [when a source has changed or gone](docs/release-process.md#when-a-source-has-changed-or-gone) |
| a quote is "not found" | the page has changed: find the archived copy or another source ([UPDATING.md](data/disputed-areas/UPDATING.md)) |
| `check-map` lists findings | each is an error or a fact of the world, only looking tells ([step 11](docs/release-process.md#11-findings-and-the-map)) |
| the build is killed | too little memory: `ARGS="--workers 2"` |
| Python packages do not install | the versions in `requirements.txt` fit Python 3.14 and 3.15; `make check PY=/path/to/python` takes another Python |
| the report is out of date or empty in places | [tools/report/README.md](tools/report/README.md) |

## Where things are

| Folder | What | Change it by hand? |
|---|---|---|
| [data/](data/disputed-areas/README.md) | facts with their sources, outlines, names, and where we have looked ([search-log](data/search-log/README.md)) | yes |
| `experiments/*/inputs/` | judgements that the build needs, one table each | yes |
| `experiments/*/outputs/`, [experiments/release-draft/release/](experiments/release-draft/README.md) | built | no |
| [process/](process/README.md) | the pages and scripts to make the set from nothing; [rules.md](process/rules.md) is all rules on one page | only by [a decision](docs/deciding.md) |
| [schemas/](schemas/political-territory-set/README.md) | every file and column of the package | with its version |
| `tools/` | [the report](tools/report/README.md), the map viewer, `check_all.py`, `why.py`, `release.py` | |
| [docs/](docs/workflow.md) | [status](docs/status.md), [full rules](docs/spec.md), [decisions with reasons](docs/decisions.md), [open questions](docs/open-questions.md), [release pages](docs/releases/2026.md) | |
| other folders of `experiments/` | trials, each with a README: what was asked and what came out. `q001` and `source-pilot` are frozen ([the old evaluator](docs/evaluator-implementation.md)) | no |

**Not in the repository**, and needed for some steps:

| What | For | Where from |
|---|---|---|
| GADM 4.1 (`gadm_410.gpkg`) | the build and the map. Its terms forbid passing it on | `$GADM_GPKG`, else `../track-your-regions/deployment/`, else `make` downloads it |
| the places of Track Your Regions, `points.tsv` | to see whether places stand in the right land | its database; the query is at the top of [check_points.py](experiments/release-draft/check_points.py). Not public: publish counts only, never names or coordinates |
| the last set made from nothing | kind 3 of the checks, and the land of the report (`land.py`) | `~/.cache/ctr-from-nothing/` on the owner's computer. Its tables are in [experiments/from-nothing](experiments/from-nothing/README.md); its land (1 GB) is not. If it is gone, the next run makes another |

Work that spans sessions is in the [issues](https://github.com/uncovering-world/travel-regions-extraction/issues) and on [project 3](https://github.com/orgs/uncovering-world/projects/3). Rules for agents: [AGENTS.md](AGENTS.md).
