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

373 places found, 135 of them territories. Matched by hand (`inputs/matches.csv`, with the cause of each extra); `outputs/list_differences.csv`.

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
| Every difference has a named cause | yes | yes (`inputs/matches.csv`, and below) |

**So the process was not good enough: whoever followed it got another set.** The facts were mostly the same; the pages and the scripts lacked rules that our edition follows.

**A correction to the table above.** It blames six extras on the script not reading that a dispute is settled. The facts show another cause: only one of them (the Saudi–Kuwaiti zone) is marked as settled. Seven extras, the zone among them, are land that two sides hold in parts with no known line between them. One (Nagorno-Karabakh) is claimed by an authority that runs no land. One (Hatay) is a claim whose government fell. The notes in `inputs/matches.csv` are mended.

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

- 2026-12-26, a quarter of an hour after its start (18:10): jobs of more than 2 GB hold a lock file of the shared computer; scripts ask one service for many items at once instead of many times. Nothing about the subject.

## Status

The run has ended. The mended step 3 was tried by four new readers on 2026-12-24: the same outcome for 36 of 38 places ([round 4](../rule-agreement/README.md#round-4-2026-12-24-the-page-after-the-run-from-nothing)). The other mended pages have not been tried again.
