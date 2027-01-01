# The fifth trial: the page after D109, ten lands that turn on its new words

The plan down to "Known limits before the start" is committed before the start. The trials before it: [README](README.md), [trial-3.md](trial-3.md), [trial-4.md](trial-4.md).

**Why.** On 2027-01-01 the owner decided what it is to claim land ([D109](../../docs/decisions.md)), and the page of the fourth trial was changed by it. An agent without knowledge of the project then judged the evidence and found the condition of reproducibility met in part: shown for the page that was tried, not for the page of today. It named the smallest check that would settle it. The owner agreed to it on the same day: two new finders, two models of Claude, ten lands, at most one difference.

**Question.** Do two finders who work alone, of two different models, with today's page, give the same answer to "who runs it, who claims it" on the lands where the new words could change it?

**The page** is [process/3-short.md](https://github.com/uncovering-world/travel-regions-extraction/blob/7752404/process/3-short.md); [page-5.md](page-5.md) is the same text. The pages of `process/` are not changed until the result is written down.

**Lands,** named by that agent and not drawn by lot: Jammu and Kashmir (the union territory); Ladakh, the part that India runs; the British base areas in Cyprus; Sabah west of the Pandasan River; Pechory district; Armenia inside its borders of 1991; Belize, the mainland north of the Sibun River; of the West Bank, the Areas A and B; Gibraltar; Hatay. All ten count.

**Finders.** Finder one is Claude Opus 5.6, finder two is Claude Sonnet, one helper each, with all ten lands, in opposite order. Same tools and conditions as before ([conditions](outputs/trial/conditions_finders.md)), Wikipedia of 1 December 2026, an empty store of pages. They get the names of the lands and no word on what we expect or on earlier answers.

**How the answers are compared, fixed now.** As in the fourth trial:

- Each of the ten lands counts once, however a finder splits it. It is the same if for every place of the consumer in it, by our outlines, both name the same authority as running it and the same states as claiming it. A place that a finder's parts do not name has the answer for the land as a whole. A land without a place by our outlines is compared by the answer for the whole.
- Whether the state that runs it is repeated under `claims` does not matter. `unknown` and `none` are answers of their own. An authority written in two ways is one. The column `sure` is told beside and changes nothing.

**Success, fixed now**

1. *Agreement:* the finders differ on **at most one** of the ten lands. The trial passes if this holds.
2. *Right,* told beside: every quote is in the saved page; every difference from our edition is settled by a source, whoever is wrong.
3. *Cost:* written down; it stops at 7.5 million weighted tokens.

Nothing is mended before the result is reported to the owner, and there is no further trial without asking.

**Known limits before the start**

- Both models come from one maker and read the same encyclopaedia. No person is among the finders.
- The page was changed with the answers for several of these lands known, Kashmir and Gibraltar above all. Agreement there shows that the words are clear, not that they would do as well on a land that nobody has thought of.
- Ten lands are few. With one difference allowed, a way of collecting that agrees on 80% of such lands passes in 38 of 100 cases, one that agrees on 90% in 74, one that agrees on 95% in 91.
- A finder's session may show the names of this project's files and the titles of its last commits. The conditions tell it to leave them aside; the titles do not give an answer for these ten lands.

## Result, 2027-01-01: not passed

By land: [by_land.csv](outputs/trial-5/by_land.csv); quotes: [quotes.csv](outputs/trial-5/quotes.csv); all parts named: [finder_one.csv](outputs/trial-5/finder_one.csv), [finder_two.csv](outputs/trial-5/finder_two.csv). Names of the consumer's places are left out, and with them one quote that names such a place.

| Fixed before | Found | Held? |
|---|---|---|
| 1. Agreement: at most one of ten lands differs | **three differ, seven are the same** | **no** |
| 2. Right, told beside | All 162 quotes are in the saved copies, by the script. Finder one is as the edition on all ten lands, finder two on seven | told |
| 3. Cost | 4.87 million weighted tokens (Opus 2.24, Sonnet 2.63) | below the stop of 7.5 |

**Where they differ**

1. **Jammu and Kashmir, and 2. Ladakh (31 places together): one cause.** Both found the same kind of words: the prime minister in February 2026, "Kashmir will become a part of Pakistan"; the foreign ministry, India's "illegal occupation"; the demand for a plebiscite. Finder one took them as a claim, as D109 means it. Finder two did not. The page says in one line that a wish "to unite with it if its people agree" is no claim, and in the next that a proposal to let a vote decide does not take a claim away. It does not say which line holds for a state that calls the other's rule unlawful and also wants a vote. Both were unsure.
3. **The British bases in Cyprus (one place): who runs it.** Both say that Britain runs the bases and that Cyprus does not claim them. Finder two gives the one place, an ancient site, to Cyprus, because by the treaty of 1960 the Republic looks after the monuments. The law and the police there are British. The page asks first for laws, police and officials, and then, if they are in different hands, for "whoever's police and officials deal with the people there from day to day"; it does not say that the keeper of a site is not meant.

**The same:** the west of Sabah, Pechory, Armenia, the north of Belize, the Areas A and B, Gibraltar, Hatay. On Gibraltar and Belize both are sure; on the other five at least one is not. Parts without places differ here and there (the strips at the border of Armenia, the refugee camps in the north of the West Bank, Siachen); by the rule of comparison they do not count.

**What it means.** The condition of reproducibility (D094, D103) is not met for the page of today. The change after D109 made the page less clear on the very land for which it was made. The definition itself was understood by one finder of two. Nothing is mended yet.
