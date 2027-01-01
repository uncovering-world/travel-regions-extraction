# Asking only who holds the land and who claims it

## Question

Do people who start from nothing agree, and are they right, if they are asked two things only: **who runs this land, and which states claim it?** And do two changes of the method help:

1. searching from the general to the particular: for each country, who runs it, who claims it, is that so for every part; if not, split and ask again, until the answers are the same throughout or no place of the consumer is left inside;
2. finding apart from judging: some only collect quotes, others decide from the joined sheet ([why](../../docs/research/2026-12-30-finding-and-judging.md)).

Assumed, and **not adopted**: the draft requirements of Track Your Regions ([tried on paper](../../docs/research/2026-12-30-three-requirements-on-paper.md)), by which an edge, a front, residents and size no longer decide whether a claim is told. A claim counts if the claimant's government called the land its own in two different years of the last ten, as today (D071, D095). No profile is run and no rule changes.

**Related:** [#27](https://github.com/uncovering-world/travel-regions-extraction/issues/27), [#49](https://github.com/uncovering-world/travel-regions-extraction/issues/49); D094, D100; [from-nothing](../from-nothing/README.md).

## Part 1: the facts of runs 2 to 4, asked again. Done, 2026-12-30

`python3 experiments/per-place-questions/recount.py` reads the facts that the runs collected (kept outside git) and answers the two questions from them. No new search. `inputs/places_per_land.csv`: how many places of the consumer's catalogue lie on each land (counted by Track Your Regions' session on 2026-12-30). Result: `outputs/answers.csv`.

| The same holder and the same claimants | Lands with places | Lands without |
|---|---|---|
| Runs 2 and 3 | 21 of 22 | 16 of 29 |
| Runs 2 and 4 | 21 of 22 | 22 of 28 |
| Runs 3 and 4 | 22 of 23 | 23 of 31 |
| The two readers of run 4, before anything was joined | 26 of 26 | 27 of 30 |

- On lands with places the runs differ on one: the demilitarised zone of Korea. **Western Sahara, southern Belize, and Akrotiri and Dhekelia have the same answer in all three runs.** Run 4 lost them only by the rules about a front, an edge and a claim.
- So the two questions alone do most of the work there. Neither of the two changes of method could show much on these lands: there is almost nothing left to improve.
- On lands without places the runs still differ often: zones held by nobody, leases (is the owner a claimant?), Taiwan's claims, and claims for which one run found the second year and another did not.
- On our Akrotiri and Dhekelia the three runs agree against us: no claim by Cyprus.

**Limits.** The runs were asked with the long page, so this does not show that a short page does as well. A land counts only if both runs had judged it. All readers are the same model: agreement does not show that an answer is right.

## Part 2: the trial. Done, 2026-12-30

What part 1 leaves open is not agreement on known lands but: is anything **missing**, is the answer **right**, and does a **short page** do what the long one did.

**Countries, not lands.** The helpers get countries and the consumer's places in them, and are not told which lands we expect. 11 countries: Morocco, Belize, Cyprus, Israel, Palestine, Ukraine, Azerbaijan, India, South Korea; and as a control two of those without any dispute in our register, drawn by a program (seed 20261230 over 54 countries with five places or more: Senegal, Dominican Republic). By our tables and runs they hold about 20 lands: Western Sahara on both sides of the berm, Ceuta, Melilla; southern Belize, the Sapodilla Cayes; Northern Cyprus, the buffer zone, the British bases; the West Bank, Gaza, East Jerusalem, the Golan Heights; Crimea, the four oblasts; Karabakh; Indian-held Kashmir, Arunachal Pradesh, Junagadh; the Korean zone.

**Changed before the start, 2026-12-30.** The consumer's lists of expected places cover 37 localities of the world, and in these 11 countries four (Delhi, Seoul, Dakar, Higüey). So "no place inside" often means that nobody has looked. A part that differs is therefore written down even if it holds no place, in one line and without quotes; only the search for evidence stops there. (Proposed by the session that works out the requirements.)

