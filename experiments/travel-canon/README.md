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

## Second look, 2027-01-02: bases with real travel times, and borders people already use

Same question, better data. Travel time: the motorized friction surface of the Malaria Atlas Project (2020, minutes per metre, about 1 km). Things to do and places to sleep: the listings in the articles of the English Wikivoyage, dump of 2027-01-01 ([destinations.py](destinations.py)). Nothing here is a verdict on a method: two countries for bases, one source of contents, no reader has looked.

Measured by the pairs of destinations of the guides **other than Wikivoyage**, the same pairs in every row (Italy: Rough Guides, 124 pairs together and 1,829 apart; Thailand: Rough Guides and Lonely Planet, 89 and 450). This is weaker than the yardstick asks for: in Italy it is one guide, not two.

| | Italy: regions | together, apart | Thailand: regions | together, apart |
|---|---|---|---|---|
| Official units | 20 | 0.90, 1.00 | 77 | 0.15, 0.99 |
| Bases 3 hours apart | 12 | 0.69, 0.82 | 21 | 0.29, 0.99 |
| Bases spaced by contents, 40 days | 37 | 0.48, 0.99 | 23 | 0.25, 0.99 |
| Wikivoyage's tree, cut at 20 days | 16 | 0.92, 0.95 | 6 | 0.81, 0.88 |
| Wikivoyage's tree, cut at 40 days | 7 | 0.92, 0.85 | 5 | 0.91, 0.88 |

