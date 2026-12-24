# Status

Updated: 2026-12-24.

## Focus

The first release of the political territory set (Stage 1; names: R068) for Track Your Regions (TYR): **the 2026 edition**, cutoff 2026-12-31; the next one is the end of 2027 (D049). It is what TYR needs to build points of view. The rules are decided (D038–D098 in [decisions.md](decisions.md), R045–R072 in [spec.md](spec.md)). The [release candidate](../experiments/release-draft/README.md) can be inspected on a local map ([tools/map-viewer](../tools/map-viewer/)). Issue [#31](https://github.com/uncovering-world/travel-regions-extraction/issues/31).

## State of the candidate

- The list is the 2026 edition's. New territories: Shaksgam (D089), southern Belize, the Tunbs and Ilemi (claims pressed, people live there), Puntland (its own entry rule, in force at the end of 2025 and still described so on 3 October 2026).
- The package was built from the sources on 2026-12-24: **336 territories**. New since the morning: Gaza (D092), Hatay (D093), Savanes, the four states of Micronesia, the Andaman and Nicobar Islands, St. Martin's Island and Maekel (entry rules, R056). Zanzibar's ground is now the passport check. Two entries of ISO have no land of their own: Saint Helena's and Micronesia's. The changed places were looked at on the map; no territory has an unexplained fragment.
- An islet that borders nothing now goes to the nearest territory of its country (reading of R064); before, 510 of them stood with the mainland's entry and 113 of Micronesia with nobody.
- The release page with pictures: [docs/releases/2026.md](releases/2026.md).
- Worked out and left without a territory, with the reason in the package's README: Ivangorod with Pechory, the north of the Bhutan–China border, al-Fashaga, the Durand Line, the Saudi–Emirati border.
- The format is described in [schemas/political-territory-set](../schemas/political-territory-set/README.md), the build checks itself against it, and a small sample package stands beside it ([#46](https://github.com/uncovering-world/travel-regions-extraction/issues/46)). `view_XX` columns are gone, `views.csv` holds every view; `control.csv` says which areas taken by force are unsettled (R049); `areas.csv` gives areas.
- News of October to December 2026, read on 2026-12-22 and 23: nothing changes the list. The UK–EU agreement on Gibraltar has applied provisionally since 15 July 2026 and does not make it part of Schengen; Gibraltar has an ISO entry anyway. South Sudan rejected recognising Somaliland (December 2025, repeated in January 2026). As far as a web search on 2026-12-22 showed, the UK–Mauritius treaty on Chagos and the French–Dutch border treaty on Saint Martin are not in force.
- Known gaps for the release notes: in the [package's README](../experiments/release-draft/README.md#known-gaps-of-the-2026-edition).

## Experiment at work

- [from-nothing](../experiments/from-nothing/README.md): the run has ended (2026-12-24). All eight steps can be done, but the result is not ours: 87% of our special territories found, 69% of its own are in ours. The causes are named, scripts and pages are mended. Four new readers tried the new words of step 3 on 38 hard places: the same outcome for 36 (95%), [round 4](../experiments/rule-agreement/README.md#round-4-2026-12-24-the-page-after-the-run-from-nothing).
- Its candidates for our own list are dealt with: entered as above; Rodrigues, Torres Strait and three Papuan provinces left out for want of a good source; Grenada and Suriname count as having withdrawn their recognition of Kosovo.

## Waiting for the owner

- One at a time, from the audit: what "the rest of the country" means (5), whether a government's statement ends a claim (9a), the size rule (10), the settling time (13), unclaimed land (15).
- After reproducibility is shown: the review of the rules, then the word that the package is released (D094). Then manifest `status` `release`, a tag, and a message to TYR's Syncer session. `added_land_D081` (1 GB, derived from GADM) stays out of git and is handed over on this machine.
- When the search for the travel canon's method starts ([#28](https://github.com/uncovering-world/travel-regions-extraction/issues/28), #33–#45); it does not need the release to be tagged.
- Open questions: Q013, Q015, Q016, Q018, Q019, Q020; Q024 items 1–6 belong to [#44](https://github.com/uncovering-world/travel-regions-extraction/issues/44).

## Next step

**Paused on 2026-12-24 until 2026-12-26, 16:00 Berlin (the account's weekly limit).** Everything is committed on the branch `one-rule-set`; `main` still has the consistent package of 336 territories. No helper or build is running. Go on here, in this order:

1. Bring `process/` in line with decisions already made. First: a claim ends only by an explicit act in force (D068); `process/3-facts.md`, `claimants`, also accepts a government's statement (audit, finding 9a).
2. One page of rules in `process/`; the pages, the skill `ctr-build` and spec.md point to it (D096).
3. Replace the hand tables that still hold a judgement: `links.csv`, `no_outline.csv`, `whole_named_unit`.
4. Outlines for `demchok-china`, `spratly-vietnam`, `spratly-philippines`; file the three statements on the Spratly Islands in `data/state-positions/positions.csv` under the parts; full build; numbers in the release page; then merge into `main`. Until then `test_package` and `test_state_positions` fail on the branch.
5. Two independent runs from nothing, compared with each other and with the edition.

The reasons and details:

**Reproducibility comes first (D094).** Today's rules applied to the facts of the first run give 78 of our 89 territories without an ISO entry (88%); ten of the 89 were entered because that run had found them, so the figure flatters.

1. One register of rules (D096), after the [audit](reviews/2026-12-24-rules-audit.md) (input, not adopted).
   - Done, on the branch `one-rule-set`: `process/4-decide.py` alone decides the edition; `experiments/stage1-list/to_facts.py` gives it our tables, `run.py` only writes the answers down. Of 336 territories 333 stay. The Lawa headwaters and Rincón de Artigas become special places (D095: one year of acts and none found otherwise). Land held in parts is cut into the part of each holder (R048, `inputs/parts.csv`): Demchok gets a second territory, held by China; the Spratly Islands become two, held by Vietnam and by the Philippines, and three special places. By D098 Nakhchivan, the Andaman and Nicobar Islands, Penghu, Minicoy, and Kinmen with Matsu are no territories any more. That makes 333. The release page and the package still show 336.
   - To do before the branch goes to `main`: outlines of the new parts, the statements on the Spratly Islands filed under the parts (`data/state-positions/positions.csv`), a full build. Until then two tests fail on the branch, because the package is older than the list.
   - To do: the rules of spec.md that `process/` lacks go into one page of rules there; spec.md and the pages point to it.
   - Hand tables that still hold a judgement: `links.csv` (what lies inside what), `no_outline.csv`, `whole_named_unit` in the census.
2. Mend what it finds; what is a choice goes to the owner.
3. Two new independent runs from nothing, compared with each other and with the edition. Repeat 2 and 3 until they agree.
4. The owner reviews the rules; release.

Also:

1. Look once more at the news on 31 December: Puntland's entry rule, Kafia Kingi, the ceasefire talks in Ukraine, and the bills in the Knesset on annexation and on the Oslo agreements (R072).
2. After the release, additions that break no loader: special places with their shapes and holders, markers, Olivenza's outline (first), the table from the previous release ([#48](https://github.com/uncovering-world/travel-regions-extraction/issues/48)).

## Good to know

- How precise a border must be: R060 stands until TYR's study ([track-your-regions#3387](https://github.com/uncovering-world/track-your-regions/issues/3387)); no hand work on strips that meet none of its conditions.
- UCDP's conflict data end in 2025: 2026 is unknown, not quiet.
- Known GADM defects for Stage 2: Lake Erie filed wholly under Ohio on the United States' side, Uttarakhand and Himachal Pradesh listed three times each, a Ukrainian unit named "?" (#45).
- Tools: Python with shapely and pyproj is `~/.cache/ctr-env/py314/bin/python` (3.14, installed by uv; the system went to 3.15 on 2026-12-23, and the older environments broke). Drawing the map takes a quarter of an hour and goes through `~/.cache/tyr-heavy.lock`; TYR shares the machine. Catalogue points are a read-only snapshot under `~/tyr-scratch/real-points/`; OpenStreetMap extracts come from the Syncer session, one request per planet pass.
- Long term: a release for every year from 2000 ([#30](https://github.com/uncovering-world/travel-regions-extraction/issues/30)).
