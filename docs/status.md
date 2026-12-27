# Status

Updated: 2026-12-27.

## Focus

The first release of the political territory set (Stage 1; names: R068) for Track Your Regions (TYR): **the 2026 edition**, cutoff 2026-12-31; the next one is the end of 2027 (D049). It is what TYR needs to build points of view. The rules are decided (D038–D098 in [decisions.md](decisions.md), R045–R072 in [spec.md](spec.md)). The [release candidate](../experiments/release-draft/README.md) can be inspected on a local map ([tools/map-viewer](../tools/map-viewer/)). Issue [#31](https://github.com/uncovering-world/travel-regions-extraction/issues/31).

## State of the candidate

- The list is the 2026 edition's. New territories: Shaksgam (D089), southern Belize, the Tunbs and Ilemi (claims pressed, people live there), Puntland (its own entry rule, in force at the end of 2025 and still described so on 3 October 2026).
- The package was built from the sources on 2026-12-27: **346 territories**, decided by `process/4-decide.py` alone from one page of rules, [process/rules.md](../process/rules.md) (D096). Against the 332 of 26 December, 17 are new. By an entry rule: Agalega, the Coco Islands, Dashoguz, Gorgona, Kharg, N'Djamena, Pyongyang, Rason, the Red Sea State, the Dahlak and the Mergui islands, Karabakh with East Zangezur. By a claim: al-Fashaga, the 14-Mile Area, Ivangorod, Pechory, and Sool with Sanaag and Cayn. Three are gone: Socotra (no rule of its own found), Artsvashen (nobody lives there), Ghajar (no edge of its own). Every changed place was looked at on the map.
- The quotes are checked against their pages: entry rules 514 found, 9 could not be opened; disputed areas 1231 found, 1 could not be opened. 98 pages of entry rules have a copy in a web archive ([archived.csv](../data/entry-rules/archived.csv)); for 12 more it could not be made.
- Earlier, against the 336 of 24 December: new were the Chinese-held part of Demchok, the Spratly Islands held by Vietnam and by the Philippines (one territory before), and the islands of Kwajalein Atoll leased to the United States; gone were Nakhchivan, the Andaman and Nicobar Islands, Penghu, Minicoy, Kinmen with Matsu (D098), the Lawa headwaters and Rincón de Artigas (D095). Two entries of ISO have no land of their own: Saint Helena's and Micronesia's.
- An islet that borders nothing now goes to the nearest territory of its country (reading of R064); before, 510 of them stood with the mainland's entry and 113 of Micronesia with nobody.
- The release page with pictures: [docs/releases/2026.md](releases/2026.md).
- Worked out and left without a territory, with the reason in the package's README: the north of the Bhutan–China border, the Durand Line, the Saudi–Emirati border, the strip along the Orange River.
- The format is described in [schemas/political-territory-set](../schemas/political-territory-set/README.md), the build checks itself against it, and a small sample package stands beside it ([#46](https://github.com/uncovering-world/travel-regions-extraction/issues/46)). `view_XX` columns are gone, `views.csv` holds every view; `control.csv` says which areas taken by force are unsettled (R049); `areas.csv` gives areas.
- News of October to December 2026, read on 2026-12-22 and 23: nothing changes the list. The UK–EU agreement on Gibraltar has applied provisionally since 15 July 2026 and does not make it part of Schengen; Gibraltar has an ISO entry anyway. South Sudan rejected recognising Somaliland (December 2025, repeated in January 2026). As far as a web search on 2026-12-22 showed, the UK–Mauritius treaty on Chagos and the French–Dutch border treaty on Saint Martin are not in force.
- Known gaps for the release notes: in the [package's README](../experiments/release-draft/README.md#known-gaps-of-the-2026-edition).

## Experiment at work

- [from-nothing](../experiments/from-nothing/README.md): **run 2 of the second trial ended on 2026-12-26.** Against our edition of that day it has 74 of our 85 special territories (87%), we have 86 of its 108 (80%; run 1: 69%); points of view agree to 99.6%. Not reproducible yet (95% asked). About half of the 33 differences are holes on our side: our census of entry rules lacks places, and 205 of the 230 places that we leave out have a fact nobody looked up. The pages are mended and tried by pairs of new readers on the most doubtful places ([rule-agreement](../experiments/rule-agreement/README.md)): round 5 gave the same outcome for 26 of 35, round 6 for 20 of 25, neither good enough; round 7 for 18 of 20, good enough.
- Its candidates for our own list are dealt with: entered as above; Rodrigues, Torres Strait and three Papuan provinces left out for want of a good source; Grenada and Suriname count as having withdrawn their recognition of Kosovo.

## Waiting for the owner

- The questions of the audit that were marked for the owner turned out to be decided already: a claim ends only by an act in force (D068); the size of 2,500 km² (D089); unclaimed land is a territory without a test of size or people (D054); the settling time is information, because disputed land has no country of ours (D086). "The rest of the country" and "somebody lives there" have one written meaning now; the second brings in the leased islands of Kwajalein Atoll.
- After reproducibility is shown: the review of the rules, then the word that the package is released (D094). Then manifest `status` `release`, a tag, and a message to TYR's Syncer session. `added_land_D081` (1 GB, derived from GADM) stays out of git and is handed over on this machine.
- When the search for the travel canon's method starts ([#28](https://github.com/uncovering-world/travel-regions-extraction/issues/28), #33–#45); it does not need the release to be tagged.
- Open questions: Q013, Q015, Q016, Q018, Q019, Q020; Q024 items 1–6 belong to [#44](https://github.com/uncovering-world/travel-regions-extraction/issues/44).

## Next step

**Reproducibility comes first (D094).**

1. The facts on which both readers agree are entered and the list is built again; the places that we leave out with a fact nobody looked up come next.
2. Run 3 on the mended pages is **at work since 2026-12-27**; [what counts as agreement](../experiments/from-nothing/README.md#run-3-started-2026-12-27-what-will-count-as-agreement) was written before. Another full run only with the owner's word.
3. The owner reviews the rules ([process/rules.md](../process/rules.md)); release.

Also:

1. Look once more at the news on 31 December: Puntland's entry rule, Kafia Kingi, the ceasefire talks in Ukraine, and the bills in the Knesset on annexation and on the Oslo agreements (R072).
2. After the release, additions that break no loader: special places with their shapes and holders, markers, Olivenza's outline (first), the table from the previous release ([#48](https://github.com/uncovering-world/travel-regions-extraction/issues/48)).

## Good to know

- How precise a border must be: R060 stands until TYR's study ([track-your-regions#3387](https://github.com/uncovering-world/track-your-regions/issues/3387)); no hand work on strips that meet none of its conditions.
- UCDP's conflict data end in 2025: 2026 is unknown, not quiet.
- Known GADM defects for Stage 2: Lake Erie filed wholly under Ohio on the United States' side, Uttarakhand and Himachal Pradesh listed three times each, a Ukrainian unit named "?" (#45).
- Tools: Python with shapely and pyproj is `~/.cache/ctr-env/py314/bin/python` (3.14, installed by uv; the system went to 3.15 on 2026-12-23, and the older environments broke). Drawing the map takes a quarter of an hour and goes through `~/.cache/tyr-heavy.lock`; TYR shares the machine. Catalogue points are a read-only snapshot under `~/tyr-scratch/real-points/`; OpenStreetMap extracts come from the Syncer session, one request per planet pass.
- Long term: a release for every year from 2000 ([#30](https://github.com/uncovering-world/travel-regions-extraction/issues/30)).
