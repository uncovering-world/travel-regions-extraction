# The search for the way to build the travel canon

**Experiment, not the canon.** Issue: [#28](https://github.com/uncovering-world/travel-regions-extraction/issues/28). Every method runs on the same countries and the same data and is measured by the same [yardstick](yardstick.md), written before the first run.

## Question

By which rules can the world be divided into regions of the size people travel to and tick, so that anybody who follows them gets the same regions and a traveller finds them right? [Nobody we know of has such rules](../../docs/research/2027-01-02-how-others-divide-the-world.md).

Assumed: the released political territory set ([political-territory-set-2026](https://github.com/uncovering-world/travel-regions-extraction/releases/tag/political-territory-set-2026)) and its base units. Stage 2 only refines Stage 1 (R041). Nothing here is adopted.

## What would change our mind

Written on 2027-01-02, before the first run.

1. **Official divisions alone pass the yardstick** in most working countries: then the cleverer methods have to earn their cost, and the canon can be a level per country with a few rules.
2. **ERP divides regions people know (Tuscany) or swallows empty land into whatever is next to it**, and neither a lower limit nor choosing the bases first mends it: then computing regions from small areas is no method for the whole world, and at most a check on the borders of another.
3. **A method is right in the working countries and wrong in the control countries**: it was tuned, and it is out.
4. **A small change of a parameter moves many places to another region** (below 90% of the pairs of places unchanged for a change of a quarter): its borders are accidents of the parameter.
5. **No method passes**: a second round, as #42 says.

## Order

1. A simple first version of two methods on two countries, Italy and Thailand: official divisions ([#36](https://github.com/uncovering-world/travel-regions-extraction/issues/36)) and ERP ([#39](https://github.com/uncovering-world/travel-regions-extraction/issues/39)). It shows whether the data and the yardstick work.
2. The data and the bench for all working countries ([#35](https://github.com/uncovering-world/travel-regions-extraction/issues/35)), then the other methods.
3. The control countries, once, at the comparison ([#42](https://github.com/uncovering-world/travel-regions-extraction/issues/42)).

## First look, 2027-01-02: ERP on Italy and Thailand with crude data

[first_look.py](first_look.py), numbers in [outputs/first_look.json](outputs/first_look.json). It asks only whether the idea is sound before its full data are collected. Communes and districts of GADM, 2,483 and 232 sights from Wikidata, and the straight line for travel time: no mountains, no water, no culture, no gravity, no variety. No method is judged by it.

| | Official units | ERP as written, a trip of 7 days | Lower limit only, 3 days | Bases first, 2 hours apart |
|---|---|---|---|---|
| Italy, regions | 20 | 93 | 113 | 36 |
| of these, a single commune | 0 | 16 | 6 | 1 |
| Thailand, regions | 77 | 23 | 14 | 6 |

- **ERP as written takes famous places apart.** Rome (171 days of things to do), Venice, Florence, Milan and Naples hold more than a trip in one commune, so they can join nothing: each is a region of one town, and Tuscany without Florence falls into pieces. This is point 2 of "what would change our mind". The upper limit is the cause, and it does not go away with better data, since better data add sights.
- **A lower limit alone** leaves no scraps, but where there is much to see it divides more finely still.
- **Bases first looks most like regions.** Florence's holds most of Tuscany and little else (0.56 of the two together). In Thailand six regions come out: the north, the northeast, the central plain, Bangkok with both coasts of the upper gulf, and the two coasts of the south. That is close to how guides speak of the country, and nobody told the program.
- **Its faults are as plain.** Sicily is cut into four, one of them across the strait to Calabria. The number of bases follows from "2 hours apart", and in Italy a quarter more or less gives 51 or 25 regions, with half of the pairs kept. In Thailand the same change moves nothing, but the amount of things to do does: a quarter more needed leaves four regions.
- Steadiness is counted over the pairs of areas that are together in either result; pairs that are apart in both are most of all pairs and would hide every change.

What follows: the variant "bases first" goes on in #39, with real travel times, water as a border, and a rule for how far apart bases stand that does not rest on one number. The written version is kept for the comparison on the bench.

Wikidata was read on 2027-01-02 (`wd_it.csv` sha256 34467c14…, `wd_th.csv` 0016fab5…, `class_kinds.json` f71f76ae…, in the ignored `cache/`).

## Status

Running. Official divisions and ERP have had a first look; nothing was measured by the yardstick yet.
