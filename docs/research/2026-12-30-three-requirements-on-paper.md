# Three draft requirements, tried on paper

2026-12-30. Asked by the Track Your Regions session that works out the requirements ([#27](https://github.com/uncovering-world/travel-regions-extraction/issues/27)). Desk work on data that we already have, and two fresh pages on Gaza. **Nothing here is adopted, and no rule is changed.** The requirements are drafts of that session:

1. The political territories cover all land and do not overlap.
2. Under every political view each territory belongs whole to one country, or to none.
3. For every place of the catalogue, and every expected one, the set says correctly whose authorities run it and which states claim it, with evidence. A state claims it if its government called the land its own in two different years of the last ten.

And a criterion: work on a border, and checking twice, is worth it only for land where the product has a place.

The places: 25,367 of the catalogue on that day (only counts are published). Runs: [from-nothing](../../experiments/from-nothing/README.md).

## Found: three gaps of our edition by requirement 3

| Land | Places | What our edition says | What is missing |
|---|---|---|---|
| West Bank without East Jerusalem | 35 | Palestine, no claimant | Israel's claim. Runs 2, 3 and 4 each found it. Run 4's acts: the government's guidelines of [28 December 2022](https://www.jns.org/israel-news/israeli-government-guidelines-envision-settlement-of-judea-and-samaria), the prime minister on [25 August 2026](https://www.jns.org/news/israel-news/netanyahu-at-judea-and-samaria-event-this-land-will-remain-ours). By run 2's outline 16 of our places lie in Area C, which Israel runs, and 18 in Areas A and B |
| Donetsk, Kherson and Zaporizhzhia oblasts | 11 | Ukraine, no claimant; `control.csv` notes that Russia holds parts | Russia's claim (run 4 has acts of 2025 and 2026) and, for 7 of the 11 by run 4's outline, who runs the place. Luhansk oblast has no place |
| Gaza Strip | 7 | Palestine, a territory by an entry rule, no controller | who runs it: see below |

Not settled, and larger than all of these: whether Taiwan's government claims mainland China. Run 3 counted it as a claim, run 2, run 4 and our edition do not. It touches 820 places. The definition of a claim has to answer it.

Smaller: Karabakh, 15 places (runs 2 and 4 count Armenia's claim as kept up, run 3 and our edition do not); single places at borders that nobody can draw, where a place can still be claimed, such as Prasat Ta Muen Thom and Prasat Ta Krabey (Cambodia and Thailand) and David Gareja (Georgia and Azerbaijan).

Not looked at by any of our pages: land run by an armed group that claims to be the government of the same country. The definition of requirement 3 ("recognised or not") covers it. The catalogue has 33 places in Yemen, 18 in Libya, 23 in Sudan, 41 in Myanmar; how many of them lie on such land is not counted.

## The 55 by the requirements

**With places, 23.** All 23 have claim acts of two different years of the last ten in our tables, except that:

- **Akrotiri and Dhekelia** (1): our own two acts say that the president called the bases colonial, not that the land is Cyprus's, and the treaty of 1960 leaves them to Britain. By requirement 3 there is no claim. The land stays a territory: it is Britain's in the middle of Cyprus.
- **Junagadh** (5, one of them in Diu, which is not ours to count): the statement of [20 August 2020](https://mofa.gov.pk/press-releases/transcript-of-the-press-briefing-by-spokesperson-on-thursday-20-august-2020) is explicit ("The Indian occupation of Junagarh and Manavadar is illegal"). The second year is [5 September 2024](https://mofa.gov.pk/press-releases/transcript-of-the-press-briefing-by-the-spokesperson-on-thursday-5-september-2024), an answer to a question about Junagadh: "These are historic issues … Pakistan's position with respect to all disputed areas remains unchanged". It does not call the land Pakistan's. Read strictly, one year only.
- **The no-man's-lands of 1949** (4): run by Israel and claimed by Palestine, as East Jerusalem is. The two pieces need no line between them.

**Without a place, 32.**

- Three are leased (Baikonur, Guantanamo, Kwajalein): they have the owner's country under every view, so requirement 2 does not ask for them.
- 14 more hold at least one thing that a travel guide names, the land itself not counted ([importance classes](../../experiments/importance-classes/README.md)): Essequibo 21, the Kurils 13, North Eastern State of Somalia 10, Ivangorod 6, Halaib 5, Aksai Chin 5, the buffer zone of Cyprus 4, the Paracels 3, Bir Tawil 2, UNDOF 2, the Philippine-held Spratlys, Shaksgam, Abu Musa and Kafia Kingi 1 each.
- 15 hold nothing of the kind: Abyei, Al-Fashaga, both parts of Demchok, the 14-Mile Area, Gornja Siga, Ilemi, Kalapani, Karki, Koalou, Migingo, the Moldovan-held villages, the Vietnamese-held Spratlys, Tigri, the Tunbs.

If a land without a place falls back to whoever runs it, requirement 2 is broken there in the eyes of the claimant. That is so today for the claimed ones of our 120 special places as well (a consequence that D038 names).

**The 40 territories by an entry rule.** Requirement 3 needs two: Sabah (9 places, claimed by the Philippines) and the Gaza Strip. The other 38 serve none of the three; they are a matter of the travel canon.

## Does the list converge on land that matters?

| | Run 2 | Run 3 | Run 4 | Found by all three |
|---|---|---|---|---|
| Lands with places, 23 | 20 | 23 | 20 | 18, 78% |
| Lands without, 32 | 24 | 29 | 25 | 20, 63% |

Lacking with places: run 2 the no-man's-lands, Somaliland, Akrotiri and Dhekelia; run 4 Western Sahara west of the berm, southern Belize, Akrotiri and Dhekelia. So the criterion helps, but the list as we make it now does not converge on these lands either.

**Counted by place it looks different.** For each catalogue place: who holds it and who claims it, in our edition and in the run (differences of naming between a country and its dependency taken out; Taiwan's claim to China left out).

| | Run 2 | Run 3 |
|---|---|---|
| All places compared, the same answer | 24,323 of 24,450, 99.5% | 23,443 of 23,551, 99.5% |
| Places that one of the two calls claimed, the same answer | 395 of 486, 81% | 399 of 475, 84% |
| of the rest: West Bank | 35 | 39 |
| of the rest: Karabakh | 15 | – |
| of the rest: the claim is stated for the whole, not in the row (Pyongyang, Sabah, Antarctica) | 22 | 25 |
| of the rest: everything else | 19, 4% | 12, 3% |

So nearly all of it is two questions of content and one of form. Run 4 cannot be counted this way, since it has no finished land; on the 23 lands its six missing places are 6 of 232.

**Limits.** A few large lands make most of the places (Taiwan, Crimea, East Jerusalem, Kashmir), and every run finds them. The pages were mended between the runs. Agreement is not correctness: the West Bank is where three runs agree against us.

**Why run 4 lacks the three lands.** Western Sahara and Belize: wording. Both were found and their holder and claimant were right; they fell out because the page asks whether there is a front and whether every stretch of the edge is stated. Requirement 3 asks neither. For Belize the outline remains: runs 2 and 3 have the land but put 2 and 1 of its 4 places outside. Akrotiri: the definition of a claim, and run 4 is probably right.

## What the requirements would change in the rules (inference)

- **Kept:** the countries, Antarctica, two years of ten, how a claim ends, the views, outlines, one state of the world a year (rules 2, 3, 10, 11, 21 to 26).
- **Not needed any more as a reason to leave land out:** no edge, a front, no residents, 2,500 km² (rules 4 to 7 and 9; R047, R049 to R053, R058, R069, R070). Holder and claimants are then stated for a place even where no line can be drawn.
- **Who runs a place becomes a fact beside the territory** (rule 8; R048, R072): Area C, the Yellow Line and the front in Ukraine change no state's view of whose the land is, so they need no territory, but the answer for a place differs across them. This keeps D092. `control.csv` can carry it already; its outlines are missing.
- **Serve none of the three:** rules 13 to 18 (R056, R071, R073, D097, D098), except as the travel canon needs them.
- **Against accepted decisions:** D094 and D100, which make reproducibility the condition of the release; "no violation known" is a different condition. The owner has to say which holds.

## The criterion itself: objections

- **It moves with the catalogue.** 32 lands have no place today, and 14 of those outside the leases have something that guides name. A land would enter the set when somebody adds a museum. If the criterion decides about cuts, it needs the expected places too, and a rule that a land once in stays.
- **It is good for the order of work,** not for what is true: a claim on land without a place is still a claim, and the mark has to say so.
- **It does not explain the differences.** The runs differ on lands with places too, for the same reasons: a question about an edge, a front or a zone that one answer decides.

## Who runs the Gaza Strip at the end of 2026

No single authority. Israel's forces hold the land behind the Yellow Line, at first 53% of the strip; restrictions now cover 65% by the UN's OCHA ([Human Rights Watch, 15 December 2026](https://www.hrw.org/news/2026/12/15/gaza-israeli-forces-impede-aid-near-shifting-yellow-line)). In the rest Hamas dissolved its government in July 2026 to hand over to a technocratic committee ([Al Jazeera, 7 July 2026](https://www.aljazeera.com/news/2026/7/7/what-is-the-new-gaza-administration-as-hamas-dissolves-government)), but "the NCAG has yet to assume governing authority inside Gaza, and Israel has not authorized its entry", and Israel's new prime minister still speaks of ending the group's "governing control" ([Long War Journal, December 2026](https://www.longwarjournal.org/archives/2026/12/new-israeli-pm-moves-to-empower-gaza-board-of-peace-idf-reports-33-ceasefire-violations-nov-25-to-dec-22.php)). We hold no outline of the Yellow Line, so for our 7 places the side is not checked.
