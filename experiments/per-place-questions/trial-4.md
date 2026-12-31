# The fourth trial: hard lands, a frozen page, a second model

The plan down to "Known limits before the start" is committed before the start. The trials before it: [README](README.md), [trial-3.md](trial-3.md).

**Why.** After the third trial a second agent without any knowledge of the project judged the evidence from the files. Its answer: two runs of one model repeat each other, which is not yet reproducibility; by the owner's measure the condition is met in part, since the present page was mended after the last trial and nobody has tried it; most of the agreement came from easy lands; and the short page was not even named in the process. The owner agreed on 2026-12-31 to this check: two new finders, one of them another model of Claude, about 20 hard lands, at most one difference.

**Question.** Do two finders who work alone, of two different models, with one page that is not changed any more, give the same answer to "who runs it, who claims it" on hard lands?

**The page** is [process/3-short.md](../../process/3-short.md), now a part of the process; [page-4.md](page-4.md) is the same text. It and the other pages of `process/` are not changed until the result is written down.

**Lands.** [inputs/pool_4.csv](inputs/pool_4.csv) has every land of the three trials that holds a place of the consumer and for which a finder saw a claim of a state that does not run it, was not sure, or differed from our edition; without the remainders of countries, and without Gibraltar and Hatay. `hard` (16) are those where a finder was not sure, where the two differed, or where both differed from the edition; there all differences so far have been. `claimed` are the other 30. [draw_4.py](draw_4.py) (seed 20261232) draws ten of each, so the hard ones are overrepresented on purpose:

- hard: Matsu; Gaza west of the Yellow Line; Armenia; the southern half of the Korean zone; Jammu and Kashmir; Pechory; the ridge of David Gareja; the west of Sabah; the buffer zone in Cyprus; Hamat Gader;
- claimed: the Falkland Islands; Arunachal Pradesh; North Korea; South Ossetia; Junagadh; Area C of the West Bank with H2; the four oblasts of Ukraine north and west of the front; East Jerusalem; Belize south of the Sibun; South Georgia.

**Beside them, not counted:** Gibraltar and Hatay. The last change of the page was written with their answers known, so they can no longer test it; they show whether the page is read as it is meant.

**Finders.** Finder one is Claude Opus 5.6, the model of all trials before; finder two is Claude Sonnet, another model of the same maker. Each is two helpers with eleven lands. Same tools, same [conditions](outputs/trial/conditions_finders.md), Wikipedia of 1 December 2026. They get the names of the lands and no word on what we expect or on earlier answers.

**How the answers are compared, fixed now**

- **Each of the 20 lands counts once,** however a finder splits it. It is the same if for every place of the consumer in it, by our outlines, both name the same authority as running it and the same states as claiming it. A place that a finder's parts do not name has the answer for the land as a whole.
- Whether the state that runs it is repeated under `claims` does not matter. `unknown` and `none` are answers of their own. An authority written in two ways is one. The column `sure` is told beside and changes nothing.

**Success, fixed now**

1. *Agreement:* the finders differ on **at most one** of the 20 lands. The trial passes if this holds.
2. *Right,* told beside: every quote is in the saved page; every difference from our edition is settled by a source, whoever is wrong.
3. *Cost:* written down; it stops at 15 million weighted tokens.

Nothing is mended before the result is reported to the owner, and there is no further trial without asking.

**Known limits before the start**

- Both models come from one maker and read the same encyclopaedia. A person, or a model of another maker, would be a stronger second.
- The page was mended after the first three trials with the answers for some of these lands known (David Gareja, the west of Sabah, Hamat Gader, the Korean zone). Agreement there shows that the page is clear, not that it would do as well on a land that nobody has thought of.
- With 20 lands and one difference allowed, a way of collecting that agrees on 80% of such lands passes in 7 of 100 cases, one that agrees on 90% in 39, one that agrees on 95% in 74.
- The finders are told the names of the lands. Whether they would find them is not tested.