**Fixed before the start:** the page for the helpers, [page.md](page.md) (its example lies outside the trial), and the list that the finders are measured against, [inputs/reference.csv](inputs/reference.csv): 29 lands, 22 of them with places. The helpers do not see the list. The words on "occupied" and on the year of a law follow [the long page](../../process/3-facts.md), so that the answers can be compared with part 1.

**What the consumer said meanwhile** (reported by that session, 2026-12-30): the requirements say what the result has to meet, and the owner still wants the way of collecting to be reproducible. D094 and D100 stand. This trial measures reproducibility on the two questions; whether that may replace the count of territories is for the owner to decide.

**Steps**

1. Two finders, each alone, go from the country to its parts by [one short page](page.md), collect quotes for and against with address and day, and then also write their own answers.
2. The two sheets are joined by a script. Two judges, who have found nothing themselves, answer each from the joined sheet alone by the same page.
3. The ready world lists (Wikipedia, Natural Earth) are looked at only after both finders have ended.

**How the effects are told apart**

| Effect | Compared |
|---|---|
| the two questions | part 1: done |
| the short page | the finders' own answers with each other, against part 1 on the same lands |
| from the general to the particular | what each finder names alone, against the list made before the start from our edition, runs 2 to 4 and the two world lists |
| finding apart from judging | the two judges with each other, against the two finders with each other: same lands, same page |

**Success, fixed now**

1. *Complete:* each finder names all but at most one of the lands on the list that hold a place; both together miss none.
2. *Agreement:* the answers of the two finders are the same for all but at most one land with a place.
3. *Right:* every quote of a claim that decides is on its page (each is opened again), and every difference from our edition is settled by a source, whoever is wrong.
4. *No invention:* no claim in the two control countries, unless its two years stand up.
5. *Finding apart from judging* is kept only if the judges agree on at least two lands more than the finders do. Otherwise it is dropped, since it adds two people to every land.
6. *Cost:* written down for each country. If the whole world by this way would cost more than run 4 (98 million weighted tokens), that is a result against it.

**What would change our mind:** if 1 fails, going from the general to the particular does not replace the world lists. If 2 fails where part 1 agreed, the short page is too short.

**Not decided, so only recorded:** armed groups that run a part of a country (a finder writes them down as holders, and they are counted apart), Taiwan's claim to mainland China, Karabakh.

**Cost, estimated from run 4** (about 0.37 million weighted tokens for each place with two readers): 8 to 12 million, 0.7 to 1.0% of the weekly limit; it stops at 15 million.

### Result of the trial

Answers by land: [outputs/trial/by_land.csv](outputs/trial/by_land.csv); the quotes: [quotes.csv](outputs/trial/quotes.csv); all parts that the finders named, also those without places: [finder_one.csv](outputs/trial/finder_one.csv), [finder_two.csv](outputs/trial/finder_two.csv); [judges.csv](outputs/trial/judges.csv); what the helpers were told besides the page: [finders](outputs/trial/conditions_finders.md), [judges](outputs/trial/conditions_judges.md). The names of the consumer's places are private and left out. The joined sheet has 41 lands.

