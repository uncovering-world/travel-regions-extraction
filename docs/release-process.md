# How an edition of the political territory set is made

For a person or an agent who has only this repository. Two jobs:

- **[Build](#build-the-edition-that-is-in-the-repository)** the edition the repository describes. Scripts only: one command.
- **[Prepare](#prepare-the-next-edition)** the next edition. Reading, searching and judging: done by a person or an agent, step by step, before the same command.

```
published sources ──(links + checksums)──┐
                                         ├── make ──> package ──> checks ──> release
tables of facts and judgements ──────────┘
   ^ found by search, each row with its source and a quoted passage
```

The repository holds no downloaded data: only links with checksums, tables of what was found and decided, and scripts.

## Build the edition that is in the repository

You need Linux or macOS, Python 3.14 or 3.15 (with the pinned versions in `requirements.txt` both give the same files, byte for byte), 12 GB of free disk, 8 GB of free memory and a connection that can download 4 GB. No accounts, no keys.

```bash
git clone https://github.com/uncovering-world/travel-regions-extraction
cd travel-regions-extraction
make from-scratch
```

It creates `.venv`, deletes every derived file, downloads the sources, runs all steps and compares the result with the committed one. Success is the last line, `N of N derived files are byte for byte the committed ones`, and exit code 0. A line `differs: <file>` names what came out differently. One step, the added land, takes most of the time: about three hours of one processor core, shared by the worker processes (`make from-scratch ARGS="--workers 2"` for a small machine; each worker takes about 1 GB of memory).

| Command | What it does |
|---|---|
| `make package` | the same build over what is there; downloads already made are used again. The added land is measured again each time: hours |
| `make tables` | the package without the land and the map, in two minutes: after a change of facts that moves no border. It compares, and stops if the land of a territory changed |
| `make compare` | builds nothing; compares what is on disk with the committed package |
| `make check` | the checks that are done after every change: see [Check](#check) |
| `make check-map` | the same, and the findings on the drawn map |
| `make report` | the [interactive report](../tools/report/README.md) for people |
| `make map` | the built map in a browser (needs Node.js) |

GADM 4.1 is read from `$GADM_GPKG` if you already have `gadm_410.gpkg`. Each step's log is in `experiments/release-draft/cache/make/`. The steps and their order are the list `STEPS` in [make.py](../experiments/release-draft/make.py).

**Something is wrong with one land?** `python tools/why.py <id>` prints every row about it, from the facts to the package. The order in which to look for a fault stands in the [README](../README.md#when-something-is-wrong).

The package is `experiments/release-draft/release/`. `added_land_D081.geojson` (1 GB) is built there but is not in git: it is derived from GADM, whose terms forbid redistribution, so everybody builds it for themselves.

If a download fails or its checksum does not fit, go to [When a source has changed or gone](#when-a-source-has-changed-or-gone).

## Prepare the next edition

Work through the steps in this order; later steps use the results of earlier ones. After each step run the commands named there, look at `git diff`, and commit the tables together with what was regenerated from them. Three rules hold everywhere:

- **Nothing from memory.** A fact is entered only with a source that was opened for this purpose and a passage copied from it. No source: the fact stays out, and the gap is visible.
- **Start where the last edition looked.** [data/search-log](../data/search-log/README.md) lists the pages read and the searches made for each place, also those that found nothing. Open these again first, then look for what is new, and add your own searches.
- **A rule is not changed on the way.** When a case does not fit the rules of [spec.md](spec.md), write down the case and go through [deciding.md](deciding.md) (skill `ctr-decide`): try the change on every case, score it, decide.

| | Step | What you judge | How |
|---|---|---|---|
| 1 | **Set the day** the edition describes | the day itself (owner) | `RELEASE_YEAR` in `experiments/stage1-list/run.py`; in `experiments/release-draft/build.py` `cutoff`, and `"release": "draft-<year>", "status": "draft"` (`tools/release.py mark` puts the final words there) |
| 2 | **Newer versions of the sources** | whether to move: never automatic, a decision per source (R045) | the [table of downloads](#where-each-download-is-pinned) |
| 3 | **Disputed areas**: new ones, ended ones, who holds them, whether people live there, access | every fact | [data/disputed-areas/UPDATING.md](../data/disputed-areas/UPDATING.md) |
| 4 | **Entry rules** for a part of a country | whether a passage is such a rule and is in force | [data/entry-rules/UPDATING.md](../data/entry-rules/UPDATING.md) |
| 5 | **Is a claim on paper still pressed?** | which acts of a state count | [below](#5-is-a-claim-still-pressed) |
| 6 | **The list of territories** | ties between the tables; every line of `outputs/gaps.csv` | [below](#6-the-list-of-territories) |
| 7 | **What states say** about disputed territories | position and country behind each statement | skill `ctr-positions` ([SKILL.md](../.agents/skills/ctr-positions/SKILL.md)) |
| 8 | **Land of each territory**: units of GADM, or an outline of our own | the units; the source of the outline | [below](#8-land-of-each-territory) |
| 9 | **Names, countries, leases, points** | names of places without an ISO code | [below](#9-names-countries-leases-points) |
| 10 | **Build** | | `make package` |
| 11 | **Look at the findings of the checks, and at the map** | whether each finding is an error or a fact | [below](#11-findings-and-the-map) |
| 12 | **Compare with the previous edition** | whether every change has a reason you can name | `experiments/release-draft/changes.py <tag of the previous edition>`, then `git diff <tag> -- experiments/release-draft/release` |
| 13 | **Release** | the owner's word | [below](#13-release) |

### 5. Is a claim still pressed?

A claim gives a territory while the claimant raises it, whether anybody lives on the land or not: official steps in at least two different years of the last ten (R055, R076). The steps are in `experiments/claim-activity/inputs/steps.csv`.

For every claimed area in the register, those with places of the consumer first: search the claimant's own publications (foreign ministry, parliament, government gazette, official maps), its letters and speeches at the United Nations, and court pleadings, for the years since the last row. One row per step: date, `kind`, `actor` (the office), `what`, `source_url`, `quote`, `evidence`. A step counts when an organ of the state names this land and claims it. Set `use` to the reason when a step is on record but does not count: a personal remark, a party statement, a remark the government disowned, talks that do not name the area. Stop searching a claim when two different years are found; for a claim with fewer, search once more in the claimant's language before leaving it, and write the search into `inputs/searched.csv`: an area that is in neither table is listed as "not checked", not as "not pressed".

`python3 experiments/claim-activity/run.py`

### 6. The list of territories

`python3 experiments/stage1-list/run.py` applies the rules to the tables and writes `outputs/regions.csv`, `special_places.csv`, `markers.csv` and `gaps.csv`. Each line of `gaps.csv` names a missing fact: find it (step 3, 4 or 5) or leave it open. The tables you maintain by hand, all in `experiments/stage1-list/inputs/`:

| Table | Row | From |
|---|---|---|
| `links.csv` | a register area is the same place as an ISO entry, a Natural Earth cell or an entry rule | the names and notes of both records; `basis` says which |
| `claims.csv` | who holds the area, who claims it, who gave its claim up | read from the register's `parties`, `holder` and `contest_ended_by`; `basis_text` is that text. A new or changed register row needs its row here |
| `no_outline.csv` | the parties state no line, so there is nothing to draw (R047, R058) | the source named in `basis` |
| `lease_holders.csv` | who runs a leased area and who owns it; it is drawn with the owner (D105) | the register |
| `holder_does_not_claim.csv` | a holder that says it does not claim the land it holds, and whose land a special place is then drawn with (R070). If the area is a territory, the statement goes into `data/state-positions/positions.csv` too: it is the holder's view | what the holder says, quoted; the claimants |
| `not_a_witness.csv` | an entry rule that does not count | the rule named in `basis` |

`experiments/expedition-regions/inputs/` holds the facts for the mark "expedition" (R060): residents, transport, permits, one source and quote each.

### 8. Land of each territory

`python3 experiments/gadm-binding/run.py` binds a territory to units of GADM by ISO code or by an exact name. Its report lists what it could not bind. For those, and for every name match, read GADM's own names (`NAME_0` to `NAME_5`) at that place:

- the units are the territory: a row in `experiments/gadm-binding/inputs/reviewed.csv` with the units and what you read;
- a unit also holds land that belongs elsewhere: finer units in `experiments/release-draft/inputs/binding_overrides.csv`;
- GADM has no such unit: an outline of our own.

**Choosing an outline.** The first of these that has a polygon of the place (R047, D062):

1. a line that a party itself publishes (an official boundary dataset, the annex of a treaty);
2. a line the parties agreed, drawn by a neutral publisher: World Polygons;
3. OpenStreetMap: a boundary relation at a stated moment, never "latest";
4. Natural Earth.

Compare the candidate with the register: its area against `area_km2`, two or three places that must lie inside or outside. Then add a place, and an input if it is new, to `data/custom-geometries/sources.json`; copy a similar entry and change it. `whose_line` says whose line it is, `donors` whose units it may take land from. Run `python3 data/custom-geometries/build.py`.

**The border near a place** (D106). `python3 data/custom-geometries/near_places.py <points.tsv>` with the consumer's places (id, name, longitude, latitude) lists the squares in which the border follows the State Department; then `build.py`. It prints the places that change country by this: look at each. A bridge or a crossing on the line may stand on either side; for any other place a second source has to say whose it is. If the point is wrong and not the line, the place goes into `near_places_left_out.csv` with the reason.

A territory without an ISO code also needs its Wikidata item: `experiments/outline-sources/inputs/name_ties.csv` (or `item_overrides.csv` when Natural Earth's own link is wrong). Open the item: it must be the land, not the dispute about it. No such item: leave `item` empty and say so in `label`.

### 9. Names, countries, leases, points

| Table | What a new territory needs |
|---|---|
| `data/names/common_names.csv` | a readable name when the register's is a description: the title of the English Wikipedia article on the place |
| `experiments/release-draft/inputs/attribution.csv` | its country, or `none`, with the rule behind it |
| `experiments/release-draft/inputs/custom_assignments.csv` | the ties of an own outline to its territory, where the file name does not say it |
| `experiments/release-draft/inputs/place_points.csv` | a point inside it, from the Wikidata item |

The build stops and names the row when one of them is missing.

### 11. Findings and the map

The checks stop the build when they find something that no row explains. Look at each place on the map (`make map`) or in a picture (`python3 experiments/release-draft/plot_findings.py`), and in the source of the line. If it is an error, correct the binding or the outline. If the world is like that (an exclave, two sources that draw a border differently), add a row with a point and the reason:

- `inputs/known_countries.csv`: GADM and World Polygons put a piece of land in different countries;
- `inputs/known_fragments.csv`: a detached piece of a territory beside another territory;
- `inputs/added_land_hand.csv`, `added_land_codes.csv`, `cut_off_hand.csv`: who gets a piece of land that GADM does not draw, when the nearest neighbour is not the answer.

Then look at every territory that is new or changed, whatever the checks say. Never add a row only to make a check pass.

### 13. Release

Write the page `docs/releases/<year>.md` after the one of [2026](releases/2026.md), with the "Known gaps" of the [package's README](../experiments/release-draft/README.md) and a paragraph that begins with `**Release candidate.`; draw its pictures (`python experiments/release-draft/pictures.py docs/releases/<year>`). Then [tools/release.py](../tools/release.py) does the rest:

| Command | What it does |
|---|---|
| `python tools/release.py clean DIR` | clones the repository into the new folder DIR and builds everything there from nothing; about three hours |
| `python tools/release.py mark <year>` | names the edition and sets its status to `release`, in the build, the package and the page; then look at `git diff`, commit and push |
| `python tools/release.py pack DIR` | compares the package with the one built in DIR, runs every check, builds the report and puts the files of the release into `dist/`; shows nothing to anybody |
| `python tools/release.py publish DIR` | does the same, then sets the tag and makes the release on GitHub. **Only after the owner has said to release this edition** |

Each command stops at the first thing that is wrong. Afterwards tell the consumer, and bring `docs/status.md` up to date.

## Check

Four kinds of checks, each for what the others cannot see. An edition needs the first three. The fourth is done when there is somebody; the release page says whether it was.

| | Question | How | Who |
|---|---|---|---|
| 1 | Is the package whole, and does every quote stand on its page? | `make check`; each line says what it answers. Before a release also `make compare`, `data/state-positions/check.py --verify` and `data/entry-rules/verify_facts.py`, which open the pages of the statements and of the entry rules | a script |
| 2 | Is the land where it should be? | `make check-map`, then the pictures of `plot_findings.py` and of every area the change touched. A finding is an error or a fact; only looking tells. Begin with those near a place of the consumer: `findings_near.py POINTS`. One with no place within a kilometre may be left (D106); the package's README says how many were left. Explained islets go into `inputs/known_fragments.csv` | eyes |
| 3 | Would somebody else get the same? (rule 30) | the set is made once more [from nothing](../process/README.md) by helpers who do not see this repository; then `check_points.py POINTS PLACED` (it also writes `cache/points_check.csv`, the places that another source puts in another country: look at them) and `experiments/from-nothing/compare_land.py RUN POINTS PLACED` | other readers, then a script |
| 4 | Is it true, and can the rules be understood? | a person from outside answers about a few places and compares afterwards: the report with `--reader` | a person |

**The two files.** POINTS is the list of the consumer's places (id, name, longitude, latitude, separated by tabs; the query is at the top of `check_points.py`). PLACED is what `check_points.py` writes: which territory each of them stands in. Both stay outside the repository.

**On which commit.** A result counts for the commit it was made on, with nothing changed since. Kind 3 holds on until a rule or a page of `process/` changes the answer of a place; a correction of the edition itself only needs `compare_land.py` again. Once before a release, `make from-scratch` in a fresh clone (about three hours).

**Reading kind 3.** `compare_land.py` ends with an error while a difference has no cause. For each difference open the sources of both sides before you write the cause into `inputs/<run>/land_causes.csv`, and begin with the question whether the edition is wrong: run 5 found such a mistake (D114). `whose` is `run`, `edition`, `border` (the place stands on the line) or `same` (one answer in two wordings). A mistake of the edition is mended, built and compared again; a mistake of the run means that a page of `process/` can be read in two ways, and the page is mended and tried.

**What it does not show.** Equal answers are not true answers: helpers of one maker that read one encyclopaedia can be wrong together. Say so wherever the numbers are given, and do not write "independently verified".

## Report

`make report` builds `tools/report/out/report.html`. Commit first: the page shows the checks only if they were made on the same commit with nothing changed since. Before you hand it over:

1. `look.mjs` says "no faults", and you have opened its pictures.
2. If a territory was added or its outline changed: `python tools/report/land.py <run>/set`, then `python tools/report/land.py --check`; a new territory also needs its Russian name in `names_ru.csv`.
3. Read `rules`, `check_ours` and `not` in `texts.json` against the edition: these sentences are written by hand.
4. For a person from outside build with `--reader` and hand over `reader.html`, not `report.html`: it asks first and shows the answers afterwards. The page says so itself. Its places stay out of git, and nobody tells the person an answer before they have finished.

Never hand over the viewer of `tools/map-viewer` or its data: they contain GADM, which may not be passed on.

## When a source has changed or gone

Every download is pinned by its sha256. A publisher can replace the file or move it; then the script stops and names the file. Never replace the checksum just to go on. For OpenStreetMap the checksum is of the elements without their last contributor's name: people rename their accounts, and an old state is then answered with the new name (seen on 2026-12-23).

1. **Same file elsewhere?** Look at the publisher's page for the version, then for an archived copy (`https://web.archive.org/cdx/search/cdx?url=<address>&output=json`; status 200, not 302). If the sha256 is the pinned one, change only the address.
2. **A newer version of it.** Download it to a temporary folder. Codes and property names may have changed, so find the features by name. Compare every outline we take from it with the one in the repository: the area of the symmetric difference, and where it lies.
   - no difference: change address, checksum, version, date read and feature ids;
   - a difference: look at where it is. A better drawing of the same line: re-pin and say so in the place's `notes`. Another line: that is a change of the edition, and it needs a reason other than "the file changed".
3. **The place is no longer in it, or the source is gone.** Take the next source in the ranking above, compare as in 2, and write in `notes` what stood there before and by how much it differs.
4. Rebuild, run the checks and look at the place on the map.

Example, 2026-12-23: OCHA republished its boundaries of Yemen, Sudan and Georgia. Socotra was the same line under a new code (`YE32` became `YEM.022`). Sudan's border moved by 137 km² at Kafia Kingi. Georgia's file no longer had South Ossetia as a unit, so its outline now comes from OpenStreetMap; the two differ by 101 of 3,860 km².

### Where each download is pinned

| Source | Pinned in |
|---|---|
| GADM 4.1 | `GADM_URL`, `GADM_SHA256` in `experiments/release-draft/make.py` |
| World Polygons 11.4, OpenStreetMap, OCHA boundaries, Natural Earth disputed areas | `inputs` in `data/custom-geometries/sources.json` |
| Natural Earth countries and points of view | `experiments/stage1-world-draft/inputs/sources.json`; `NE_URL` in `data/disputed-areas/refresh_machine.py` and `experiments/outline-sources/run.py` |
| UCDP conflicts | `experiments/settling-rule/inputs/sources.json` |
| ISO 3166-1, CLDR names | `data/names/lists.py` |
| Wikipedia revisions, UN votes | `data/state-positions/lists.json`, `data/entry-rules/sources.json`, `WIKIPEDIA_REVISION` in `data/disputed-areas/discover.py` |

The last row is read only while preparing an edition; the build does not need it.

**Is there a newer version?** The pinned address of each source stands in the file named above. Look at the publisher's own page: GADM [gadm.org](https://gadm.org), World Polygons [data.geodata.state.gov](https://data.geodata.state.gov), Natural Earth [its releases](https://github.com/nvkelso/natural-earth-vector/releases), UCDP [its downloads](https://ucdp.uu.se/downloads/), ISO codes [iso-codes](https://salsa.debian.org/iso-codes-team/iso-codes/-/tags), CLDR [cldr-json](https://github.com/unicode-org/cldr-json/releases). Moving to a new one is a decision: try it, and see which territories and which places change.

## What cannot be repeated exactly

The build gives the same bytes. The search behind the tables does not: another person or agent finds other pages and words a fact differently. What can be repeated is the check: every fact carries its source and passage, and these commands open the sources again and look for the passages:

```bash
python3 data/disputed-areas/verify_quotes.py
python3 data/entry-rules/verify_facts.py
python3 data/state-positions/check.py --verify
```

Two checks compare the package with the places of Track Your Regions, whose catalogue is not public: `check_points.py` and `points_outside_gadm.py`. Nothing in the package depends on them, and the build skips them.
