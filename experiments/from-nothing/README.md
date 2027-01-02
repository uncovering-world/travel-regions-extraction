# The political territory set, made from nothing by an agent who knows nothing

**Experiment.** Asked by the owner on 2026-12-23 and started, in full, on 2026-12-24. It follows [rule-agreement](../rule-agreement/README.md), which tested steps 1 to 3 one by one.

## Question

Does somebody who has only the folder [process/](../../process/README.md), an empty folder and the internet end with the same political territory set as our edition? If not: which words of the process, which facts of ours, or which sources make the difference?

Profile `S1-product-v1`; rules as in force on 2026-12-24 (up to D091, R071). Compared with the package of 327 territories built on 2026-12-24.

## What would change our mind

Written before the run.

- **The process is good** if at least 95% of our territories without an ISO 3166-1 entry are territories in the new set, at least 95% of its such territories are in ours, and every difference has a cause that can be named. A different division of land with the same holder and the same claimants is no difference.
- **A page is unclear** where the difference comes from a choice between two readings of its words. The page is mended, and the step is done again by somebody new.
- **Our edition is wrong** where the new set has a source that ours lacks or contradicts, and the source stands up when we open it.
- **The search is not strong enough** where the place or the fact was simply not found. Then the page must say where to look.
- **Points of view:** for the disputed territories in both sets, at least 95% of the answers "whose is it for this state" agree where both sets have one. States that only one set knows about are counted apart. Our edition also collects single statements of states, which step 6 leaves out on purpose, so fewer known answers are expected.
- **Land:** for at least 95% of the territories in both sets, the areas differ by less than 5%, and the others are explained. The base maps may differ, so coasts will.
- Steps 5 to 8 were never tried. If the run stops there, that is a result: what stopped it is mended and the run goes on from that step.

## Method

1. `git archive` of `process/` at the commit that adds this file, unpacked into an empty folder outside the repository.
2. One agent leads. It is told that the folder's `README.md` is its task, that it must not open this project or its earlier results, and how to behave on a shared computer; nothing about the subject. It shares the work with helpers as the page says.
3. Nobody answers questions about the subject while it works. Anything we must say to get it further is written down here as a defect of the process.
4. Its tables are compared with ours step by step, by scripts and then by eye.

Limits: the agents run in a session that shows them the name of the project and its rules of work, and they are the same model that made our edition, so they can share its errors.

## Said to the agent during the run

- 2026-12-24, about 11:05, near row 200 of 373 of step 3: the shared limit of web searches (1000 in this session, about 100 more each hour) was used up. The agent was told to list refused searches, to run two helpers at a time, and to make the searches up before step 4 as far as the limit allows. The pages said nothing about it; they do now ([note](../../docs/research/2026-12-24-long-agent-runs.md)), but this run works with the older ones. So a claim that this run calls "not kept up" counts as a difference of the rules only if its searches were made.
- The same day, 12:00, when all shares of step 3 were in: the owner raised the limit to 4000. The agent was told to make up all missing searches, also those left out without a word, before step 4.

## Result

### After step 4: the list, 2026-12-24 (preliminary, before the areas are measured)

373 places found, 135 of them territories. Matched by hand (`inputs/run1/matches.csv`, with the cause of each extra); `outputs/run1/list_differences.csv`.

- **Of our 79 territories without an ISO entry, 67 are in the new list (85%).** Two more, Aksai Chin and Shaksgam, are found and only wait for their area. All but two of the 79 were found as places: Nakhchivan was not, Minicoy is inside Lakshadweep. Saint Helena is what remains of its entry.
- **Of its 135, only 88 are in ours or are the land of an ISO entry (65%).** The goal was 95% both ways. This fails, and most of the 47 extras fall into groups with one cause each:

| Extras | Cause | Whose fault |
|---|---|---|
| 14 | two states disagree about a stretch of border and each holds its part (Doklam, the Sudan–South Sudan strips). Our rules leave such land with its holders; the pages do not say so | the pages |
| 9 | the war in Ukraine: we mark land behind a moving front and draw nothing; the page lets the borders of the claimed provinces count as an edge | the pages |
| 7 | one entry rule over many units (the four states of Micronesia, Papua) | an open question of ours (Q015) |
| 6 | the dispute is settled (Hatay, Nagorno-Karabakh, the Saudi–Kuwaiti zone); step 2 records it, the script of step 4 never reads it | the script |
| 9 | an entry rule we do not know or read otherwise | to be checked one by one |
| 2 | Sool with its neighbours, Pechory: an outline or an act read otherwise | to be checked |

Ours that it does not have: Ilemi, Migingo, Rincón de Artigas and the Lawa headwaters (it found acts of fewer than two years, we have two), Artsvashen (inhabited or not), Labuan, Gorno-Badakhshan and Zanzibar (no proof that the rule is in force, or since when), Nakhchivan (not found).

The run goes on with this list, because steps 5 to 8 need their first trial anyway.

### After step 8: the whole set, 2026-12-24

The agent came to the end of all eight steps in five and a half hours (08:37 to 14:03), with 25 helpers in all: 375 territories, no error in the build. Steps 5 to 8, never tried before, can be done from the pages.

| Criterion, written before the run | Asked for | Result |
|---|---|---|
| Ours without an ISO entry that it has | 95% | 69 of 79, 87% |
| Its territories that we have | 95% | 93 of 135, 69% |
| Equal answers to "whose is it for this state", where both have one | 95% | 1342 of 1606, 84% |
| Areas that differ by less than 5% | 95% | 219 of 302, 73% |
| Every difference has a named cause | yes | yes (`inputs/run1/matches.csv`, and below) |

**So the process was not good enough: whoever followed it got another set.** The facts were mostly the same; the pages and the scripts lacked rules that our edition follows.

**A correction to the table above.** It blames six extras on the script not reading that a dispute is settled. The facts show another cause: only one of them (the Saudi–Kuwaiti zone) is marked as settled. Seven extras, the zone among them, are land that two sides hold in parts with no known line between them. One (Nagorno-Karabakh) is claimed by an authority that runs no land. One (Hatay) is a claim whose government fell. The notes in `inputs/run1/matches.csv` are mended.

