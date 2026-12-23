# Status

Updated: 2026-12-23.

## Focus

The first release of the political territory set (Stage 1; names: R068) for Track Your Regions (TYR): **the 2026 edition**, cutoff 2026-12-31; the next one is the end of 2027 (D049). It is what TYR needs to build points of view. The rules are decided (D038–D090 in [decisions.md](decisions.md), R045–R070 in [spec.md](spec.md)). The [release candidate](../experiments/release-draft/README.md) can be inspected on a local map ([tools/map-viewer](../tools/map-viewer/)). Issue [#31](https://github.com/uncovering-world/travel-regions-extraction/issues/31).

## State of the candidate

- The list is the 2026 edition's. New territories: Shaksgam (D089), southern Belize, the Tunbs and Ilemi (claims pressed, people live there), Puntland (its own entry rule, in force at the end of 2025 and still described so on 3 October 2026).
- **The package on disk is older than the list.** On 2026-12-23 five territories became special places: Ankoko Island, the Shebaa Farms, the Gazakh exclaves and La Güera (D090), and Sakteng (China has named it in one year only, D071). The list, the outlines and the tables they come from are changed; the package, its map and areas are rebuilt by the next full `make.py`.
- Worked out and left without a territory, with the reason in the package's README: Ivangorod with Pechory, the north of the Bhutan–China border, al-Fashaga, the Durand Line, the Saudi–Emirati border.
- The format is described in [schemas/political-territory-set](../schemas/political-territory-set/README.md), the build checks itself against it, and a small sample package stands beside it ([#46](https://github.com/uncovering-world/travel-regions-extraction/issues/46)). `view_XX` columns are gone, `views.csv` holds every view; `control.csv` says which areas taken by force are unsettled (R049); `areas.csv` gives areas.
- News of October to December 2026, read on 2026-12-22 and 23: nothing changes the list. The UK–EU agreement on Gibraltar has applied provisionally since 15 July 2026 and does not make it part of Schengen; Gibraltar has an ISO entry anyway. South Sudan rejected recognising Somaliland (December 2025, repeated in January 2026). As far as a web search on 2026-12-22 showed, the UK–Mauritius treaty on Chagos and the French–Dutch border treaty on Saint Martin are not in force.
- Known gaps for the release notes: in the [package's README](../experiments/release-draft/README.md#known-gaps-of-the-2026-edition).

## Waiting for the owner

- The word that the package is released: then manifest `status` `release`, a tag, and a message to TYR's Syncer session. `added_land_D081` (1 GB, derived from GADM) stays out of git and is handed over on this machine.
- Whether Azad Kashmir and Gilgit-Baltistan are one territory: same holder, same claimant, no entry rule of their own (asked on 2026-12-23).
- Whether an uninhabited island that nobody may enter without a permit is a territory for that reason alone. The candidate has three (Macquarie, Clipperton, Jan Mayen) and leaves out about 40 like them ([rule agreement](../experiments/rule-agreement/README.md)). To be asked after the first.
- When the search for the travel canon's method starts ([#28](https://github.com/uncovering-world/travel-regions-extraction/issues/28), #33–#45); it does not need the release to be tagged.
- Open questions: Q013, Q015, Q016, Q018, Q019, Q020; Q024 items 1–6 belong to [#44](https://github.com/uncovering-world/travel-regions-extraction/issues/44).

## Next step

1. Look once more at the news on 31 December: Puntland's entry rule, Kafia Kingi, the ceasefire talks in Ukraine.
2. After the release, additions that break no loader: special places with their shapes and holders, markers, Olivenza's outline (first), the table from the previous release ([#48](https://github.com/uncovering-world/travel-regions-extraction/issues/48)).

## Good to know

- How precise a border must be: R060 stands until TYR's study ([track-your-regions#3387](https://github.com/uncovering-world/track-your-regions/issues/3387)); no hand work on strips that meet none of its conditions.
- UCDP's conflict data end in 2025: 2026 is unknown, not quiet.
- Known GADM defects for Stage 2: Lake Erie filed wholly under Ohio on the United States' side, Uttarakhand and Himachal Pradesh listed three times each, a Ukrainian unit named "?" (#45).
- Tools: Python with shapely and pyproj is `~/.cache/ctr-scratch/venv/bin/python`. Drawing the map takes a quarter of an hour and goes through `~/.cache/tyr-heavy.lock`; TYR shares the machine. Catalogue points are a read-only snapshot under `~/tyr-exports/`; OpenStreetMap extracts come from the Syncer session, one request per planet pass.
- Long term: a release for every year from 2000 ([#30](https://github.com/uncovering-world/travel-regions-extraction/issues/30)).
