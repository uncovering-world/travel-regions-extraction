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

## Part 2: the trial. Running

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

## Conclusion

Of part 1 only: if the set is asked who holds and who claims, the runs that we have already agree on the lands where the consumer has places. A proposal, not a decision about any rule.

## Status

Part 1 concluded. Part 2 running since 2026-12-30, with the word of the owner ("Пробу одобряю").