**Points of view.** Nearly all of the 264 different answers have one cause, on the Golan Heights and East Jerusalem: by the words of step 6, a state that recognises Israel counted all land that Israel holds as Israel's, although 134 states voted otherwise. The lead agent saw this and warned of it. With the mended script the run's own tables give 1403 equal answers of 1410 (99.5%). Of the seven others, five write the same party in two ways (Gibraltar as `GI` or `GB`), and two are Grenada and Suriname, whose recognition of Kosovo is suspended or withdrawn according to the notes of the source; our table counts them as recognising: to be checked in ours.

**Areas.** All 83 are explained. 66 are territories below 5000 km², mostly islands and enclaves: the run took Natural Earth, which is far coarser than our base. The 17 larger ones are land that one of the two sets divides further (Svalbard, Gorno-Badakhshan, Sool, Savanes, the Papuan provinces, the Ukrainian oblasts), the same coarse coast, or another line of the same claim (Arunachal Pradesh as the Indian state or as far as China claims it, southern Belize).

**What the run found wrong in our edition** (candidates; each is checked by our rules before the list changes):

- Savanes (Togo), St. Martin's Island (Bangladesh), the four states of Micronesia: entry rules that our census lacks.
- **Zanzibar** stands in our list on a duty to buy insurance, which by R056 (5) separates nothing. A check of foreigners' passports on arrival from the mainland may be a ground; it needs its own source.
- **The Palestinian territories** (decided later that day: two, the West Bank and Gaza, D092) were one territory in ours, although Israel holds Area C and part of the Gaza Strip, and R048 gives every part its own holder. The run has four territories there. `lists` counts them as "land of an ISO entry", so the 69% is too kind by these four.
- 14-Mile Area, Rukwanzi, Pechory, the pockets beside Gornja Siga.

**What was mended** (commit after this run): `4-decide.py` (land held in parts), `8-build.py` (recognition, leased land, claims that are not kept up), and the pages 2, 3, 5, 6, 7, 8 and the README, by the 43 points of the lead's `defects.md` and those of the helpers. The new words of step 3 were then tried by four new readers, see Status.

## The second trial: two new runs

Written on 2026-12-26, before they start. The owner releases the edition only when it can be reproduced (D094).

**Question.** The pages, the scripts and our own edition were mended after the first run and now use one register of rules, [process/rules.md](../../process/rules.md) (D096). Do two leads who know nothing of each other, of us or of the first run end with the same list of territories, and is it ours?

**Method.** As in the first run, with these differences: each run has its own empty folder and its own lead; both use the same commit of `process/`; the limit of web searches is 4000 for the session. Steps 1 to 4 decide which territories there are, so both runs do them in full. Steps 5 to 8 are done by one run only, unless it shows a defect in them. Nobody tells a run anything about the subject. Whatever has to be said is written down here.

**What would change our mind.** Matching is by place, not by name; another cut of land with the same holder and the same claimants is no difference.

- **Reproducible:** each run has at least 95% of the other's territories without an ISO entry, each has at least 95% of ours, and we have at least 95% of each.
- **Every difference is looked at**, also above 95%, and gets one cause: words with two readings, a source that one side did not find, a wrong fact, a wrong decision of ours. Words are mended and tried on new readers; facts of ours are mended if the source stands up.
- **Not reproducible** if the same page causes three or more differences. Then it is rewritten, and its step is done again by two new readers before anything is released.
- We do not mend a page so that one named place comes out as we have it. A change must be put as a rule and tried over all places of both runs.

**What the first run used:** 27 helpers, 312.7 million tokens read again from the cache, 20.5 million written into it, 2.2 million of output, five and a half hours, and until the evening for the searches that were made up.

**Said to run 2 from outside.**

- 2026-12-26, about 18:05, a few minutes after its start: jobs of more than 2 GB hold a lock file of the shared computer; scripts ask one service for many items at once instead of many times. Nothing about the subject.

- 2026-12-26, 22:00, during the last build: the computer was short of memory, so no other job over 1 GB before 23:30. Nothing about the subject.

### Run 2 against our edition, 2026-12-26

All eight steps were done between 18:03 and 22:15: 330 places, 108 territories by the rules 4 to 20, 346 territories in the whole set. The lead shared the work with 17 helpers; 209 million tokens were read again from the cache, 14.6 million written into it, 1.7 million were output (run 1: 313, 20.5 and 2.2). After the last build the lead added missing islands to the land by a script of its own, and no build has run on those tables; the list and the views do not depend on it. The tables are matched by hand in `inputs/run2/matches.csv`; the note of a row is the cause of the difference as it looks before both sources are opened again.

| Criterion | Asked for | Run 1 | Run 2 |
|---|---|---|---|
| Ours without an ISO entry that it has | 95% | 69 of 79, 87% | 74 of 85, 87% |
| Its territories that we have | 95% | 93 of 135, 69% | 86 of 108, 80% |
| Equal answers to "whose is it for this state" | 95% | 84% | 1644 of 1650, 99.6% |
| Areas that differ by less than 5% | 95% | 73% | 260 of 316, 82% |

**Not reproducible yet**: two of the criteria for the list fail, and step 3 causes far more than three differences. The points of view are reproducible. The areas: of the 56 that differ by more, 46 are islands and small pieces below 5,000 km², where the base map of the run is coarser; six are countries of which one side cuts off more (Indonesia, Sudan, Somalia, Turkmenistan, Azerbaijan, Belize); southern Belize, the Netherlands, Crimea and Azad Kashmir are drawn differently by the sources, which is not looked into further.

The 33 differences of the list (11 only ours, 22 only its):

| Cause | Count | Places |
|---|---|---|
| Our census of entry rules lacks the place | 10 | Agaléga, Coco Islands, Dahlak, Dashoguz, Gorgona, Kharg, Mergui, N'Djamena, Pyongyang, Red Sea State |
| The question `line` answered in two ways | 6 | Koalou, Somaliland, Al-Fashaga, Kinburn, Snihurivka, Siachen |
| Statements of the claimant that one side did not find | 4 | Ilemi, Kafia Kingi, Migingo, the Moldovan-held left bank |
| Our register never answered the question, or answered it against the rules | 5 | Ankoko, Orange River, Rukwanzi, Nagorno-Karabakh, Pechory |
| Another word of step 3 read in two ways | 3 | Akrotiri and Dhekelia (`claimants`), Socotra (`rule`), Western New Guinea (`unit`) |
| The two sides have different facts | 3 | Artsvashen, Rason, Andaman Islands |
| Step 2 of the run did not list it | 2 | the no-man's-lands of 1949, Labuan |