| Fixed before | Found | Held? |
|---|---|---|
| 1. Complete: each misses at most one land with places, together none | Of the 22, finder two named all but the strip of 1949 in Jerusalem (it named Latrun, the other half of that entry); finder one named neither half. The two places there got the same answer as in our edition from both, under the West Bank and East Jerusalem | yes for the places; by name, nobody has the strip in Jerusalem |
| 2. Agreement: the finders differ on at most one land with places | They differ on **two of 41**: Belize north of the Sibun (does Guatemala claim it?) and Hamat Gader (does Syria?). In both cases the one who saw a claim marked it as not sure. On the southern half of the Korean zone they say the same and wrote it differently (whether the state that also runs the land is repeated under "claims") | **no, by one** |
| 3. Right: deciding quotes on their pages, differences from the edition settled | All 346 quotes are word for word in the copies of the pages saved that day. 84 quotes of the lands where something was in doubt were looked for once more on the live pages: 83 there, one stands in a PDF and was checked in the copy only. Differences from the edition: below | yes, but for David Gareja and northern Belize |
| 4. No invention in the control countries | Dominican Republic: nothing. Senegal: both found the same strip near Bulock on the Gambian border, without places, and wrote Senegal as claimant with one year only (2026), marked "not sure" | **not to the letter**: one year is no claim |
| 5. The judges agree on at least two lands more than the finders | Judges 40 of 41 (they differ on Azerbaijan's words about Armenia), finders 39 of 41: one more, and they had the same sheet before them. If the different way of writing the Korean zone counted as a difference, it would be two | **no: dropped** |
| 6. Cost | 8.34 million weighted tokens, 0.7% of the weekly limit: finders 2.46 (MA, BZ, CY, SN), 2.53 (IL, PS, UA, DO), 2.85 (AZ, IN, KR), judges 0.50. The finders worked on several countries at once, so the cost of one country cannot be told apart | in part |

**The world.** A rough projection only: if a country without a dispute costs what its share of quotes and searches in the trial says (about 0.2 million for two finders) and one with a dispute 0.83, the world costs 65 to 82 million (24 countries with a disputed territory that holds places, 48 with any), against 98 for run 4. It rests on two control countries.

**The trial against our edition** (the lands where they differ, or where our runs did):

| Land | Edition | Both finders | Settled by |
|---|---|---|---|
| West Bank | Palestine's; no claim of Israel | Israel claims it | the government's guidelines of December 2022, the prime minister in July 2024 and September 2025. For Areas A and B all four answers are "not sure": the words of 2025 were said in Area C |
| Four oblasts of Ukraine | a note on control only | Russia claims both sides of the front | its constitution of 2022, its government in 2025 and 2026 |
| Gaza | no answer who runs it | Hamas on the side where all the consumer's places lie, Israel behind the Yellow Line | see the sheet; the latest page about the Hamas side is of July 2026 |
| Akrotiri and Dhekelia | claimed by Cyprus | no claim | Cyprus calls the bases colonial and asks for talks; no words that the land is its own. Read again and changed in the edition on 2026-12-31: no claim |
| Karabakh | runs disagreed about Armenia | no claim | one year only (2019); the draft treaty initialled in 2025 gives up claims |
| David Gareja, the ridge | a disputed line, no territory | no claim of Georgia, not sure; **both judges: a claim** | open: words of ministers in 2020 and a map proposed in 2019 |

The list made before the start had a gap of its own: the strip of southern Lebanon that Israel holds, with two or three places. It stands in our register, and both finders found it.

**What the page left open** (from the reports of the eight helpers and the rows that differ):

1. An official map that is wider than the claim made in court (Guatemala), or that calls the land "disputed" itself (Pakistan's map of 2020).
2. Whether words without the name of the place reach it (Hamat Gader, Areas A and B).
3. "Ancestral" or "historical" land whose speaker denies a claim in the same breath (Azerbaijan on Armenia, Russia on the rest of Ukraine).
4. Who runs land where the law, the police and the control of entry are in different hands (the Korean zone, Area B, the buffer zone in Cyprus).
5. Whether a claim of one year goes into the column or only into the remark; whether the state that runs the land is repeated under "claims".

**Places are not a helper's work.** Both assigned them from coordinates and general knowledge, and in part by groups: Ledra Street stands with one finder under Cyprus, with the other in three parts. Which place lies on which land has to come from an outline and a script.

## Part 3: the second trial, with the mended page. Done, 2026-12-31

The plan down to "Known limits before the start" was committed before the start (`2ff26a0`) and is left as it was.

**Question.** Do two finders who work alone, with [page-2.md](page-2.md), give the same answer to "who runs it, who claims it" on other countries? The owner agreed to the trial on 2026-12-31, on this plan: about 11 new countries, half of them without a known dispute, the same bar, about the cost of the first.

**Countries.** Drawn by [draw_2.py](draw_2.py) (seed 20261231). With a disputed land that holds a place: Malaysia, Georgia, Russia, Serbia, Argentina, Moldova. Without a known dispute: Gambia, Romania, Albania, Mozambique, Hungary. The first draw had no limit to states and gave Mayotte, Hong Kong and others; it stands in the script with the reason why it was made again.

**What is different from the first trial:** the page; no judges (dropped by the first trial); which places lie on a land is found by a script from outlines, not by the finders. The same: two finders, the same tools and [conditions](outputs/trial/conditions_finders.md), the English Wikipedia of 1 December 2026, at most 50 pages of one site for both together. The finders are not told which lands we expect.

**How the answers are compared, fixed now**

- A land is the smallest part that one of the two names or that [the list](inputs/reference_2.csv) has, if it holds at least one place of the consumer by our outlines; the rest of each country is one land more. If a finder did not name a part, its answer for the wider land counts there.
- Two answers are the same if the same authority runs the land and the same states claim it. Whether the state that runs it is repeated under `claims` does not matter. `unknown` is an answer of its own. The column `sure` is told beside, it does not change the count.

**Success, fixed now**

1. *Agreement:* the two finders differ on **at most one** land with a place.
2. *Complete:* of the lands on the list that hold a place each finder names all but at most one, both together miss none.
3. *Right:* every quote is in the saved page, and every difference from our edition is settled by a source, whoever is wrong.
4. *No invention:* no claim in the five countries without a known dispute, unless its two years stand up.
5. *Cost:* written down; it stops at 15 million weighted tokens.

The trial passes if 1, 2 and 4 hold. If 1 fails, the points where they differ are told to the owner, and the page is not mended and tried again without asking.

**Known limits before the start.** There are fewer disputed lands with places here than in the first trial (about 12 against 22), so one difference allowed is a softer bar in per cent. The four southern Kuril Islands are the page's example and lie in one of the countries; they hold no place and are not counted. The lands of Ukraine that Russia holds were in the first trial too, asked there from Ukraine's side.

### Result of the second trial

Answers by land: [by_land.csv](outputs/trial-2/by_land.csv); the quotes: [quotes.csv](outputs/trial-2/quotes.csv); all parts that the finders named: [finder_one.csv](outputs/trial-2/finder_one.csv), [finder_two.csv](outputs/trial-2/finder_two.csv). The names of the consumer's places and the remarks that hold them are left out.

| Fixed before | Found | Held? |
|---|---|---|
| 1. Agreement: at most one land with a place differs | **23 of 23 are the same**, 10 of them with a claim of another side | **yes** |
| 2. Complete: each misses at most one land of the list with a place, together none | Of the 10 with a place, finder one has a row for each; finder two for nine, and answers Pechory in the remark and the quotes of Russia | **yes** |
| 3. Right | All 285 quotes are in the saved copies, word for word, by the script. Two answers differ from our edition; read again, the finders were right on both: below | **yes** |
| 4. No invention in the five countries | No claim of another state in any of them. Parts without places: a strip at Bulock (Senegal's words of one year only, so not in the column) and the Italian centres in Albania (run by Italy, no Italian claim) | **yes** |
| 5. Cost | 7.92 million weighted tokens (2.40, 2.50 and 3.02 for the three groups) | below the stop of 15 |

**The bar is passed.** What stands close to it, told so that nobody has to find it out:

- **David Gareja, the ridge.** The finders differ: Azerbaijan runs it, or nobody does because guards of both stand there. Both are not sure, both name no claimant. It is not counted, because no source has an outline and the consumer's point stands at the lower monastery, which both give to Georgia. Counted, it is the one difference that the bar allows.
- **How far inland the Philippine claim in Sabah reaches.** Both cut Sabah at the same river, but no source gives a line inland. Two places near the edge stand with one finder inside the claim, with the other outside, and both say they are not sure. The plan leaves places to outlines, and there is none. If this and the ridge were both counted, the bar would be missed by one.
- Between lands **without** places there are more differences: who runs Kinburn, Bukit Jeli and Međurječje; whether the owner of Baikonur stands under claims.
- 13 of the 23 lands carry no claim of another side in either answer, 11 of them a country or its rest; agreement there is easy.
- Finder two opened the index of saved pages in group C and saw some addresses that others had opened; by its own report it used none of them.

**Against our edition: both times the edition was wrong.** Settled by the sources on the same day, after the finders had ended; the edition is changed.

| Land | Edition before | Both finders | Settled by |
|---|---|---|---|
| Pechory (one place) and Ivangorod (none) | claimed by Estonia, with steps in 2019 and 2020 | no claim: words of one year only | Our step of 2020 was one sentence of the president's speech, that the treaty of 1920 is in force. The [next sentences](https://www.interfax.ru/world/693735) say that the borders of Europe after the war are no longer redrawn; three weeks later the president said that ["Estonia has no territorial claims to its neighbors"](https://tass.com/politics/1123381), and in September the [foreign minister](https://news.err.ee/1141216/foreign-minister-estonia-making-no-territorial-claims-on-russia) said the same of the government's plans. For 2019 the interior minister's words remain, which the finders had not found. One year is no claim that is kept up (D071). Nothing later was found |
| Western Sabah (four places, and two near the edge) | the whole of Sabah is claimed, though the territory was named "Eastern Sabah" | only the land of the grant of 1878, from the Pandasan River along the east coast | The Philippines showed the International Court of Justice that part on a map in 2001 ([page 47](https://web.archive.org/web/20160516042053/http://www.idfr.gov.my/images/stories/publication/2009/inside_pbp.pdf); the court's own record refuses programs and was not opened) and claim "a portion of North Borneo" in their [note of 2025](https://static.un.org/depts/los/clcs_new/submissions_files/phl1/20250319Phl1NvUn004.pdf). Against it stands their law of 1968, still in force, on "the territory of Sabah", which draws no line |

Agreement is still not correctness: neither finder found the interior minister's words of 2019 or quoted the law of 1968.

## Conclusion

Part 1: if the set is asked who holds and who claims, the runs that we have already agree on the lands where the consumer has places.

Part 2: two people who start from the country and a page of 646 words, without any world list, find the disputed lands that hold the consumer's places and give the same answer on 39 of 41 of them. By the bar set before the start that is **not yet enough**: one land too many differs. Both lie where the page says nothing, and the long page has a rule for some of these points already. Separate judges are not worth a step of their own.

It does not show that the answers are right where both finders read the same encyclopaedia, nor how the page does in countries that nobody would suspect of a dispute; two are too few for that.

**Proposed, not decided:** put the five points above into the short page, take the places from outlines, and try the page again on other countries, half of them without a known dispute. Whether agreement by places may stand for agreement on the list of territories (D094, D100) is for the owner.

**The page mended, 2026-12-31:** [page-2.md](page-2.md) answers the five points; [page.md](page.md) stays as the trial used it. Taken over from the long page: who runs land under divided control, words about a wider land. New readings, to be tried: a claim before a court is narrower than a map and wins; land that a state's own map marks as disputed is not claimed by that map; one year goes into the remark; places are assigned by a script from outlines. By the requirements page a group that wants to govern the whole country is not named (D104).

**Part 3, 2026-12-31:** two people with the mended page give the same answer on all 23 lands with places, in 11 other countries. The bar set before the start is passed. It shows that the page is reproducible for land with places where the finders are the same model with the same encyclopaedia; it does not show that nothing is overlooked. The two lands on which both differed from the edition were read again, and the edition was wrong on both.

**The third trial, 2026-12-31:** [trial-3.md](trial-3.md), six lands that nobody had been asked about; 8 of 9 parts with places the same, the bar passed with nothing to spare.

**The fourth trial, 2027-01-01:** [trial-4.md](trial-4.md), 20 hard lands drawn by a program, the page frozen, the second finder another model; 20 of 20 the same. Three of the common answers differ from the edition.

**The fifth trial, 2027-01-01:** [trial-5.md](trial-5.md), ten lands, the page after D109; three differ, not passed.

**The sixth trial, 2027-01-01, the last:** [trial-6.md](trial-6.md), seven lands, two unclear places of the page mended; seven of seven the same, passed.

## Status

Part 1 and part 2 concluded, 2026-12-30. Part 3 concluded 2026-12-31; its bar is passed. Third trial concluded the same day.
