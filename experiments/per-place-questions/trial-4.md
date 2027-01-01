# The fourth trial: hard lands, a frozen page, a second model

The plan down to "Known limits before the start" is committed before the start. The trials before it: [README](README.md), [trial-3.md](trial-3.md).

**Why.** After the third trial a second agent without any knowledge of the project judged the evidence from the files. Its answer: two runs of one model repeat each other, which is not yet reproducibility; by the owner's measure the condition is met in part, since the present page was mended after the last trial and nobody has tried it; most of the agreement came from easy lands; and the short page was not even named in the process. The owner agreed on 2026-12-31 to this check: two new finders, one of them another model of Claude, about 20 hard lands, at most one difference.

**Question.** Do two finders who work alone, of two different models, with one page that is not changed any more, give the same answer to "who runs it, who claims it" on hard lands?

**The page** is [process/3-short.md](https://github.com/uncovering-world/travel-regions-extraction/blob/05b6f87/process/3-short.md), now a part of the process; [page-4.md](page-4.md) is the same text. It and the other pages of `process/` are not changed until the result is written down.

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

## Result, 2027-01-01

By land: [by_land.csv](outputs/trial-4/by_land.csv); quotes: [quotes.csv](outputs/trial-4/quotes.csv); all parts named: [finder_one.csv](outputs/trial-4/finder_one.csv), [finder_two.csv](outputs/trial-4/finder_two.csv). Names of the consumer's places are left out.

| Fixed before | Found | Held? |
|---|---|---|
| 1. Agreement: at most one of 20 lands differs | **20 of 20 the same**; on 12 both finders are sure, on 8 at least one is not | **yes** |
| 2. Right, told beside | All 313 quotes are in the saved copies, by the script. The common answer differs from the edition on **3 of 20**: below | open for Kashmir |
| 3. Cost | 10.97 million weighted tokens (Opus 4.70, Sonnet 6.26) | below the stop of 15 |

**How surely.** 20 of 20 is what a way of collecting would show in half of all cases if it agreed on 97% of such lands, and in 1 of 20 if it agreed on 86%. The limits written down before the start stay: one maker of both models, one encyclopaedia, and a page that was mended with some of these lands in mind.

**Small parts without places** differ now and then: who runs the villages in the buffer zone of Cyprus, whether the north claims a stretch near Pyla, whether Pakistan's claim to Manavadar has a second year, the south-east of Arunachal Pradesh. By the rule of comparison they do not count.

**One departure from the plan.** The second half of finder two was stopped after about a minute, before it had written anything, and went on when another helper had ended, so that no more than three worked at a time.

### Where both agree and the edition says otherwise

1. **Jammu and Kashmir (with Ladakh 31 places). Both, not sure: no claim of Pakistan. Not settled; for the owner.** Pakistan does not say that the land is its own today. Its map of 2020 calls it disputed, "final status is to be decided in line with relevant UNSC resolutions"; the adviser who presented it said that it "asserted Pakistan's claim on the territory, but had in no way suggested that the region was part of Pakistan" ([Dawn](https://www.dawn.com/news/1572694)); its ministry spoke in September 2026 of "the disputed territory" and asks for a plebiscite; its prime minister said in February 2026 that Kashmir "will become a part of Pakistan". The short page says that land which a map marks as disputed is not claimed by it. That sentence is the agent's reading after the first trial, in which both finders had seen a claim; the long page does not have it. So the page led both to an answer that no traveller expects, as with Gibraltar. The question is whether a state claims land if it is a party to the dispute, disputes the other's right and wants the land, but leaves the decision to a vote.
2. **The southern half of the Korean zone (2 places). Both: North Korea does not claim it. The edition is too coarse.** It has the zone as one territory that both Koreas claim, so North Korea's view shows the southern half as North Korea's. The constitution of 2026 puts the Republic of Korea to the south of the North's land ([Yonhap](http://yna.co.kr/view/AKR20260506104300504)), and our own register says that the North gave up its claim to the South. To be mended.
3. **The ridge of David Gareja (no place by our outlines). Both, not sure: Georgia claims it.** They count the talks of 2019 on the border and its government's words of 2020 and 2021. The edition says that the claim is not kept up. Without an outline and without a place it is no territory either way; the reason and the claimants are to be mended.

**Beside the count.** Gibraltar: both see Spain's claim to the whole, as the page now says. Hatay: both see Syria's claim, and none to the three northern districts (one place), as in the third trial; the edition draws the whole province.

**Afterwards, 2027-01-01.** The Korean zone and the ridge of David Gareja are corrected in the edition's tables: North Korea is no claimant of the zone (the zone stays one, R052), Georgia's claim to the ridge is kept up. South Korea's claim to the North stands: Article 3 of its constitution is unchanged, and its ministry said in May 2026 that speaking of two states "does not at all mean recognizing North Korea as a legal state". On Kashmir the owner decided on the same day what a claim is ([D109](../../docs/decisions.md)): also to say that the land should by right become one's own and that the other has no right to keep it, whoever is to decide in the end. So Pakistan is a claimant, as in the edition. [process/3-short.md](https://github.com/uncovering-world/travel-regions-extraction/blob/05b6f87/process/3-short.md) says it now and differs from page-4.md, which stays as it was tried; the changed page was not tried again.
