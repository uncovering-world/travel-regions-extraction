# Status

Updated: 2026-12-30.

## Focus

The first release of the political territory set (Stage 1; names: R068) for Track Your Regions (TYR): **the 2026 edition**, cutoff 2026-12-31; the next one is the end of 2027 (D049). It is what TYR needs to build points of view. The rules are decided (D038–D100 in [decisions.md](decisions.md), R045–R074 in [spec.md](spec.md)). The [release candidate](../experiments/release-draft/README.md) can be inspected on a local map ([tools/map-viewer](../tools/map-viewer/)). Issue [#31](https://github.com/uncovering-world/travel-regions-extraction/issues/31).

## State of the candidate

- The list is the 2026 edition's. New territories: Shaksgam (D089), southern Belize, the Tunbs and Ilemi (claims pressed, people live there), Puntland (its own entry rule, in force at the end of 2025 and still described so on 3 October 2026).
- The package was built again from the outlines on, on 2026-12-27: **342 territories**, decided by `process/4-decide.py` alone from one page of rules, [process/rules.md](../process/rules.md) (D096). Against the 346 of that morning: Agaléga, the Coco Islands, the Mergui and the Dahlak archipelagos are special places with the mark "little information" now (D099); the Halaib Triangle has its 17,901 km² again (82 before: the Red Sea State had taken them); votes of the General Assembly are counted for Chagos, Mayotte and Karki, and the newest one for the Golan and East Jerusalem. Every changed place was looked at on the map.
- The quotes are checked against their pages: entry rules 514 found, 9 could not be opened; disputed areas 1231 found, 1 could not be opened. 98 pages of entry rules have a copy in a web archive ([archived.csv](../data/entry-rules/archived.csv)); for 12 more it could not be made.
- Earlier, against the 336 of 24 December: new were the Chinese-held part of Demchok, the Spratly Islands held by Vietnam and by the Philippines (one territory before), and the islands of Kwajalein Atoll leased to the United States; gone were Nakhchivan, the Andaman and Nicobar Islands, Penghu, Minicoy, Kinmen with Matsu (D098), the Lawa headwaters and Rincón de Artigas (D095). Two entries of ISO have no land of their own: Saint Helena's and Micronesia's.
- An islet that borders nothing now goes to the nearest territory of its country (reading of R064); before, 510 of them stood with the mainland's entry and 113 of Micronesia with nobody.
- The release page with pictures: [docs/releases/2026.md](releases/2026.md).
- Worked out and left without a territory, with the reason in the package's README: the north of the Bhutan–China border, the Durand Line, the Saudi–Emirati border, the strip along the Orange River.
- The format is described in [schemas/political-territory-set](../schemas/political-territory-set/README.md), the build checks itself against it, and a small sample package stands beside it ([#46](https://github.com/uncovering-world/travel-regions-extraction/issues/46)). `view_XX` columns are gone, `views.csv` holds every view; `control.csv` says which areas taken by force are unsettled (R049); `areas.csv` gives areas.
- News of October to December 2026, read on 2026-12-22 and 23: nothing changes the list. The UK–EU agreement on Gibraltar has applied provisionally since 15 July 2026 and does not make it part of Schengen; Gibraltar has an ISO entry anyway. South Sudan rejected recognising Somaliland (December 2025, repeated in January 2026). As far as a web search on 2026-12-22 showed, the UK–Mauritius treaty on Chagos and the French–Dutch border treaty on Saint Martin are not in force.
- Known gaps for the release notes: in the [package's README](../experiments/release-draft/README.md#known-gaps-of-the-2026-edition).

## Experiment at work

- [from-nothing](../experiments/from-nothing/README.md): **run 3 ended on 2026-12-27.** It found 87 of our 99 special territories (88%), we have 102 of its 120 (85%); against run 2, 88% and 82%; points of view agree to 99.7%. Not reproducible yet (95% asked). Of the 26 causes 12 lie with the pages, 6 with the reader, 7 with thin sources, 1 with us; the seven thin ones are met by D099. The pages and `8-build.py` are mended; no reader has tried them yet.
- Its candidates for our own list are dealt with: entered as above; Rodrigues, Torres Strait and three Papuan provinces left out for want of a good source (for Rodrigues there is one now, see round 10: to be looked at again before the release); Grenada and Suriname count as having withdrawn their recognition of Kosovo.

## Waiting for the owner

- Put off with the entry rules ([#50](https://github.com/uncovering-world/travel-regions-extraction/issues/50)): the classes of importance and their bars ([importance-classes](../experiments/importance-classes/README.md)). For the disputed land 95% both ways stands.
- The questions of the audit that were marked for the owner turned out to be decided already: a claim ends only by an act in force (D068); the size of 2,500 km² (D089); unclaimed land is a territory without a test of size or people (D054); the settling time is information, because disputed land has no country of ours (D086). "The rest of the country" and "somebody lives there" have one written meaning now; the second brings in the leased islands of Kwajalein Atoll.
- After reproducibility is shown: the review of the rules, then the word that the package is released (D094). Then manifest `status` `release`, a tag, and a message to TYR's Syncer session. `added_land_D081` (1 GB, derived from GADM) stays out of git and is handed over on this machine.
- When the search for the travel canon's method starts ([#28](https://github.com/uncovering-world/travel-regions-extraction/issues/28), #33–#45); it does not need the release to be tagged.
- Open questions: Q013, Q015, Q016, Q018, Q019, Q020; Q024 items 1–6 belong to [#44](https://github.com/uncovering-world/travel-regions-extraction/issues/44).

## Next step

**Reproducibility comes first (D094).**

0. **What the release waits for (D100, R074; owner, 2026-12-27): the disputed land and the points of view.** Territories by an entry rule are in the same set, marked by their `basis`, and do not hold it. **Run 4, only this part again from nothing, ended on 2026-12-30 ([result](../experiments/from-nothing/README.md#run-4-against-our-edition-2026-12-30), [#49](https://github.com/uncovering-world/travel-regions-extraction/issues/49)): not reproducible.** It has 45 of our 55 (82%), we have 50 of its 55 (91%); 95% both ways was asked. The points of view agree to 99.6%. Mending the words after each run has not brought the lists together: the places near a bar hang on one answer, and that on one source. **On hold:** what the set must do for Track Your Regions, and so what a release waits for, is to be worked out with the owner as written requirements in a session of its own; the page will stand in the Track Your Regions repository, and once it is merged and the owner has said so here, it is adopted by a decision and linked from this page and AGENTS.md, without a copy ([#27](https://github.com/uncovering-world/travel-regions-extraction/issues/27)); until then no new run or trial starts and no rule about the release changes. Ready for it: [why the lists differ](research/2026-12-30-finding-and-judging.md), with a first proposal of a trial, since replaced, [what ready data sets could replace](research/2026-12-30-ready-data-sets.md), and [three draft requirements tried on paper](research/2026-12-30-three-requirements-on-paper.md), which found that our edition lacks Israel's claim to the West Bank and Russia's to four Ukrainian oblasts, and says nothing of who runs Gaza. New: asked only who holds a land and who claims it, runs 2 to 4 agree on all but one of the lands where the consumer has places ([per-place-questions](../experiments/per-place-questions/README.md)); a trial over 11 countries is planned there and waits for the owner's word. Mistakes to mend afterwards: Ankoko and the pocket at Kendija (whether people live there), Akrotiri and Dhekelia and Koalou (looked at again), step 5 (land behind a front must not go into another territory); the outline of Junagadh, taken whole from Natural Earth, holds the town of Diu, which our sources do not name as part of the claim (found 2026-12-30; to be checked and cut out). The method: [how other fields do it](research/2026-12-27-agreement-between-readers.md), [rounds 8 to 10](../experiments/rule-agreement/README.md).
   Put off until after the release ([#50](https://github.com/uncovering-world/travel-regions-extraction/issues/50)): the search for places with entry rules (the recheck proposed after round 10 is not made), the bars of the importance classes, facts of single entry-rule places.
1. Still open in the rules, each to be counted over all places first: a rule in force whose beginning nobody can find (rule 16; counted on 2026-12-27: over our edition and all runs it decides four places only, the states of Micronesia in run 3), islands closed by the institution that uses them, two halves without a line between them (rule 8), how a state that claims all of another counts for its pieces. Another full run only with the owner's word.
2. The owner reviews the rules ([process/rules.md](../process/rules.md)); release.

Also:

1. Look once more at the news on 31 December: Puntland's entry rule, Kafia Kingi, the ceasefire talks in Ukraine, and the bills in the Knesset on annexation and on the Oslo agreements (R072).
2. After the release, additions that break no loader: special places with their shapes and holders, markers, Olivenza's outline (first), the table from the previous release ([#48](https://github.com/uncovering-world/travel-regions-extraction/issues/48)).

## Good to know

- How precise a border must be: R060 stands until TYR's study ([track-your-regions#3387](https://github.com/uncovering-world/track-your-regions/issues/3387)); no hand work on strips that meet none of its conditions.
- UCDP's conflict data end in 2025: 2026 is unknown, not quiet.
- Known GADM defects for Stage 2: Lake Erie filed wholly under Ohio on the United States' side, Uttarakhand and Himachal Pradesh listed three times each, a Ukrainian unit named "?" (#45).
- Tools: Python with shapely and pyproj is `~/.cache/ctr-env/py314/bin/python` (3.14, installed by uv; the system went to 3.15 on 2026-12-23, and the older environments broke). Drawing the map takes a quarter of an hour and goes through `~/.cache/tyr-heavy.lock`; TYR shares the machine. Catalogue points are a read-only snapshot under `~/tyr-scratch/real-points/`; OpenStreetMap extracts come from the Syncer session, one request per planet pass.
- Long term: a release for every year from 2000 ([#30](https://github.com/uncovering-world/travel-regions-extraction/issues/30)).