**What this says about our edition.** Fifteen of the 22 extras do not come from the run's reading but from holes on our side. Not all of them have to become territories: some rest on old or weak sources (Coco Islands 2015, Mergui 2016, a travel guide for Dahlak), which must be opened first. In our own table (`stage1-list/outputs/facts.csv`), 205 of the 230 places that are no territory have at least one fact `unknown` that the rules ask for. Until now a territory of ours was checked closely, and a place left out was not. So our list is not yet the result of the written process, and agreement with it is not the right measure alone.

**What it says about the rules.** Rule 10 depends on how many statements a search happens to find: four territories fall out only because the second one was not found, and the run did make all the searches that the page asks for. A longer search makes this rarer, but no search proves silence.

**What was mended the same evening**, by the 29 points of the lead's `defects.md` and the causes above; each change is put as a rule for all places:

- *Edges* (step 3, `line`): land under one holder with the same claimants is judged as one piece, whatever the cut (this alone answers Kinburn, Snihurivka and Siachen); an island has a shore, asked before "not agreed"; a zone made by agreement is not "a border not agreed"; the overlap of both official outlines (D061) and the drawn line of control after the fighting (D066) count, which the page had left out.
- *Claims*: a demand that the holder leave is no claim if it does not say whose the land is; official talks about a named place are an act of both sides.
- *Search for acts*: five places to look instead of three, first the footnotes of the encyclopaedia's articles.
- *Entry rules*: also for a detached part the rule must hold in all of it; islands known as closed or restricted are looked at one by one.
- *Scripts*: the check of step 3 no longer sits beside the decision rules; the reasons of a place with two parts are both given; the build reads and writes one feature at a time, drops slivers, and step 5 finds overlaps of the base map and towns and islands without land.
- *Smaller words* of the steps 1, 6 and 7.

