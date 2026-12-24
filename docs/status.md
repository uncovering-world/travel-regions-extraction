# Status

Updated: 2026-12-24.

## Focus

The first release of the political territory set (Stage 1; names: R068) for Track Your Regions (TYR): **the 2026 edition**, cutoff 2026-12-31; the next one is the end of 2027 (D049). It is what TYR needs to build points of view. The rules are decided (D038–D091 in [decisions.md](decisions.md), R045–R071 in [spec.md](spec.md)). The [release candidate](../experiments/release-draft/README.md) can be inspected on a local map ([tools/map-viewer](../tools/map-viewer/)). Issue [#31](https://github.com/uncovering-world/travel-regions-extraction/issues/31).

## State of the candidate

- The list is the 2026 edition's. New territories: Shaksgam (D089), southern Belize, the Tunbs and Ilemi (claims pressed, people live there), Puntland (its own entry rule, in force at the end of 2025 and still described so on 3 October 2026).
- The package was built from the sources on 2026-12-24: **327 territories**. Macquarie Island, Clipperton Island and Jan Mayen went back to their countries (D091). It takes in the five areas that became special places on 2026-12-23: Ankoko Island, the Shebaa Farms, the Gazakh exclaves and La Güera (D090), and Sakteng (D071). The list has one entry more: Saint Helena's, which has no land of its own. The changed places were looked at on the map, and no territory has an unexplained fragment.
- Worked out and left without a territory, with the reason in the package's README: Ivangorod with Pechory, the north of the Bhutan–China border, al-Fashaga, the Durand Line, the Saudi–Emirati border.
- The format is described in [schemas/political-territory-set](../schemas/political-territory-set/README.md), the build checks itself against it, and a small sample package stands beside it ([#46](https://github.com/uncovering-world/travel-regions-extraction/issues/46)). `view_XX` columns are gone, `views.csv` holds every view; `control.csv` says which areas taken by force are unsettled (R049); `areas.csv` gives areas.
- News of October to December 2026, read on 2026-12-22 and 23: nothing changes the list. The UK–EU agreement on Gibraltar has applied provisionally since 15 July 2026 and does not make it part of Schengen; Gibraltar has an ISO entry anyway. South Sudan rejected recognising Somaliland (December 2025, repeated in January 2026). As far as a web search on 2026-12-22 showed, the UK–Mauritius treaty on Chagos and the French–Dutch border treaty on Saint Martin are not in force.
- Known gaps for the release notes: in the [package's README](../experiments/release-draft/README.md#known-gaps-of-the-2026-edition).

## Experiment at work

- [from-nothing](../experiments/from-nothing/README.md): the run has ended (2026-12-24). All eight steps can be done, but the result is not ours: 87% of our special territories found, 69% of its own are in ours. The causes are named, scripts and pages are mended. Four new readers tried the new words of step 3 on 38 hard places: the same outcome for 36 (95%), [round 4](../experiments/rule-agreement/README.md#round-4-2026-12-24-the-page-after-the-run-from-nothing).
- **Candidates for our own list that came out of it,** to be checked before the release:
  - Supported by official pages opened on 2026-12-24 (St. Martin's Island: by a newspaper on the ministry's directive), to be entered: Savanes (Togo), the four states of Micronesia, the Andaman and Nicobar Islands, St. Martin's Island (Bangladesh), Maekel with Asmara (British advice: the province; Canadian: 25 km).
  - Weak, left out unless a better source is found: Rodrigues, Torres Strait Island Region, Central, Highland and South Papua.
  - No change: 14-Mile Area and Rukwanzi (fewer than two acts in ten years), Pechory (Estonia has said that it makes no claim); both readers agree.
  - To correct: the ground for Zanzibar (a check of foreigners' passports, not insurance, R056), Grenada and Suriname in the recognition of Kosovo. To look at: the pockets beside Gornja Siga.

## Waiting for the owner

- The Palestinian territories: one territory as now, two (West Bank, Gaza) or four (Area C and the Israeli-held part of Gaza apart). Israel's holding of Area C since 1967 (R048, R049) speaks for a territory of its own; against it, no recorded view puts it in another country, and the Interim Agreement of 1995 calls the West Bank and the Gaza Strip "a single territorial unit". Gaza has an entry permit of its own (R056). Proposed: two.
- Hatay: does a claim end when the claimant's new government draws the land on the other side of the border on its own maps (against the letter of D068)?
- The word that the package is released: then manifest `status` `release`, a tag, and a message to TYR's Syncer session. `added_land_D081` (1 GB, derived from GADM) stays out of git and is handed over on this machine.
- When the search for the travel canon's method starts ([#28](https://github.com/uncovering-world/travel-regions-extraction/issues/28), #33–#45); it does not need the release to be tagged.
- Open questions: Q013, Q015, Q016, Q018, Q019, Q020; Q024 items 1–6 belong to [#44](https://github.com/uncovering-world/travel-regions-extraction/issues/44).

## Next step

1. Look once more at the news on 31 December: Puntland's entry rule, Kafia Kingi, the ceasefire talks in Ukraine.
2. After the release, additions that break no loader: special places with their shapes and holders, markers, Olivenza's outline (first), the table from the previous release ([#48](https://github.com/uncovering-world/travel-regions-extraction/issues/48)).

## Good to know

- How precise a border must be: R060 stands until TYR's study ([track-your-regions#3387](https://github.com/uncovering-world/track-your-regions/issues/3387)); no hand work on strips that meet none of its conditions.
- UCDP's conflict data end in 2025: 2026 is unknown, not quiet.
- Known GADM defects for Stage 2: Lake Erie filed wholly under Ohio on the United States' side, Uttarakhand and Himachal Pradesh listed three times each, a Ukrainian unit named "?" (#45).
- Tools: Python with shapely and pyproj is `~/.cache/ctr-env/py314/bin/python` (3.14, installed by uv; the system went to 3.15 on 2026-12-23, and the older environments broke). Drawing the map takes a quarter of an hour and goes through `~/.cache/tyr-heavy.lock`; TYR shares the machine. Catalogue points are a read-only snapshot under `~/tyr-scratch/real-points/`; OpenStreetMap extracts come from the Syncer session, one request per planet pass.
- Long term: a release for every year from 2000 ([#30](https://github.com/uncovering-world/travel-regions-extraction/issues/30)).