**Bases** ([bases.py](bases.py), #39)

- One distance does not fit two countries. Three hours swallow Florence, Milan and Naples in Italy, and cut Thailand into 21. A quarter less or more keeps between 39% and 84% of the pairs.
- Spacing by contents brings Florence, Milan and Naples back, and is no steadier where it decides (62% to 82% for a quarter of the 40 days). In Italy the smallest distance allowed, one hour, decides as much as the contents (63% and 71%).
- The land is divided by "nearest base". Such a line is nowhere a border that people know, and no better data change that.

**Borders people already use, level chosen by contents** ([tree.py](tree.py), #38; all eight working countries in two seconds)

- The program draws no line. It goes down the tree of regions and stops where the parts no longer hold a trip's worth. The result is close to other guides in Italy, Thailand and Japan (Japan at 40 days: nine regions, every pair as in the guides).
- **It follows how much has been written, not how much there is.** The United Kingdom has 1,349 destinations in this source, Nepal 71 and Tanzania 54. Nepal and Tanzania stay whole, so Everest and Zanzibar fail; the United Kingdom falls into 46 regions at 20 days, most of them counties. The days must come from something that does not depend on the language of the writers.
- **It jumps.** Where the number passes a level of the tree, a whole level appears at once: Japan has 9, 17, 37 or 47 regions at 40, 20, 15 and 10 days. Between the jumps 90% or more of the pairs are kept, at them 40% to 60%.
- It mixes levels: in Italy at 20 days three provinces of Sardinia stand beside "Southern Italy" as a whole.
- Agreement is partly built in: guides and Wikivoyage both follow the official units in Italy and Japan. Russia cannot be measured this way at all, for lack of an independent guide.

**What follows** (a proposal, to be tried): borders are taken from units that exist and have names; a program only chooses the level. ERP's part is then the measure of "a trip's worth", not the drawing. Next: a measure of contents that does not favour English, a rule for named destinations below the level (Everest, Zanzibar), and the same with official units instead of Wikivoyage's tree (#36). If regions are ever taken from Wikivoyage, its licence (CC BY-SA) has to be looked at first.

The guides' divisions were collected on 2027-01-02: 2,990 rows of destinations with the region each guide puts them in. They stay in the ignored `cache/`, since two of the guides are commercial works. A sample of 12 pages was checked against them: nothing missing. Weak spots: Tanzania has seven shared destinations, Russia only two editions of Wikivoyage.

Inputs in `cache/`, sha256: `destinations.csv` 29858353…, `guide_places.csv` fa176ebc…, `friction_it.tif` 7da368bc…, `friction_th.tif` be9194d0…; the dump `enwikivoyage-20270101-pages-articles.xml.bz2` has sha1 14bf2214….

## Third look, 2027-01-02: contents that do not favour English

The same tree of regions, but the days come from Wikidata: 10,358 sights and natural places with ten or more language links in the eight countries ([sights.py](sights.py); days as in the first look, each given to the nearest destination). Numbers in [outputs/tree_sights.json](outputs/tree_sights.json), a rough map by [draw_tree.py](draw_tree.py). A region is split if its parts that have 10 days of their own hold at least 80% of it; the others join the nearest.

| 10 days, 80% | Regions | Guides: together, apart | 7.5 / 12.5 days: regions, pairs kept |
|---|---|---|---|
| Italy | 21 | 0.87, 0.98 | 30, 83% / 20, 86% |
| Thailand | 5 | 0.91, 0.88 | 5, 100% / 4, 87% |
| Japan | 9 | 1.00, 1.00 | 11, 97% / 9, 100% |
| Nepal | 4 | 0.87, 0.72 | 5, 87% / 1, 26% |
| Tanzania | 1 | 1.00, 0.00 (six pairs) | 5, 20% / 1, 100% |
| Russia | 44 | no independent guide | 60, 57% / 36, 92% |
| United Kingdom | 27 | 0.73, 0.97 | 37, 72% / 24, 98% |
| Indonesia | 10 | 0.64, 1.00 | 10, 100% / 10, 100% |

The 10 days were picked after seeing these eight countries, so the table is no proof. The control countries have not been looked at.

- **One number now gives most countries regions a traveller would recognise**, where Wikivoyage's own listings gave Nepal 1 and the United Kingdom 46 to 72.
- Named cases that come out: Tuscany, Sicily, Hokkaido, Bali, Kaliningrad; the Highlands (as several regions) apart from Edinburgh and Glasgow; Khumbu with Everest apart from Kathmandu. **One fails: Zanzibar**, since Tanzania stays whole.
- The 80% hardly matters between 60% and 80%, except in Japan (13 or 9 regions) and Russia (49 or 44). Without it ("one number" in the output: the weakest part always joins its nearest sibling) Tanzania and the United Kingdom come out well, but Sicily and Tuscany fall into bundles of provinces that nobody has a name for.
- **Steadiness is not reached**: 90% for a quarter holds in Japan and Indonesia only.
- Joined parts keep the name of the stronger one and hide the other: Calabria and Basilicata lie in "Apulia", the Marche in "Umbria", the eastern lowlands of Nepal in "Kathmandu Valley". Such a region needs another name, or the part must stay by itself.
- Towns beside famous nature become regions of their own (Courmayeur, Ben Nevis).
- Crimea and the Kuril Islands stand in the source's tree of Russia. In a real build the political territory set comes first (R041), and the tree is cut to it.

**Next**: a reason for land that stands apart to be a region below 10 days (Zanzibar, and Calabria beside Apulia), a rule against a single town, then the map from real small areas, and the yardstick as a whole. Only after that the control countries.

`cache/sights.csv`: Wikidata, 2027-01-02, sha256 35f84354…; the number of items was compared with a separate count for all countries but the United Kingdom, and agreed.

## Fourth look, 2027-01-02: the typical part decides

The third look lost names (Calabria in "Apulia") and Zanzibar, and made regions of mountain villages. The rule was changed ([typical.py](typical.py), numbers in `outputs/typical_*.json`):

1. A part of the tree counts if it has 3 days of its own.
2. A region is split if its typical part has 12 days. Typical is the geometric mean: with the plain mean one rich city decides for all its neighbours, and with the median a part more or less does.
3. Every part that counts then stands by itself, however small; only what has less than 3 days joins the nearest.
4. A town directly under a region is a part only if what people built in it makes 12 days, so London and Rome, but not Courmayeur.
5. If a region is not split, a part that counts and shares no land with another is taken out all the same.
6. A destination whose point is more than 20 km from Wikidata's ([points.py](points.py)) is not used for placing sights. 56 are; one village had the point of Rome and took its monuments.

| | Regions | Guides: together, apart | 9 / 15 days: regions, pairs kept |
|---|---|---|---|
| Italy | 33 | 0.74, 1.00 | 33, 100% / 21, 69% |
| Thailand | 5 | 0.91, 0.88 | 5, 100% / 5, 100% |
| Japan | 9 | 1.00, 1.00 | 18, 87% / 9, 100% |
| Nepal | 7 | 0.86, 0.97 | 7, 100% / 1, 15% |
| Tanzania | 2 | 1.00, 1.00 (six pairs) | 6, 20% / 2, 100% |
| Russia | 47 | no independent guide | 51, 94% / 42, 96% |
| United Kingdom | 30 | 0.73, 0.97 | 35, 79% / 28, 99% |
| Indonesia | 15 | 0.62, 1.00 | 15, 100% / 15, 100% |

- **Every named case of the working countries comes out**, Zanzibar and Hokkaido among them. The low "together" in Italy, the United Kingdom and Indonesia means finer regions than the guides' (Flores and Lombok are apart here).
- The 3 days hardly matter: a quarter more or less keeps 96% or more. The 12 days hold in four of the eight countries (Thailand, Russia, Indonesia, and Japan nearly); in the others the country stands close to a jump. The yardstick's 90% is not reached.
- The 12 days and the rules were chosen with these countries in view. Only the control countries can show that they hold elsewhere.
- Doubtful by eye: the provinces of Veneto and Lombardy stand alone beside whole Tuscany; Rome apart from four pieces of Lazio; Tanzania's mainland is one region; "Central Russia" has Moscow and 150 days in one.

**Next**: two readers who do not know the method mark every region (yardstick, 6). A bad division of Italy, made from random towns, lies among the maps, to see whether they read.

`cache/points.csv`: Wikidata, 2027-01-02, sha256 66de2570…; `cache/sights.csv` now has a column for built or natural, sha256 731af4f9….

## Two readers, 2027-01-02

Two readers (Sonnet, medium effort) marked every region of the fourth look by a picture and a list, without knowing the method: [reader1.csv](outputs/readings/reader1.csv), [reader2.csv](outputs/readings/reader2.csv). Both are the same model and opened no web page, so their agreement is not two independent witnesses, and nothing they say is a source for a fact.

| | Regions | Both right | Both wrong | Otherwise |
|---|---|---|---|---|
| Thailand | 5 | 3 | 0 | 2 |
| Japan | 9 | 6 | 1 | 2 |
| United Kingdom | 30 | 18 | 7 | 5 |
| Italy | 33 | 20 | 11 | 2 |
| Russia | 47 | 26 | 8 | 13 |
| Indonesia | 15 | 8 | 1 | 6 |
| Nepal | 7 | 2 | 4 | 1 |
| Tanzania | 2 | 0 | 2 | 0 |
| *Italy from random towns* | 20 | 0 | 20 | 0 |

83 of 148 regions are right for both, 56%. The pass mark is nine of ten: **the method does not pass**. The bad division was refused whole, so the readers did read.

What is wrong, by cause:

- **Too large**: Chubu, South East England, the West Country, Central Russia, the Volga, Western Siberia, mainland Tanzania. Statistical or official blocks whose parts people name. Days do not tell them from good large regions: Tuscany has 68 and Kansai 76, the West Country 76 and Chubu 81.
- **Official scraps**: Italian provinces (Frosinone, Padua, Vicenza, Varese) that nobody names as the aim of a trip.
- **Names of remainders**: "Inner Hebrides" without Mull and Skye, "Nusa Tenggara" without Lombok and Flores, "Metropolitan Naples" with Molise, "Leningrad Oblast" for Saint Petersburg. A joined part must leave its name in the region's.
- **The rough map**: Zanzibar with a strip of the mainland, pieces of Viterbo and of the Middle Hills. The nearest destination is not a border; the real small areas of each region are needed.

**Next**: the first two have one cause. The tree does not know which of its levels people speak of. To be tried: how often travellers look a region up, against how often they look up its parts (page views of Wikivoyage in all languages). Popularity may decide a level (yardstick, second question); the named cases stay as they are.

## Fifth look, 2027-01-02: the level travellers speak of

What the readers refused had one cause: the tree does not know which of its levels people mean. Page views tell it. Readers of the English Wikivoyage in November 2026 opened Tuscany five times as often as any of its provinces, but Cornwall 2.6 times as often as the West Country, Phuket 2.8 times as often as Southern Thailand and the Altai Krai 2.6 times as often as Western Siberia.

The rule ([spoken.py](spoken.py), numbers in [outputs/spoken.json](outputs/spoken.json)):

1. A country is split if its typical part has 12 days (fourth look) or by rule 2.
2. Below the country a region is split if one of its parts is looked up at least half as often as the whole, or if it has more than 150 days.
3. A part stands by itself if it is looked up half as often as the whole, or has 12 days, or has 3 days and is looked up a quarter as often (the last is not asked of the parts of a country). The others join the nearest, and the region carries all their names.
4. A town directly under a region: as in the fourth look.

| | Regions | Guides: together, apart | Moves of a quarter that keep 90% | The worst |
|---|---|---|---|---|
| Italy | 28 | 0.74, 1.00 | 9 of 10 | half 0.625: 76% |
| Thailand | 8 | 0.61, 0.98 | 8 of 10 | some 0.3125: 75% |
| Japan | 13 | 0.90, 1.00 | 6 of 10 | half 0.375: 78% |
| Nepal | 7 | 0.86, 0.97 | 8 of 10 | typical 15: 15% |
| Tanzania | 6 | 1.00, 1.00 | 10 of 10 | half 0.375: 100% |
| Russia | 69 | no independent guide | 9 of 10 | typical 9: 84% |
| United Kingdom | 47 | 0.69, 0.96 | 9 of 10 | half 0.375: 89% |
| Indonesia | 11 | 0.97, 1.00 | 9 of 10 | half 0.375: 39% |

- Every named case comes out, the Highlands now as one region.
- It is much steadier than the rules before. What still moves most is the half: 0.375 takes Java and parts of Japan to pieces, and 0.625 joins parts of Italy.
- Five numbers now, where the fourth look had two, and all were chosen with these countries in view. **No more tuning on them**: the rule goes to two new readers as it is.
- Seen and left: many small English counties; Chubu whole; Nepal as before, since its middle level is hardly looked up at all; views are of one language and one month.

`cache/views_en.csv`: Wikimedia, `pageviews-202611-user.bz2`, lines of `en.wikivoyage`, all devices, sha256 528e238e….

## Readers of the fifth look, and of the guides, 2027-01-02

Same readers' task, two new readers each time (Sonnet, medium effort, no web page opened); the files are `reader3` to `reader6` in [outputs/readings](outputs/readings).

**The fifth look is not better.** Right for both readers:

| | Fourth look | Fifth look |
|---|---|---|
| Italy | 20 of 33 | 22 of 28 |
| Thailand | 3 of 5 | 4 of 8 |
| Japan | 6 of 9 | 7 of 13 |
| Nepal | 2 of 7 | 3 of 7 |
| Tanzania | 0 of 2 | 3 of 6 |
| Russia | 26 of 47 | 25 of 69 |
| United Kingdom | 18 of 30 | 24 of 47 |
| Indonesia | 8 of 15 | 4 of 11 |
| **All** | **83 of 148, 56%** | **92 of 189, 49%** |
| weighed by days | 55% | 53% |

The pairs of readers differ, so a few points mean nothing; the hoped-for gain would have been larger than that. The commonest fault now is "wrong parts together" (45 of 97 remarks): a remainder given to its nearest neighbour is nearly always read as a mistake (Yakutia with Magadan, Yokohama with Nikko, Krabi with Pattani). Next come single official units that nobody travels for (Tambov, Lipetsk, Mordovia).

**Can nine of ten be reached at all?** To see it, two readers were given the divisions of published guides in the same form: Rough Guides, Lonely Planet and japan-guide for six countries.

- Thailand and Japan, where the guide lists enough places for the rough map to come out: 13 of 15 right for both, and no region wrong for both.
- Italy: 10 of 16, and all four refusals are faults of our map, which cut Sardinia into three.
- United Kingdom, Nepal, Indonesia: no answer. The guides list so few places that our map put Northern Ireland into Argyll and southern Sumatra into Java. The readers refused our map, not the guides. This part of the test was badly made.

So about nine of ten is within reach of a good division, and the pass mark stays. The division from random towns was refused whole by all six readers.

**What follows**

1. No remainder goes to the nearest neighbour. Either a region is split into parts that cover it, or it stays whole.
2. The map must come from the real small areas of every region before anybody reads it again. The rough one costs verdicts in every round.
3. How fine the regions should be was asked by an example: does a week on Phuket alone tick Phuket or the whole south of Thailand? See the next section.

## The owner's test, 2027-01-02

The owner named no size but a test: it depends on what the person saw, and on whether they can honestly say that they saw the south of Thailand, or whether there are other must-sees outside Phuket that one needs to understand the real local culture.

Our reading of it, to be tried and not yet a rule: a region is too large if somebody who saw one part of it well has missed must-sees **of another culture** in the rest; more of the same elsewhere does not make it too large.

In the data of this experiment:

- Southern Thailand: Phuket holds 10% of what there is to do. Outside it stand, among others, Wat Phra Mahathat and the mosques Krue Sae and Talo Mano. A week on Phuket is not the south.
- Tuscany: Florence holds 42%. The best-known buildings of Siena, Pisa, Lucca and Arezzo are cathedrals, squares and palaces, as in Florence. By the test, much more of the same.

So neither days nor page views are the measure that is missing, but a difference of culture between parts. ERP has such a measure in its specification, and no version here has used it yet. To be found: open data on language and religion by area, and whether they separate the cases that readers agreed on.

## Sixth look, 2027-01-02: another culture stands by itself, the rest stays together

The owner's test, tried with the one side of culture for which an open map of the world was found: language. Source: the Glottography project's digitisation of Asher & Moseley's *Atlas of the World's Languages* (2007), CC BY 4.0 by its README; families by Glottolog. Whether the publisher of the atlas agreed to that licence was not checked and has to be before anything is released. GeoEPR and GREG were looked at and dropped: both put Malays on most of Phuket.

What it says of the cases so far: no difference inside Tuscany, Sicily, Hokkaido or Central Russia; a large one for the Altai Republic (0.71), Khakassia (0.69), Chuvashia (0.90), Udmurtia (0.79), Lampung on Sumatra (0.44).

The rule ([culture.py](culture.py), numbers in [outputs/culture.json](outputs/culture.json)):

1. A country is split into its parts of 3 days if the typical one has 12; so is a region of more than 150 days.
2. In any other region a part of 3 days stands by itself if its languages differ from all the rest by 0.3 or more, or if it shares no land with another part and is looked up at least half as often as the whole. **Everything else stays one region under its own name.**
3. Only parts under 3 days in a split by rule 1 join the nearest.

| | Regions | Guides: together, apart | Moves of a quarter that keep 90% | The worst |
|---|---|---|---|---|
| Italy | 20 | 0.95, 0.96 | 9 of 10 | cap 112.5: 86% |
| Thailand | 5 | 0.91, 0.88 | 9 of 10 | other 0.225: 63% |
| Japan | 9 | 1.00, 1.00 | 10 of 10 | other 0.225: 100% |
| Nepal | 7 | 0.86, 0.97 | 9 of 10 | typical 15: 37% |
| Tanzania | 5 | 1.00, 1.00 | 7 of 10 | other 0.375: 31% |
| Russia | 57 | no independent guide | 9 of 10 | cap 187.5: 64% |
| United Kingdom | 20 | 0.81, 0.95 | 10 of 10 | floor 2.25: 98% |
| Indonesia | 16 | 0.96, 1.00 | 10 of 10 | floor 2.25: 99% |

- **The steadiest so far**: 73 of 80 moves keep 90%. The closest to the guides in Italy, Japan and Indonesia.
- Every named case comes out, Zanzibar by the water and its name.
- Hardly any remainders are joined: the commonest fault of the fifth look is gone by construction.
- **Not read by anybody yet.** Regions that readers refused before are back or still there: the West Country, Chubu, South East England, Wales, the Volga. By the owner's test some of them may be right, since language shows no other culture in them; the readers were asked another question.
- Weak: the 150 days cut Lazio into scraps because Rome is rich; the Malay south of Thailand stays with Phuket (0.23), since Wikivoyage's part there is mixed; mainland Tanzania keeps a remainder called "Tanzania"; language does not see religion, dialect or history (Venice and Verona, Wales and England are alike to it).
- Five numbers, chosen with these countries in view.
- Mended the same evening: four Malay and Javanese languages of the map have no code and counted as related to nothing, their own family included; they now have the code of the family or language they belong to (`CODE` in culture.py). The table is after the mending; only Indonesia changed.

**Next**: real outlines of the regions, then readers with the owner's question: has somebody who saw the best of one part missed must-sees of another culture in the rest?

`cache/asher_traditional.geojson` (sha256 161a6fcb…) and `cache/glottolog_languoid.csv` (59ef4356…): read on 2027-01-02.

## ERP has not had its trial yet (2027-01-02)

The owner asked whether ERP is being tuned here. It is not. The first two looks ran a small part of it, and the later rules are another method that borrowed from it:

| In the specification of ERP | Tried |
|---|---|
| days of a trip, from sights by rank | yes, in ERP and in the later rules |
| travel time | by land over the friction surface, in "bases first" only; no ferries, no public transport, no hubs |
| language | in the sixth rule, not in ERP |
| religion, script, ethnic groups | no |
| vibe: food, nightlife, beaches, views, facilities | no |
| diversity, pull of famous places | no |
| many passes and the stability of borders | no |

So "ERP as written takes famous places apart" stands, since that is its upper limit of days. "The program draws lines nobody knows" was seen without culture, hubs and ferries, and is not shown for the whole method. The specification itself says that at the Thai-Malay border religion matters more than language; that is where the sixth rule fails.

The program is written: [erp.py](erp.py), which says at its top where it departs from the text and why, and [osm_points.py](osm_points.py), which reads the data. It runs to the end without the data of OpenStreetMap; that run says nothing yet, since religion, vibe, hubs and ferries are empty in it, and its numbers are not kept.

**Plan**

1. Data for all parts: OpenStreetMap, one pass over the planet. Places of worship carry their religion, and their shares by area give religion below the country by one method for the world; restaurants, bars, beaches, viewpoints and hotels give the vibe; stations, airports and ferries the transport. Counting buildings is not counting believers: to be checked against known cases first.
2. ERP as specified with all of it, for Italy and Thailand.
3. The sixth rule with ERP's measures in place of language alone: borders and names from what exists, ERP's measures decide what is split.
4. Both by the same yardstick and the same readers.

## Status

Running. The sixth rule leads: steadiest and closest to the guides, not read yet. The fourth and fifth were read and do not pass (56%, 49%). The control countries are closed.