The new words are tried by two new readers on 35 places: [round 5](../rule-agreement/README.md#round-5-2026-12-26-the-page-after-run-2-from-nothing).

### Run 3, started 2026-12-27: what will count as agreement

Written before it starts. The owner wants it now, on 2026-12-27, because the travel canon is built on this set. The pages are those after rounds 5 to 7 of [rule-agreement](../rule-agreement/README.md). A new lead, a new empty folder, all eight steps; at most two helpers at a time, to spare the account's weekly limit.

**It is compared with two lists.**

- *Our edition*, as it stands in the repository when run 3 has ended step 4. Until then we go on filling our register and census, only from run 2 and rounds 5 to 7, and nobody on our side opens the folder of run 3 beyond its log. What we learn from run 3 itself does not count in this comparison.
- *Run 2, mended*: for the places that rounds 5 to 7 asked again, the answers on which both readers agree (those of the latest round) take the place of run 2's; where the readers differ, run 2's own answer stays. Nothing else is changed, and `4-decide.py` decides.

**Reproducible** if all of this holds:

1. list: at least 95% both ways against our edition, and at least 95% both ways against run 2 as mended, counted as before (territories without an ISO entry; another cut of the same land is no difference);
2. points of view: at least 95% of the answers equal, against our edition;
3. land: at least 95% of the areas within 5%, or, for islands and pieces below 5,000 km², the difference explained by the coast of the base map;
4. no page is the cause of three or more differences.

Then no further full run is needed, and the owner's review of the rules follows (D094). If 1 or 4 fails, the differences are first worked out on the finished results, and the owner decides about another full run.

**Limit of cost.** Run 2 weighed about 150 to 190 units of `session-spend` (list price in dollars; 40 units are about 1% of the weekly limit). At 200 units run 3 is stopped, and what it has shown by then is written down.

### Run 3 against our edition and run 2, 2026-12-27

All eight steps were done between 02:35 and 10:12, with a pause of 38 minutes for the machine: 308 places, 120 territories by the rules 4 to 20, 355 territories in the whole set, 159 units of cost. Pairs matched by hand: `inputs/run3/matches.csv` (our edition, commit `11cce3a`) and `inputs/run3/matches_run2.csv` (run 2, mended by `mend_run2.py`); one cause for each difference: `inputs/run3/causes.csv`.

| Criterion | Asked for | Against our edition | Against run 2, mended |
|---|---|---|---|
| Territories of the other list that run 3 has | 95% | 87 of 99, 87.9% | 90 of 102, 88.2% |
| Its territories that the other list has | 95% | 102 of 120, 85.0% | 87 of 106, 82.1% (without disputed ISO entries) |
| Equal answers to "whose is it for this state" | 95% | 1659 of 1664, 99.7% | – |
| Areas that differ by less than 5% | 95% | 263 of 329, 79.9% | – |
| Differences from one page | fewer than 3 | step 2: 12, step 3: 13, step 5: 1 | |

**Not reproducible yet: criteria 1 and 4 fail.** The points of view hold again. Of the 66 areas that differ, 52 are islands and pieces below 5,000 km²; not each of them was looked into. The 14 larger ones: another cut of the same land or an artefact of the matching (Pakistan without Balochistan, Turkmenistan without Dashoguz, Somalia, Svalbard), one side draws less (Baikonur is the town only, southern Belize with the rest of Belize, the 14-mile area, the Kurdistan Region), the coast or water (Antarctica, the Bahamas, the Netherlands, Crimea), and Sudan, which was our own mistake, see below.

The differences from the two lists together, one row for each cause:

| Page | Causes | What |
|---|---|---|
| Step 2, finding places | 12 | Four of ours not found (Dahlak, Dashoguz, Labuan, Red Sea State, for which it has Khartoum); six that only run 3 found (Niamey, Bhasan Char, Guernsey, Hei Ling Chau, Riems, Sokh); Latrun, which run 2 lacks; Kinmen, Matsu and Penghu cut from Taiwan |
| Step 3, `line` | 5 | The front in the east of Somaliland, the border of Bhutan and China, Ghajar, Orange River, Jebel Megeinis |
| Step 3, `civilians` | 3 | Chumar, Lundo and Mbamba, Mbanie |
| Step 3, the rest | 5 | `since` in the four states of Micronesia (one cause), `rule` at Coco Islands, `unit` in Balochistan, `act` at Migingo, the two halves of Abu Musa that no source divides |
| Step 5, outlines | 1 | Ivangorod: no polygon found, so no territory |

The same 26 causes by who could have prevented them (column `kind`; one judge, me, after the run, so no measurement):

| Kind | Causes | Examples |
|---|---|---|
| The page is unclear or says nothing | 12 | the start of a rule in Micronesia, the front beside Somaliland, which unit is the exception (Khartoum, Niamey) |
| Sources are thin or contradict each other, two careful readers may differ | 7 | Balochistan, Mbanie, Sokh |
| The page answers, and the reader did otherwise | 6 | Kinmen, Lundo, Ghajar, the border of Bhutan and China |
| Our edition | 1 | Orange River |

What it shows (inference): step 2 is less a matter of luck than it looked. Labuan, Dashoguz and Dahlak are not in run 3 although their pages were opened: the helper saw no rule of their own there and wrote no reason, because the page does not ask for one. The large disputed lands, and the entry rules that states publish themselves, are mostly in all three lists. If every cause but the seven of thin sources were gone, about 98 of our 99 and about 96% of its territories would agree; that is a ceiling, not a forecast.

**Mended the same day, not tried by a reader yet:** step 2 no longer decides whether a rule counts, and every part that was opened and left out gets a row with the reason; step 2 asks for the unit where nothing is needed too; at `line`, dead reported by one side alone make no front, and what both governments say about the border must be looked up and noted; step 5 names an open map of history. Still open, because they change what the rules say or need a count over all places first: a rule in force whose beginning nobody can find (rule 16), islands closed by the institution that uses them, and two halves without a line between them (rule 8). Places that rest only on a weak or old source are decided since (D099): no territory, a special place with the mark "little information".

**What it found wrong on our side.**

- The package of 27 December (`c81d241`) gives the Halaib Triangle 82 km² instead of about 17,900: the new Red Sea State took the land, because the outline of the triangle did not name it as a donor. No check of ours saw it. `check_custom.py` now stops when an entry-rule territory takes land from an outline cut from the same country; it also found 5 km² of Bir Tawil. The package has to be built again.
- Our votes lacked three roll calls that both runs used and that our own rule asks for: Chagos (A/RES/73/295), Mayotte (A/RES/49/18) and Karki (A/RES/62/243). They are in `data/state-positions/votes.csv` now, with the newest vote on the Golan Heights and East Jerusalem.
- Two territories are open to doubt: the Orange River strip, a territory for both runs, and Red Sea State, where rule 13 can be read in two ways.

### The thirteen differences on disputed land, gone through on 2026-12-27

D100 makes this group the condition of the release. Each difference between run 3 and our edition is held against what every other reader said about the same place (run 2, rounds 5 to 9). No new sources were opened for it, but for the Orange River and Mbanie the old ones were read again.

| Place | Only in | What the others said | Where it stands |
|---|---|---|---|
| Western border area of Bhutan, Doklam, Beyul Khenpajong, Chagdzom (four) | run 3 | the question `unsettled` was made for them; all four readers of round 9 answer `yes` for the neighbouring piece | mended; tried on a neighbour, not on these four |
| Chumar | run 3 | both teams of round 9: no territory | mended and tried |
| Abu Musa | ours | two of three readers of round 8 found the line between the halves on the map of 1971 | mended and tried |
| Lundo and Mbamba | run 3 | run 2 and both readers of round 6: nobody lives there | a slip of one reader; the second reader and the third are there for it |
| Northern Ghajar | run 3 | both readers of round 6: its edge is a front | words of rule 8 mended after that |
| North Eastern State of Somalia | ours | both readers of round 5: an edge | words about a front mended, not tried since |
| Ivangorod | ours | all: an edge; run 3 alone looked for a polygon and found none | step 5 names an open map of history now, not tried |
| Kinmen, Matsu and Penghu | run 3 | rule 12 says no | the script of step 8 finds it now; over runs 2 and 3 it finds this place and no other |
| Mbanie, Conga and Cocoteros | run 3 | run 2 quotes the judgment of 2025: "never been permanently inhabited" | run 3 rested on an encyclopaedia, and so did our register; corrected there on 2026-12-27 |
| Orange River | run 3 | an edge for all readers of rounds 5 to 7; homes there for six of the eight readers so far | **stays out.** Run 3 drew the river itself from an open map (84 km²; drawn again here: 85 km², 99% the same). But the only known residents live, by the source all readers used, between the river and its flood marks, and no map has the flood mark: the outline does not hold the people for whom the place would be a territory. Step 5 says now that it must |

So nine of the thirteen are answered by what readers or the script have done since, one (Mbanie) by a better source that one run had found, one (the Orange River) by reading its source again, and two rest on mended words that nobody has tried (Ivangorod, the North Eastern State). This is a judgement after the event by one judge who knows both lists. It shows no agreement; only a new run can.

**Our other fifteen places without an outline** (`experiments/stage1-list/inputs/no_outline.csv`) were read again the same day by the words of step 5, from what the three runs found. None becomes a territory. Three reasons are put more exactly:

- *Rukwanzi*: runs 1 and 2 made it a territory with an islet that OpenStreetMap calls by this name. It is another piece of land: 0.17 km² against 12 km² in the press, and no building on it. Step 5 asks for this comparison before an outline is taken; both runs left it out. So this extra of theirs was not a hole on our side, as the tables above have it.
- *Isla Santa Rosa*: the island that run 1 drew is its neighbour. It made no difference, as all three runs found that the claim is not kept up.
- *Armenian land held by Azerbaijan*: Armenia did show a map, in court. Only a picture of it was found.

## Run 4, the disputed part only: what will count as agreement

Written on 2026-12-27, before it starts. The owner allowed it that day for 2 January 2027 and on 29 December for at once; it starts on 29 December, from commit `32a5e07`. The words below were not changed since, but for the next paragraph.

**Added on 2026-12-29, before the start:** at most 50 pages of one site are opened in the whole run. The English Wikipedia is read from its dump of 1 December 2026 instead of the site, so what its articles say about December is missing; news of December comes from the web searches.

**What is made:** steps 1, 2 (questions 1 to 5), 3 (two readers for each place who do not see each other, and a third who settles where they differ), 4, 6, and of step 5 the outlines of the places that step 4 calls territories. A new lead, an empty folder, the pages of `process/` at one commit, at most two helpers at a time. Nobody on our side opens the folder beyond its log before step 4 has ended.

**What it is compared with:** our edition at the commit from which the run starts, the first group only (rules 3 to 12: disputed land and land with a holder of its own; `basis` other than `entry rule`, without an ISO 3166-1 entry). What we learn from the run is not put into our side before the numbers are written down.

**Reproducible** if all of this holds:

1. list: the run has at least 95% of our territories, and we have at least 95% of its; another cut of the same land with the same holder and the same claimants is no difference;
2. points of view: at least 95% of the answers "whose is it for this state" are equal where both have one;
3. every difference, also above 95%, has a cause that can be named: words with two readings, a source that one side did not find, a wrong fact, a wrong decision of ours;
4. no page is the cause of three or more differences.

A mistake of ours that the run brings to light counts as a difference in these numbers like any other; the numbers after its correction are given beside them, not in their place. How often the two readers agreed before the third settled is reported too, but is no condition.

**If it fails:** the words behind the differences are mended and tried on new readers for these places. Another run of the whole part is for the owner to decide.

**Limit of cost:** 7% of the weekly limit, about 120 million weighted tokens. When it is reached the run stops, and what it has shown is written down. *Changed on 2026-12-29, with 52 of the 233 places read:* 11%, by the owner's word. The run costs about 10%: a per cent is nearer to 12.5 than to 17 million weighted tokens, and a reading costs more than was reckoned. No result was known when this was changed.

### Run 4 against our edition, 2026-12-30

Steps 1 to 6 were done between 18:12 and about 02:00: 262 places, 66 territories, 26 helpers, 98 million weighted tokens. The pairs: `inputs/run4/matches.csv`; one cause for each difference: `inputs/run4/causes.csv`; `compare_disputed.py` counts.

| Criterion | Asked for | Run 4 |
|---|---|---|
| 1. Territories of ours that the run has | 95% | 45 of 55, 81.8% |
| 1. Its territories that we have | 95% | 50 of 55, 90.9% |
| 2. Equal answers to "whose is it for this state" | 95% | 2050 of 2059, 99.6% |
| 3. Every difference has a cause that can be named | all | 15 of 15 |
| 4. Differences from one page | fewer than 3 | step 3: 11, step 5: 2, step 2: 1, step 8: 1 |

**Not reproducible: criteria 1 and 4 fail.** The points of view hold for the fourth time. One of the five extras (the Yalu islands) goes by rule 12 in step 8, which was not run; without it we have 50 of 54, 92.6%.

**The causes** (one judge, after the event): words with two readings 5, a source that one side did not find 4, a gap or a doubtful fact or decision on our side 4, a slip 1, step 8 not run 1. On our side: Ankoko and Kendija, where nobody asked whether people live there, and perhaps Akrotiri and Dhekelia and Koalou.

**The two readers** gave the same answer to 81% of what had to be answered (1986 of 2457), by run of rows 66 to 98%. The dates of acts make most of the rest: on the eight questions with one answer for each place they differ in 0 to 13% (`stated` 13%, `civilians` 12%, `holder` 9%, `claimants` 6%, `unsettled` 3%, `front` 1%, `zone` and `owner` none; 228 places that both have under one name).

**Over the runs.** Of our 55, run 1 has 50, run 2 has 44, run 3 has 52 and run 4 has 45; 38 are in each of the runs 2, 3 and 4, 49 in at least two of them. (Territories that came into our edition after the runs 1 and 2 are paired here by hand; the tables of those runs do not have them.) Of the runs 2 to 4 any two share 78 to 81% of those of our 55 that at least one of the two has. The pages were mended between the runs, so this is not a pure measure of chance. But other places fall out each time (run 3 had nine of the ten that run 4 lacks), and mending the words of the last differences has not brought the lists together. With every wording mended (3 of the 10 that run 4 lacks), the slip made good, and Akrotiri and Dhekelia and Koalou taken out as our own mistakes, run 4 would have 49 of 53, 92%: the other four hang on a source that was not found. So better words alone do not bring this run to 95%. Inference: the places near a bar are decided by one answer, and that answer hangs on one source or one reading.

**A defect of step 5 that is not in the numbers:** by its words the Russian-held parts of the Donetsk, Zaporizhzhia and Kherson oblasts, which are no territory because of the front, were drawn into the territory Crimea (about 85,000 km² together; the peninsula alone is 26,000 in the run). Our edition does not do that. The page has to say that land behind a front never goes into another territory.

**Limits.** Votes came from a copy of the UN library's file to the end of 2025, because the library refuses programs; 14 UN documents could not be opened. Areas were not compared.

## Run 5, the whole set, stage by stage

Written on 2027-01-01, before it starts. The owner wants the whole set made from nothing by one version of the pages (D110), and agreed on the same day to do it in stages, with a stop after each, and to take the places from ready lists instead of a free search.

**What is new in the pages:** step 2 names its lists and a script fetches them as they stood on the day of the edition (`process/2-lists.py`); step 3 is one page again. Rules as of D109.

**Method.** One new lead, an empty folder outside the repository, the pages of `process/` at the commit that adds this paragraph. It is told which steps to do and how to behave on this computer, nothing about the subject, and not what is compared. After each stage it stops; the result is compared before the next, dearer stage starts. If a stage fails, its page is mended and only this stage is done again, by somebody new, from the same input. A stage whose page was mended counts as shown only after it was done again with the mended page.

| Stage | Steps | Passed if |
|---|---|---|
| A | 1, 2 | of the edition's 34 disputed territories that hold places of the consumer, at most one is missing in `places.csv`. A territory is there if a row names it, or names the wider land it is a part of |
| B | 3, 4 | on these lands the answers "who runs it, who claims it" differ from the edition on at most two; every difference is settled by a source, whoever is wrong |
| C | 5 to 8 | at least 98% of the answers "whose is it for this state" are equal where both have one; the build ends without an error |

The whole list is compared too, and the share told, as before; the release does not hang on it (D103).

**Cost:** stage A stops at 15 million weighted tokens, the whole run at 120 million.

**Known limits before the start**

- The edition itself grew from the same two world lists, so a good result of stage A shows that the page leads to them, not that the lists are complete. Looked up before the start: the list of territorial disputes has 32 of the 34, Natural Earth 29, both together all 34.
- The lead runs in a session that shows it the name of the project, its rules of work and the titles of its last commits; it is told to leave them aside. It is a Claude model, like those that made the edition.
- The encyclopaedia's articles are read from its copy of 1 December 2026, its lists as of 31 December.

### Stage A, 2027-01-01: passed

567 rows became 226 places (211 open, 15 settled) and 269 rows left out with a reason; the script finds no row without an account. 2.4 million weighted tokens, 20 minutes, no helper. Tables: [places.csv](outputs/run5/places.csv), [left_out.csv](outputs/run5/left_out.csv), [lists.csv](outputs/run5/lists.csv).

| Against the edition | Result |
|---|---|
| The 34 disputed territories that hold places of the consumer | all 34 are there: 33 by name or within a wider land with the same holder and claimants; the 34th, the no-man's-lands of 1949, only as rows counted into East Jerusalem and the West Bank |
| All 73 territories that are disputed, a zone or unclaimed | 72 by name or within a wider land, and the same one inside its neighbours |
| News of the year | no place that the lists lack |

Matched by hand, by one judge who knows both lists. How many of the 226 become territories is not known before stage B: most rows are small or old claims, for which step 3 asks whether they are kept up.

**To be settled in stage B:** whether the no-man's-lands are a territory of their own. Israel holds them and Palestine claims them, as with East Jerusalem beside them, and by rule 12 a part with the same holder and the same claimants as the wider place is none. So the edition may be wrong here, not the run.

**What the lead found unclear** (the pages stay as they are until the run has ended, for none of it changed the result): `2-places.md` still names a question 6 that is gone; the rule that a moving front makes one place stands only in step 3; places without a point of their own share one; small islands in a river that two states run together. iso.org refuses programs, so the number of entries came from an encyclopaedia that quotes it.

### Stage B: what is added to the plan before its start

Agreed with the owner on 2027-01-01. The same lead goes on with the steps 3 and 4. Of the two readers of each run of rows one is Claude Opus 5.6 and one is Claude Sonnet; the third, who settles, is Opus. At most three helpers at a time. Nobody is told of stage A's comparison. Stage B stops when the run has cost 105 million weighted tokens in all, so that stage C can end below 120. How often the two readers agree is counted from their own tables, apart from the comparison with the edition.

### Stage B, 2027-01-01: passed by its condition, with two findings that the condition did not ask about

226 rows became 252 places (25 parts were cut off in step 3, one was added by the lead on a helper's finding), 132 of them territories, 120 none. 76 million weighted tokens, about two and a half hours; the run has cost 78.3 in all. `3-check.py` finds no error, and the run's script found all 1,095 quotes in the saved pages. Tables: [facts.csv](outputs/run5/facts.csv), [decided.csv](outputs/run5/decided.csv).

**The 34 disputed territories that hold places:** who runs it and who claims it is the same on 33, one differs. Matched by hand, by one judge who knows both lists.

| Differs | Edition | Run | Who is right |
|---|---|---|---|
| West Bank | one territory, several holders, claimed by IL and PS | two: Area C held by IL, the rest by PS; the same claimants | the edition, by D092. The page is at fault: its words "running it as a state of its own" can be read to cover the authority that the agreement itself set up. The two readers disagreed here too |

The no-man's-lands of 1949 are no territory of their own in the run; they lie within neighbours with the same holder and claimant, so the answer for their two places is the same. Whether the edition should join them (rule 12) is still to be looked at.

**Lands with places that the edition does not call disputed.** The condition of stage B looks from the edition's list only, so it does not count these. Had it looked both ways, there would be three differences, one more than it allows.

| Land | Edition | Run | What the sources show |
|---|---|---|---|
| Nagorno-Karabakh and the districts around it (about 15 places) | Azerbaijan, no claim | held by AZ, claimed by AM | By the rules as they stand the run is right. We had found one year of Armenian claims (2019); there is a second: the prime minister in October 2020 ([AA, on a BBC interview](https://aa.com.tr/en/azerbaijan-front-line/armenian-pm-struggles-to-defend-karabakh-occupation/2000607)). The same prime minister said in [May 2023](https://armenpress.am/en/article/1111461) that Azerbaijan's territory includes it, and in [May 2026](https://euronews.com/2026/05/11/pashinyan-says-karabakh-was-not-ours-as-armenia-and-azerbaijan-look-to-future) "It was not ours". The page lets only an act in force end a claim, and no signed treaty was found. **For the owner to decide** |
| Gaza Strip (7 places) | part of Palestine | a zone of its own | The page is at fault, as far as found. Resolution 2803 sets up a transitional administration, and both readers noted that it had not taken over on the ground. A search summary of 2026-12 says the same; the article behind it could not be read. The page does not say whether a zone must be at work or only on paper |

**Is there an act in force that ended Armenia's claim to Karabakh?** Looked for afterwards, read on 2027-01-01: none found.

- The regulation of the two border commissions (signed 2024-08-30, ratified by both by [the word of Armenia's prime minister](https://news.am/en/news/1066843)) is about how the commissions work. By the decision of Armenia's Constitutional Court that examined it ([SDV-1749](https://concourt.am/decision/full_text/6737379018be8_SDV-1749_EN.pdf), 2024-09-26, parts 1.4 and 4) the commissions "will rely on the Alma Ata 1991 Declaration as a fundamental principle for the delimitation process", and the border itself is left to a future agreement. The full text of the regulation was not found, nor the day it took effect.
- The Declaration of 1991 is in force for Armenia since 1991-12-21 by the same decision, and recognises "the inviolability of their existing borders". It is older than the statements of 2018 to 2020, and as quoted there it does not say where the border runs.
- The peace agreement, by which the parties "have no territorial claims against each other", is initialled only; reports of November 2026 say that Armenia wants a new constitution first.
- Azerbaijan says that the claim stands in Armenia's constitution, by its reference to the Declaration of Independence of 1990. The court held that the reference "does not refer to any principle or objective not stipulated in the Constitution" (3.6), and for that reason did not examine the words on reunification with Nagorno-Karabakh (3.7). So by Armenia's own court the claim is not in its constitution.

If the owner lets a government's own later words end a claim, only claims can be touched whose last found word is older than the waiver. Of the 176 pairs of a land and a claimant with acts in the run, 39 have no act of 2025 or 2026. In the notes of the run only Karabakh has clear later words of the claimant's government that the land is not its own; nobody has searched for such words on the others yet.

Near some other small lands of the run there are places too (for instance one in the north of Tigray); whether any lies inside is known only after step 5.

**The two readers** gave the same answer, on the 230 places that both have, for the holder in 92%, the claimants in 93%, the acts in 83%, owner and zone in all but one each, civilians in 10 of 12. 215 answers went to the third. Places that only one of them cut off are not in these shares.

**Breaches of the conditions**

- The lead printed `rules.md` and `4-decide.py` at the start of step 3, which the README of `process/` forbids. By its own log it answered and settled no fact afterwards and told the helpers nothing of them.
- Several helpers listed or searched the common folder of saved pages, so a reader may have met pages that the other had opened. Checked afterwards: 66 of 724 longer quotes are equal in both tables (0 to 16% by run of rows), and no search of the one is among the searches of the other. That does not look like copying, but it is not proof.
- One helper used the search mode `extended` twice; one ran `git status` in the project's folder.

**Words to be mended after the run:** which part keeps the name when a place is cut, and that old rows then stand for less than their name; "running it as a state of its own"; whether a zone must be at work; "soldiers of another state who guard the land"; "official talks about whose the land is"; whether a claim can end by what the government itself says. The pages stay as they are until the run has ended, and mended words need a new trial on the lands they touch.

### Between B and C: the mended words on the lands they touch

Written on 2027-01-01, before it starts. D112 and D113 changed words of step 3: what ends a claim, a zone on paper, land that its holders treat as one unit, which piece keeps the name. Two new readers, one Opus and one Sonnet, do step 3 for nine lands by the mended page, in a new folder with no answer of the run in it. Three lands are those the words were mended for (Nagorno-Karabakh, Gaza, the West Bank); six are controls on which the new words should change nothing (Hatay, Junagadh, Hong Kong, the Pechory district, and two zones that are at work: the UNDOF zone and the buffer zone in Cyprus). The readers are not told which is which.

**Passed if** both give the three lands as the edition has them (no claim of Armenia; Gaza no zone; the West Bank one place), and they give the same holder, claimants and zone on at least eight of the nine. Then stage C starts from the run's facts with the answers for these nine lands put in place of the old ones. At most 6 million weighted tokens.

**Result, 2027-01-01: not passed.** 4.9 million weighted tokens.

- The three lands came out as the edition has them, with both readers: no claim of Armenia, Gaza no zone, the West Bank one place. By `4-decide.py` both readers' tables give the same list of territories for all nine.
- But holder, claimants and zone were all the same on five of the nine only, not eight. The West Bank: `PS` and `IL`; Gaza: `PS` and `split`; the UNDOF zone: `SY` and `split`; the Pechory district: with and without Estonia.
- One control moved: both call the UNDOF zone no zone, where run 5 and the edition have one. Israel's army has stood in it since December 2024 and Syrian police work there, so the agreement is hardly carried out. The edition has no place there, so by [deciding.md](../../docs/deciding.md) nothing more is spent on it; it is to be looked at for the next edition.
- One reader searched the common folder of pages once, against the conditions.

**Mended after it:** land that its holders treat as one unit gets `split` as its holder, like land with a moving front. This is what the edition has for the West Bank, it takes away the question that divided the readers, and it makes the page shorter. "We have no territorial claims" without the name of the land or of the state that holds it is not enough to end a claim. The script of step 4 now names the only claimant of land with several holders.

**Once more, on four lands,** by two new readers under the same conditions: the West Bank, Gaza, the Pechory district, and as a control Western Sahara in one row, which has to be cut along its line. Passed if both give `split` for the first two, both cut Western Sahara in two with the same holders, and at most one of the four lands has a difference in holder, claimants or zone. At most 3 million weighted tokens.

**Result of the four lands, 2027-01-01: passed; dearer than planned** (4.6 million weighted tokens instead of 3).

- Both readers give `split` for the West Bank and Gaza, and both cut Western Sahara into the same pieces with the same holders. They found three, not two: La Güera, where Mauritanian soldiers stand, is one of its own in the edition too. The condition had forgotten it.
- One of the four lands has a difference: one reader names Israel as a claimant of Gaza, for the words of two ministers, and then Gaza would be a territory of its own. The prime minister had said that there was no intention of annexing it. Five of the six readings of this day leave Israel out.
- Pechory: both name Estonia; they differ in whether an amendment of 2018 on the marking of the control line is an act. It does not say whose the land is, so it is none, and the claim is not kept up.
- Both readers of the trial before and one of this one searched the common folder of pages, against the conditions; none of the searches supplied an answer, by their own account.

**One sentence added for Gaza** (7 places): the words of a minister other than the foreign minister count as the government's unless the head of state, the head of government or the foreign ministry said that the state does not want the land. Of 573 acts of this run 41 name another minister or the parliament only; among these no other case is known in which the head of government says the contrary. Two new readers try it on Gaza and, as controls, on Ceuta and on Olivenza, where ministers speak for the state's claim; only `claimants` and `act` are asked. Passed if both leave Israel out and both name Morocco and Portugal.

**Result, 2027-01-01: passed.** Both readers leave Israel out of the claimants of Gaza for the prime minister's words, and both name Morocco for Ceuta and Portugal for Olivenza. Their acts fall in the same years for these two (Morocco 2020 and 2026; Portugal 2024 only, so Olivenza is no territory). One reader asks whether the words of a prime minister still hold after a change of government (December 2026): as with claims, those of an earlier government count like those of the present one.

### Stage C: what is added to the plan before its start

Written on 2027-01-01. The lead of stages A and B goes on with the steps 5 to 8. Its folder gets the mended pages. Of the nine lands that were read again, four get the new facts: Nagorno-Karabakh (no claim of Armenia), Gaza (no zone), the West Bank (one place, several holders) and the UNDOF zone (no zone). On the other five the new readings lead to the same decisions, and the facts stay. `catalogue.csv` holds numbers in place of names. The whole run stops at 120 million weighted tokens.

### Stage C, 2027-01-01: passed by its condition; two kinds of mistakes in the land, ten places and nine places

6.6 million weighted tokens, 70 minutes; the run has cost 97.9 million with all trials. The set has 335 territories, 90 of them disputed.

**The condition.** Of the answers "whose is it for this state", over the 34 pairs of disputed territories that both sets have and that hold places, 2,354 are known to both and 2,348 are equal (99.75%; 98 was asked). The six: Kosovo for two states, and overseas lands written with their own code or the state's. The build ended without an error, but only after the rows of one place had been taken out as the script itself demanded: the northern half of the Korean zone has the holder and the claimants of North Korea (rule 12).

**Every place of the consumer on both maps** (25,294 places; not asked by the condition). In all but 27 they lie in the same land with the same claimants.

| Places | What | Who is right |
|---|---|---|
| 9 | Belize north of the Sibun is disputed in the run | The edition. The readers of step 3 wrote that their answers hold for the south only, but wrote it in `doubt`; step 5 drew what the name said |
| 5 | places on the southern side of the line in Cyprus lie in Northern Cyprus or the buffer zone | The edition. The run took Natural Earth's line |
| 2 | places in Israel beside the line lie in the Golan Heights | The edition; the same cause |
| 1 | a place outside Junagadh lies in it | The edition; the same cause |
| 2 | places in the south of Arunachal Pradesh | The edition has the land that China claims, the run the whole Indian state, which its sources say is larger than the claim. To be looked at again below |
| 2 | the no-man's-lands of 1949 | Same holder and claimants in both. They stay as they are in the edition: what third states say about East Jerusalem and the West Bank does not name them, so joining them would put a guess in the place of "unknown" |
| 6 | points on or beside an undisputed border | the border itself or a point of the catalogue that is a little off |

**Breaches:** the lead printed passages of other workers' output files once and did not use them; it opened one page more of a UN site than allowed.

**Mended:** in step 3 the row gets the name of the part for which the answers hold; in step 5 a place within 5 km of a line of Natural Earth asks for a finer line, and each place within 1 km of a disputed line for a source that says on which side it stands; step 8 says that taking out the rows by rule 12 is part of the work.

### The mended words of stage C on the lands they touch

Written before it starts. Two readers do step 3 for the row "Belize" alone. One new worker draws the six lands (Northern Cyprus, the buffer zone, the Golan Heights, Junagadh, Arunachal Pradesh, southern Belize) by the mended step 5, without knowing what went wrong; it gets the downloads of the run. **Passed if** both readers name the southern part in the row, and if of all places of the consumer at most two lie on another side of these six outlines than in the edition, each of them settled by a source. At most 5 million weighted tokens.

**Result, 2027-01-01: by its number not passed (four differences, two were allowed); none of the mistakes of stage C is left.** 3.1 million weighted tokens.

- Both readers give the row "Belize" the name of its southern part, and both say that the claim takes in the cayes too. They differ on who holds Sarstoon Island, where no place of the consumer lies.
- The eight places beside the lines in Cyprus, the Golan Heights and Junagadh now lie where the edition has them, and so do the two in Arunachal Pradesh: without knowing the edition the worker took the land that China claims instead of the whole state.
- The four differences. Two places lie on cayes of Belize: **the edition was wrong**, Guatemala claims the islands too, and this is mended (D114; with the places in the water beside them it is six). One is a bridge that is the border itself. One lies near the line from the source of the Sibun to the border, which no source describes; the edition keeps the line of OpenStreetMap.

The condition counted mistakes of the edition against the page, which was not meant. By the criteria of [deciding.md](../../docs/deciding.md) the mended words stay: they set ten places right and none wrong, and no further trial is made.

### What run 5 shows

Somebody who knows nothing of the edition and follows the pages gets, for 25,294 places of the consumer, the same land with the same claimants for all but 27, and the same answer of a state in 99.75% of the cases where both have one. Every difference is explained: 19 were mistakes of the run that the pages now prevent, 2 were answers that are equal under another name, 6 lie on a border. The trial after it found two places more, and there the mistake was the edition's. Counted again by [compare_land.py](compare_land.py) after the edition was mended (D114): 26 of 25,294 places differ, 15 by mistakes of the run, 6 on a border, 5 in name only (four of them in Antarctica, which the first count had left out); [every pair with its cause](outputs/run5/land_differences.csv). Of the answers of states, 2,354 could be compared and 2,348 are equal; 461 more were found by the run only and 67 by the edition only.

**What it does not show:** that the answers are true. Both sides read the same encyclopaedia and the same open data, and all readers are models of one maker. It was not done by people, and step 2 to 8 once only.

**Cost:** about 101 million weighted tokens with all trials of the day, near 2 to 3% of a week's limit by the count of the computer's housekeeper session. The requirement is a tenth of a week.

## A person reads the rules, 2027-01-02

The owner of the product answered the eight questions that were prepared for a person from outside: who runs a place, and who else claims it, by a short form of the rules, about half an hour in all, with the encyclopaedia and without a program. The owner took part in making the rules, so this is not a reader who knows nothing; the places stay unnamed here.

| | Same as the edition |
|---|---|
| who runs the land | 8 of 8 |
| no claim where the edition has none | 5 of 5 |
| the claim where the edition has one | 1 of 3, and that one (Hatay) was remembered from our talks, not found |

**The two that were missed**, opened again in the sources: both claims stand.

- Spain and Gibraltar: the reader saw the dispute and was not sure whether it is about the isthmus only. Spain asks for both back, "tanto del cedido conforme al Tratado de Utrecht, como del que fue ocupado posteriormente" (its mission to the UN, 2022-06-13), and called the occupation unlawful and asked for restitution in 2017 and 2018 too.
- Pakistan and Junagadh: neither page that the reader opened, on the place and on the state of India around it, speaks of it. Pakistan's official map of 2020 shows it, and its foreign ministry said on 2024-09-05 that "Junagadh was a part of Pakistan and India's illegal occupation of it is a violation of the United Nations Charter" ([Daily Times](https://dailytimes.com.pk/1224062/pakistan-considers-junagadh-issue-as-unfinished-agenda-like-iiojk-fo/), read again on 2027-01-02).

**What it shows.** The rules made nobody see a dispute where there is none, and no answer of the edition was found wrong. But a person who looks up a place does not find a quiet claim, because the page of the place does not name it; and three answers were reasoned from how lively the dispute is ("not very active", "no dispute on the spot"), which the rules do not ask about. The short form now says so. So questions of this kind test whether the rules are clear; whether the claims are true is better tested by showing a person our quotes and asking if they say what we say they do.

## Status

Run 5 started on 2027-01-01. Stages A and B have passed; all three stages have passed by their conditions; what they found wrong in the pages and in the edition is mended.

Run 4, of the disputed part only, ended on 2026-12-30: the points of view are reproducible, the list is not. How to go on is for the owner to decide.

Run 3 has ended on 2026-12-27: the points of view are reproducible, the list is not. Next: the pages of steps 2 and 3 are mended by the causes above and tried on a small set of places. Another full run is no longer needed for the release (D100).

Run 1 has ended. The mended step 3 was tried by four new readers on 2026-12-24: the same outcome for 36 of 38 places ([round 4](../rule-agreement/README.md#round-4-2026-12-24-the-page-after-the-run-from-nothing)). The other mended pages were tried by run 2 of the second trial. It has ended too.
