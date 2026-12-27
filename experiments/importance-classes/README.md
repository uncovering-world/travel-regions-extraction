# Does it matter which places two runs disagree on?

## Question

The owner noted on 2026-12-27: divide the places by how much it matters that two runs agree; the most important must agree, for the less important (little is known about them, for instance) a difference counts less. Assumes nothing adopted; the condition of 95% (D094) stands until the owner changes it.

1. Can the importance of a place be told by a sign that is seen before anybody answers a question about it, and that does not depend on the answers?
2. How do the differences of runs 1 to 3 and of round 9 spread over such classes?

Related: D094, D099, [from-nothing](../from-nothing/README.md), [rule-agreement](../rule-agreement/README.md), issue [#31](https://github.com/uncovering-world/travel-regions-extraction/issues/31).

## The classes, fixed before the count

Written down on 2026-12-27 after seeing the figures of residents and languages for each place, and before counting any agreement by class.

| Class | A place is in it if | What a mistake does to a traveller |
|---|---|---|
| 1, large or widely known | at least 100,000 residents, **or** an article in at least 50 language editions of Wikipedia | very many see it: the count of visited places changes for them, or a well-known dispute is missing from the map |
| 2, small but known | not 1, and at least 1,000 residents, or articles in at least 20 languages | those who went there on purpose see it |
| 3, tiny or hardly known | everything else | almost nobody sees it |

- Residents: the newest figure in Wikidata (P1082). Languages: Wikipedia editions with an article about this land (Wikidata sitelinks).
- The article must be about the land itself or about the authority on it, not about a river, a border or a dispute beside it; if there are several, the one with the most languages counts. No article: 0 languages.
- Unknown residents never lower a class: then the languages decide alone. If a place is a part of a named unit (the Russian-held part of an oblast), the unit's figures count.
- "Little information" (D099) is no class: it is a result of the search, so it cannot tell beforehand what matters.

## What would change our mind

- If the classes come out differently for many places when the thresholds are halved or doubled, the sign is too weak to carry a condition.
- If class 1 has fewer than about 60 places, a share of 95% cannot be shown for it in one run.
- If the differences lie in class 1 as often as elsewhere, the division does not help.

## Method

`inputs/places.csv` holds the figures for our 95 territories without an ISO 3166-1 entry and for every other place on which a run differed or which round 9 used; read from Wikidata on 2026-12-27, tied to the places by hand. `python3 experiments/importance-classes/run.py` counts and writes `outputs/`. Territories with an ISO entry are not counted: they come from a fixed list. No new run was made.

## Result

The share of our territories that the run has, and of its territories that we have, by class:

| Class | Our edition | Run 1 | Run 2 | Run 3 |
|---|---|---|---|---|
| 1, large or widely known | 67 | 91%, 72% | 93%, 83% | **91% (61 of 67), 94% (61 of 65)** |
| 2, small but known | 18 | 80%, 48% | 79%, 65% | 73% (16 of 22), 84% (16 of 19) |
| 3, tiny or hardly known | 10 | 80%, 44% | 67%, 67% | 10 of 10, 48% (10 of 21) |

(Run 3 was compared with the edition of that morning, before D099 took four places out.) Round 9, two whole teams: 11 of 11 in class 1, 5 of 5 in class 2, 11 of 12 in class 3 (Bhasan Char).

- **The differences are not spread evenly.** Of all territories in one of the two lists, run 3 and our edition differ on 14% in class 1, 36% in class 2 and 52% in class 3.
- **Class 1 is near the bar and under it.** Ten differences in run 3: Labuan, Kosrae, the Red Sea State, Daşoguz, the east of Somaliland and Ivangorod on our side; Balochistan, Khartoum, Niamey, and Kinmen with Matsu and Penghu on its side. Only two of them are about whose land a place of ours is (32 of 34 of those agree). Seven of the ten are entry rules, and six arose in step 2, finding the places.
- **Too few for a share:** class 3 in our edition (10), class 2 (18: one place is 5 to 6 points), every class in round 9.

### Against what was written beforehand

- *Do places change their class when the thresholds are halved or doubled?* Yes, 104 of 221 do. The sign is weak for a single place. The result for class 1 hardly moves: run 3 gives 86% and 93% halved, 93% and 93% doubled.
- *Has class 1 at least 60 places?* Yes, 67.
- *Do the differences lie in class 1 as often as elsewhere?* No.

## What others do

| Source | What it says |
|---|---|
| ICH E6(R3), rules for clinical trials ([PDF](https://database.ich.org/sites/default/files/ICH_E6%28R3%29_Step4_FinalGuideline_2025_0106.pdf)), 6.2 and 4.2.1 | "Factors critical to the quality of the trial should be identified prospectively"; "the extent of data verification should take the criticality of the data into account" |
| US rules for sampling plans, [7 CFR 43.106](https://www.law.cornell.edu/cfr/text/7/43.106) | "Major defects would generally require lower AQL's than those for minor defects" (AQL: the share of defects that is still accepted) |
| [iSixSigma on AQL](https://www.isixsigma.com/dictionary/acceptable-quality-level-aql/) (summary of a search, page not read) | customary: 0% for critical defects, 2.5% for major, 4% for minor ones |
| Cohen 1968, weighted kappa ([abstract](https://pubmed.ncbi.nlm.nih.gov/19673146)) (summary of a search, article not read) | disagreements may be weighted by how serious they are; the weights must be set before the data are collected. A criticism named by Warrens: the weights are arbitrary |
| ICOW, a data set of territorial claims ([manual](https://paulhensel.org/Data/icowman.pdf), [coding rules](https://paulhensel.org/Data/terrcode.pdf)) | every claim gets an index of salience from 0 to 12, with low, moderate and high; population is one of its parts: none, limited, or "one or more cities of 100,000+ population" |
| Travelers' Century Club ([rules](https://travelerscenturyclub.org/countries-and-territories/territory-status/)) | some kinds of territory count only if "their population exceeds 100,000"; disputed areas count without a size; an area without residents does not, except in Antarctica |
| Natural Earth ([policy](https://www.naturalearthdata.com/about/disputed-boundaries-policy/)) | some polities are states in the main layer, "several of the geographically small and politically isolated polities" stand in auxiliary downloads |

So both halves have a precedent: a stricter bar for what matters more, and ranking places by importance. I found nobody who publishes agreement between runs by class for a list like ours.

## What speaks against it

- **The travellers this is for value the small places too.** Class 3 must mean "we are less sure", not "it does not matter".
- **The line between the classes is arbitrary,** and I knew the differences when I drew it. It can be trusted only for a run that starts after it is fixed.
- **The sign has its own errors.** Wikidata gives the village of Karki 154,986 residents and Al-Fashaga those of a whole state; both land one class too high. Languages of Wikipedia favour what editors write about. A new place that nobody has written about falls into class 3 although it may matter.
- **A softer bar for some is a way to pass.** It would not have helped run 3: classes 1 and 2 fail the bars below.

## Proposal (not adopted; the owner decides)

| Class | Condition |
|---|---|
| 1 | At least 95% both ways, as now: at most 3 places of about 65 each way. **And none left open:** the cause of every difference is found and mended, and two fresh readers and a third come to the same result there and at the places with the same cause. One mistake does not throw the run away, but the release waits for it. |
| 2 | At least 80% both ways: at most 4 of about 20. The cause of every difference is looked at; the same words may not cause two. |
| 3 | No share, too few places. A place on which the teams differ makes no territory; it stays among the special places with the mark "not settled". |

Safeguards: the class is given by a script right after step 2, from figures saved with their day, before anybody answers a question; no figure, or a doubt between two classes, means the stricter one; the thresholds are fixed before the run and not touched after it; a place never changes its class because of a difference; the share for the whole list is published beside the classes.

80% is a choice, not a finding: with about 20 places 95% would allow a single difference.

**For the trial of step 2:** a mistake of class 1 there is mostly a large unit with an entry rule that was overlooked. So not simply half of the countries: all those that had an entry-rule place of class 1 or 2 in any list so far, and as many others drawn blindly, so that new places can still be found; the result counted by class.

## Second version, 2026-12-27: the owner's signs

The owner is for the division, but wants no number picked at will, and another measure of importance: not residents and not the share of the audience (that would favour Europe), but how many places to go to lie there, whether different cultures care, and how serious the conflict and the claim are.

**Written down after seeing the signs of each place (`inputs/signs.csv`) and before counting agreement by them.**

| Sign | Taken from | Why |
|---|---|---|
| Places to go | points of TYR's catalogue inside the outline (25,274 on 2026-12-27; only the counts are published) | something a traveller does lies there |
| Guides | in how many of ten cultural areas a language has a Wikivoyage article | people of different cultures go there; every area has one voice, however many readers or languages it has |
| Known | in how many of the ten areas a language has a Wikipedia article | the same for being known at all |
| Fighting | the last year of an armed conflict over the land in UCDP/PRIO 26.1 | a serious dispute; that a state claims the land at all is a sign too weak to rank by |

The ten areas and their languages: `AREAS` in `run2.py`.

- **Class 1:** in the top group by places to go or by guides, or fighting in the last ten years (the span that the rules use for acts, D071).
- **Class 3:** in the bottom group by places to go, by guides and by being known, and no fighting in the last ten years.
- **Class 2:** everything else.
- **The groups are not picked:** each sign is cut into three where the values themselves have their gaps (Fisher–Jenks natural breaks, on the logarithm for the points). How firm the cuts are is tested by drawing the places again 300 times.
- **The share that must agree is not picked either.** From the causes of the differences of run 3: those that lie in thin or contradicting sources cannot be mended by rules. The bar for a class is the number of differences that such causes alone would stay under in 95 of 100 runs; everything above it is something that we can mend, so it has to be mended.

What would change our mind: if the differences do not become rarer from class 3 to class 1; if a class changes for more than about a tenth of the places when the places are drawn again; if one sign alone does the work.

### Result of the second version

The cuts that the data give: **places to go** 0 / 1 to 5 / 6 and more points; **guides** in 0 or 1 / 2 to 4 / 5 and more of the ten areas; **known** in 0 to 2 / 3 to 7 / 8 and more. Our 95 territories: 39 in class 1, 53 in class 2, 3 in class 3 (`outputs/classes2.csv`).

| Class | Run 1 | Run 2 | Run 3 | Round 9, teams |
|---|---|---|---|---|
| 1, much to go to, or fighting | 94%, 65% | 92%, 79% | **97% (38 of 39), 86% (38 of 44)** | 9 of 9 |
| 2, in between | 83%, 67% | 87%, 77% | 81% (46 of 57), 88% (46 of 52) | 16 of 17 |
| 3, hardly known to anybody | 2 of 3, 2 of 10 | 0 of 2, 0 of 1 | 3 of 3, 3 of 9 | 2 of 2 |

(First figure: our territories that the run has; second: its territories that we have.) Of all places in one of the two lists, run 3 and our edition agree on 84%, 73% and 33%.

**The bars that the data give**, on the share of all places in one of the two lists:

| Class | Differences of run 3 | of them from thin sources | Allowed | Share that must agree |
|---|---|---|---|---|
| 1 | 7 of 45 | 1 (Balochistan) | 3 | 93% |
| 2 | 17 of 63 | 3 (Coco Islands, Bhasan Char, Sokh) | 6 | 90% |
| 3 | 6 of 9 | 1 (Mbanie) | too few places for a bar | – |

"95% both ways", the condition of D094 as we have counted it, is about 90.5% on this measure. So **the data give no ground for a lower bar in class 2** (the 80% of the first version is withdrawn), and a slightly higher one in class 1.

Against what was written beforehand:

- *Do the differences become rarer from class 3 to class 1?* Yes.
- *Does a class change for more than a tenth of the places when they are drawn again?* No, for 3.6%. Sixteen places are unsteady, among them Hatay, Sikkim, Iraqi Kurdistan and Chumar.
- *Does one sign do the work?* No; without any single one the order of the classes stays.

Weak points:

- **The bars rest on five differences,** one, three and one, and I judged alone which causes are thin sources. With so few cases the unavoidable share could be as high as 10% and 12%. The figures have to be counted again after the trial of step 2 and fixed before run 4.
- **TYR's catalogue holds mostly monuments today.** The Galápagos and Phu Quoc have no point in it; the guides make up for that only in part. The count is worth repeating as the catalogue grows.
- **Wikidata splits some places over several items.** Zanzibar stands in class 2 because its guides are tied to two items. Guides were therefore looked up by the exact English title as well (`guide_from`); before that Asmara and Guernsey were in class 2 too, and the bars came out at 93% and 91%. A first attempt through a table of TYR that ties an article to every place it mentions was wrong (Jeju got the guides of South Korea) and was undone.
- **The outline for counting points is known only after step 5.** Before that a run has only the point of `places.csv`; the outlines of the last edition, or the unit that is named, have to do.

## Second proposal (not adopted; the owner decides)

| Class | Condition |
|---|---|
| 1 | at least 93% of all places in one of the two lists agree, and no difference is left open at the release |
| 2 | at least 90%; every difference that does not come from thin sources is mended, the others get the mark "not settled" |
| 3 | no share; a difference gets the mark "not settled" and makes no territory |

The safeguards of the first proposal stay: a script gives the class before anybody answers a question, a doubt means the stricter class, cuts and bars are fixed before the run, and the share for the whole list is published too.

## Third version, 2026-12-27: places that guides name

The owner pointed to TYR's expectation lists and gold guides: `db/catalogue-coverage/expectations/`, for each surveyed region the things that several independent guides send a traveller to, filed under 85 kinds, of which the catalogue holds 12. So far 37 regions of the world are surveyed, and of our places only Zanzibar and Sanya (Hainan) are among them. They cannot rank our places, but they can say **which cheap sign comes closest to what a traveller expects**.

The new candidate: things that a Wikivoyage guide in any of 27 languages names, of whatever kind, and that lie inside the outline (TYR's table of Wikivoyage articles, 288,808 Wikidata items; 250,935 of them have coordinates in Wikidata, read 2026-12-27 through QLever).

| Over the 37 surveyed regions | Rank correlation with the number of expected things (95% interval) | Expected places (3,865 with a Wikidata item) that it holds |
|---|---|---|
| TYR's catalogue | 0.76 (0.53 to 0.90) | 982, 25% |
| things that guides name | 0.78 (0.57 to 0.92) | 2,597, 67% |

The counts are in `inputs/surveyed_regions.csv` (things within the reach of each region; TYR's lists as of 2026-12-27). Both follow the lists about equally well; the second holds far more of what is expected, and is not empty for the Galápagos (20) or Zanzibar (50). It is not independent: Wikivoyage is one of the sources of every list, which flatters it.

**Written down before counting agreement by it.** The third version is the second one with two signs replaced: *places to go* is the number of things named by guides inside the outline (`named_places` in `inputs/guide_places.csv`), and *guides* is in how many of the ten areas a language names at least one of them (`naming_areas`; no guide has to be found by its title any more). Being known, fighting, the way of cutting and the bars stay as they were.

### Result of the third version

Cuts from the data: **places to go** 0 or 1 / 2 to 15 / 16 and more; **guides** in 0 to 2 / 3 to 6 / 7 and more areas; **known** as before. Our 95 territories: 50 in class 1, 42 in class 2, 3 in class 3 (`outputs/classes3.csv`). A place changes its class in 3.2% of the draws.

| Class | Run 1 | Run 2 | Run 3 | Round 9, teams | Differences of run 3, of them from thin sources | Must agree |
|---|---|---|---|---|---|---|
| 1 | 93%, 69% | 92%, 83% | **96% (48 of 50), 89% (48 of 54)** | 8 of 8 | 8 of 56, 1 | 95% |
| 2 | 81%, 60% | 86%, 71% | 78% (36 of 46), 86% (36 of 42) | 17 of 18 | 16 of 52, 3 | 88% |
| 3 | 2 of 3, 2 of 9 | 0 of 2, 0 of 1 | 3 of 3, 3 of 9 | 2 of 2 | 6 of 9, 1 | – |

The order of the classes stays, and stays without any single sign. The bars move by two points against the second version (93% and 90%), which is how firm they are.

### Why run 3 differs on 8 of the 56 important places

| Place | In which list | Why |
|---|---|---|
| Red Sea State; Khartoum (Sudan) | ours; the run's | one question counted twice: permits are needed to travel between states, and the travel advice of different governments leads to different states |
| Niamey (Niger) | the run's | foreigners may leave the capital only with a permit, so the capital is the unit that differs; we had not found the rule |
| Guernsey (island) | the run's | a law of 2017 limits everybody's stay to 90 days; we had not found it. Both teams of round 9 also call it a territory |
| Balochistan (Pakistan) | the run's | the travel advice asks for a permission for the whole province; nobody found the rule itself |
| Pohnpei (Micronesia) | ours | the run did not find the regulation |
| Kinmen, Matsu and Penghu | the run's | the run made a place of its own of what the page counts to Taiwan |
| Northern Ghajar | the run's | whether the edge counts as a front |

- **On disputed land the important places agree on 27 of 29; on entry rules on 21 of 27.** The weak side is finding entry rules inside a country, not whose land it is.
- Six of the eight are places that the run has and our edition lacks; at least Guernsey looks like a miss of ours.
- Run 3 had one searcher and one reader for each place, and the page of step 2 let a searcher drop a part without a word. Since then it asks for a written reason, and step 3 has two readers and a third. Step 2 as mended has not been tried.

## Proposal as it stands (not adopted)

As the second one, with the third version's classes. The bars (95% and 88% now) are counted again after step 2 has been tried, and fixed before run 4.

## Status

Concluded, three versions; the proposal as it stands waits for the owner and for the trial of step 2. The first is kept as it was; he did not adopt it.
