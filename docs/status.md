# Status

Updated: 2027-01-02.

## Focus

**The search for the way to build the travel canon** ([#28](https://github.com/uncovering-world/travel-regions-extraction/issues/28)), started on the owner's word of 2027-01-02: [how others do it](research/2027-01-02-how-others-divide-the-world.md) is known: nobody has a repeatable rule for a border inside a country. First looks at [the first methods](../experiments/travel-canon/README.md): ERP as written takes famous places apart; lines a program draws itself move with every number; borders that exist, with the level chosen by what there is to do, come closest to the guides. A simple first version comes before a complete one. How NomadMania builds its rules is studied; the rules themselves are not taken over (owner).

**The 2026 edition of the political territory set is released**: [political-territory-set-2026](https://github.com/uncovering-world/travel-regions-extraction/releases/tag/political-territory-set-2026), 2027-01-02, commit 1a31e6b. A build from nothing repeated all 1060 derived files byte for byte. The next edition describes the end of 2027 (D049); how to make it stands in the [README](../README.md).

## State of the 2026 edition

- **314 territories** by the [requirements of Track Your Regions](https://github.com/uncovering-world/track-your-regions/blob/main/docs/vision/political-territory-set.md) (D104, R076; adopted 2026-12-31, to be tried): 249 entries of ISO, 58 where states disagree whose the land is, 5 zones of their own, 2 that nobody claims. An entry rule makes no territory (D101), nor does a lease (D105). By name, against the 342 of 27 December: [2026-changes.md](releases/2026-changes.md).
- One page of rules, [process/rules.md](../process/rules.md), and `process/4-decide.py` decide the list. The format of the package is 3.0.0 (2027-01-02: two lists of places of the consumer's catalogue left it; the catalogue is not public).
- Claims were searched at the places of the consumer and at the best-known lands. 67 lands are "not checked" and stand with their holder; about 35 of them have an outline, none of those holds a place.
- A place at the land, but no outline of the land in any source: Preah Vihear and David Gareja. The temple and the monastery themselves stand in the right country.
- Catalogue places near a border: the 60 that GADM and the State Department put into different countries were gone through (TYR's session measured them, [track-your-regions#3387](https://github.com/uncovering-world/track-your-regions/issues/3387)); outlines were added where GADM was wrong. Bridges and tunnels stand in two countries by nature. Within 1 km of a place the border follows the State Department (D106), by a script, for 276 places; eight beside disputed land are left to its outlines.
- Known gaps for the release notes: in the [package's README](../experiments/release-draft/README.md#known-gaps-of-the-2026-edition).

## Is it reproducible (D094, D103): shown on 2027-01-01

- [Run 5](../experiments/from-nothing/README.md#what-run-5-shows): the whole set made from nothing by somebody who did not know the edition. 25,294 places of the consumer: the same land with the same claimants for all but 26 ([each with its cause](../experiments/from-nothing/outputs/run5/land_differences.csv), counted after the edition was mended); the same answer of a state in 99.7% of the 2,354 that both have. What was wrong in the pages and in the edition (the cayes of Belize, D114) is mended.
- Before it, four [trials](../experiments/per-place-questions/README.md) on single lands. All of them show that the answers repeat, not that they are right; the check of right is the person from outside.

## Waiting for the owner

- A set for a past year. The owner asked on 2027-01-01 whether the world of about 2020 could be made, so that people who were in Nagorno-Karabakh can mark it. First look: `process/2-lists.py --day 2020-09-01` finds it in four lists, and Natural Earth 4.1.0 has its outline; the pages speak of "the day of the edition" everywhere. Not tried: who said what by that day (steps 3 and 6), the base map and the ISO list of that time. The end of 2019 would do for the owner. To be settled: how the consumer shows two years side by side. Put off on 2027-01-01 until the release of 2026 was out.
- Open questions: Q013, Q015, Q016, Q018, Q019, Q020; Q024 items 1–6 belong to [#44](https://github.com/uncovering-world/travel-regions-extraction/issues/44).

## Next step

1. Existing borders, level chosen by contents and by what travellers look up (#36, #38): two versions read blind, 56% and 49% of the regions right for both readers; the divisions of guides reach about 90% where they could be tested. The owner's test of 2027-01-02: can a visitor of one part honestly say they saw the region, or are there must-sees of another culture outside it. The sixth rule (`culture.py`) uses it with a map of languages: a part of another language stands by itself, the rest stays together; the steadiest and closest to the guides so far, not read yet. Next: [ERP in full](../experiments/travel-canon/README.md#erp-has-not-had-its-trial-yet-2027-01-02) (religion, transport, vibe from OpenStreetMap; only a small part of it was ever run), beside the sixth rule with the same measures; then real outlines of every region before the next reading. The control countries stay closed (#42).
2. The remaining common data of #35, as far as that needs them.

The session «Регионы» of Track Your Regions measures the places near borders on the released edition ([track-your-regions#3387](https://github.com/uncovering-world/track-your-regions/issues/3387)) and is the partner for everything about both sets.

After the release, small: rows of `control.csv` for the three leased lands (D105), for the next build. The package of the travel canon ([#47](https://github.com/uncovering-world/travel-regions-extraction/issues/47)) waits for the decision track-your-regions#3402.

For the next edition:

- who holds what: gaps and old figures found by a comparison with a de facto map of 2027-01-01 ([#52](https://github.com/uncovering-world/travel-regions-extraction/issues/52));
- Western Sahara west of the berm: look for the own words of the states that recognise the Sahrawi republic (Algeria first) on the land that Morocco holds; their recognition alone does not count there (D085);
- the United States and Greenland: words of a claim were found for one year, 2026; a second year would make it one ([trial-6.md](../experiments/per-place-questions/trial-6.md));
- the UNDOF zone: two readers found Israeli and Syrian forces in it and no zone at work (no place there);
- Hatay leaves by itself in 2028 if Syria does not claim it again (D113);
- the rest of the unchecked claims, those with an outline first; lower than the above, since nobody goes there.

Work that needs no decision, in this order:

1. Archive copies: 8 of the 21 missing ones were made on 2026-12-31; 13 pages are refused by the archive or by our reader (`archive_sources.py --dry-run` lists them).
2. Third states' views are done for this edition: Taiwan, Kashmir and Western Sahara by their sources; the part of Belize that Guatemala claims by a vote of 1980 (D107, made by the agent under the owner's delegation; the owner is to be told); for the other 14 territories with places no list of states was found, so their views stay unknown ([what was searched](../data/state-positions/README.md)).

Also:

1. News before the cutoff, read on 2026-12-31 at 00:40: the daily summaries of the English Wikipedia ([Portal:Current events](https://en.wikipedia.org/wiki/Portal:Current_events/December_2026)) for 20 to 30 December name no annexation, no border treaty in force, no new recognition and no land handed over. The war in Ukraine goes on (a Christmas ceasefire of a few days expired; Ukraine reports three villages retaken on 21 December), and so do the fighting in Yemen, Sudan and eastern Congo. Nothing was found on Kafia Kingi or on a further reading of the Israeli bills; the searches brought only older pages. The summary of 31 December, read on 2027-01-01 at 00:05, names nothing of the kind either (mines in the Red Sea, an air strike in Gedaref); it may still be added to.
2. After the release, additions that break no loader: special places with their shapes and holders, markers, the table from the previous release ([#48](https://github.com/uncovering-world/travel-regions-extraction/issues/48)).

## Good to know

- How precise a border must be: exact within 1 km of a place, with the source named (D106); borders inside a country and coasts are open ([track-your-regions#3387](https://github.com/uncovering-world/track-your-regions/issues/3387)); no hand work on strips that meet none of its conditions.
- UCDP's conflict data end in 2025: 2026 is unknown, not quiet.
- Known GADM defects for Stage 2: Lake Erie filed wholly under Ohio on the United States' side, Uttarakhand and Himachal Pradesh listed three times each, a Ukrainian unit named "?" (#45).
- Tools: Python with shapely and pyproj is `~/.cache/ctr-env/py314/bin/python` (3.14, installed by uv; the system went to 3.15 on 2026-12-23, and the older environments broke). Which territory every place of the consumer stands in, at full precision: `check_points.py <points.tsv> <placed.csv>`. Drawing the map takes about ten minutes and goes through `~/.cache/tyr-heavy.lock`; TYR shares the machine. Catalogue points are a read-only snapshot under `~/tyr-scratch/real-points/`; OpenStreetMap extracts come from the Syncer session, one request per planet pass.
- Long term: a release for every year from 2000 ([#30](https://github.com/uncovering-world/travel-regions-extraction/issues/30)).
