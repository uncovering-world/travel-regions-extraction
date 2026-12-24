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

## Status

Running since 2026-12-24.
