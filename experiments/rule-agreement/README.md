# Do two people who follow the rules get the same answer?

**Experiment.** Asked by the owner on 2026-12-23: the rules must be so clear that a person or a model who follows them gets the same result; where two results differ, the rule is to be mended. Proposal it belongs to: [process-and-editions.md](../../docs/proposals/process-and-editions.md).

## Question

`experiments/stage1-list/run.py` decides from facts which place is a territory; the same facts always give the same answer. Chance can enter only through the facts that a person or an agent fills in. Which of these fields do two independent readers of the same guide fill differently, and does the difference change whether the place is a territory?

Profile `S1-product-v1`; rules as in force on 2026-12-23.

## What would change our mind

Written before the first run.

- **A field is clear** if both readers agree on it in at least 95% of the places. Below that its definition is rewritten and tested again, on places not used before.
- **A field does not matter as it stands** if readers differ on it and the outcome is the same every time. Then it is made simpler instead of clearer.
- **The register is wrong** where both readers agree with each other, against the register, with sources.
- **The search is the problem, not the rule,** where the readers rest on different sources that say different things. Then the guide must say which source wins or when to stop searching.

## Method

1. A random sample of the register's areas, by kind (`inputs/round1_places.csv`: a number, a name and a point, nothing else; seed 20261223). `round1_key.csv` ties the numbers to the register.
2. Two agents with no knowledge of the other's work get the places and the guide (`guides/`), nothing else, and may use the web but not this project. Each answer has its source and a quoted passage.
3. `compare.py` compares the two with each other and with the register, field by field, and applies the decision rules to each set.

Round 1 uses the definitions as they stand in [UPDATING.md](../../data/disputed-areas/UPDATING.md) and in the rules, put together in one page.

**The list of places is a step of its own** and is tested on its own. Two other agents get `guides/places1.md`, which says what counts as a place and how to search, with no list and no address. Their lists are compared with each other and with the register and the census of entry rules. Written before the run: the step is good when each list holds at least 95% of the places that made a territory in our edition, and every place that only one side has can be explained by a sentence of the guide.

In the whole run from nothing, which comes after these tests, no table is given: each step works on the result of the one before.

Limits: both readers are the same model, so they can share an error; the agents run in a session that knows the project's name, and they are told not to open it.

## Result

### Round 1, 2026-12-23: the definitions as they stood

24 places, two readers (`outputs/round1_differences.csv`).

| Field | The two readers agree | and with the register |
|---|---|---|
| kind (ten values) | 23 of 24 | 18 |
| inhabited | 21 | 14 |
| holder | 22 | 15 |
| claimants | 22 | 18 |
| pressed | 6 of 7 | 3 |
| outline | 20 | 16 |
| **territory or not** | **21** | 20 |

88% agree on the outcome; 95% was asked for. The register looks worse than it is: most of its differences are empty cells ("unknown") that both readers could fill. The three places with a different outcome, and the words that let it happen:

- *Sapodilla Cayes*: "whether civilians live there" did not say whether lighthouse keepers and rangers count.
- *Mazraat Deir al-Ashayer*: "the parties state a line" did not say whether two competing lines are a line.
- *Saudi–Emirati border*: "an official step" did not say whether an act about the sea beside the land counts.

Others that did not change the outcome this time: no rule for sources that contradict each other (Artsvashen: abandoned or settled), nor for one place held by two parties at once.

**The kind is not needed.** The rules use ten kinds, whose definitions overlap ("choose by what a person standing there would meet"). [process/3-facts.md](../../process/3-facts.md) asks plain questions instead, and [process/4-decide.py](../../process/4-decide.py) decides from them. On the register's own facts it gave the list of that day for 190 of 194 areas, and gives the list since R070 for all 194 (`against_register.py`; claims other than paper claims taken as kept up, because their acts were not collected). The four others are places taken by force where no resident is known: Ankoko Island, the Gazakh exclaves, La Güera, the Shebaa Farms. Today they are territories, because the residents test is not applied to land taken by force. Whether it should be is the owner's decision.

**Correction, 2026-12-24: this comparison proves less than it says.** `against_register.py` does not only take the other claims as kept up: it writes two years of acts for each of them itself, and gives land held in parts a value that `4-decide.py` does not know. So "all 194" shows that the two agree if those claims are kept up, not that they are. 24 disputed territories of ours were never asked. By the acts that the [run from nothing](../from-nothing/README.md) found, 21 of them pass, and Migingo, Rincón de Artigas and the Lawa headwaters do not ([audit](../../docs/reviews/2026-12-24-rules-audit.md), findings 1 and 2).

**What the readers found that the register lacks:** nothing on the Sapodilla Cayes after all. The judgment of 2026-03-19 only lets Guatemala intervene; sovereignty is still before the International Court of Justice, as the register says (corrected on 2026-12-23). Tonga is the last to have enforced its rule on Minerva Reefs (2011), where the register knows no holder.

### The list of places, 2026-12-23, first version of the guide

Two agents, each from nothing: 390 and 327 places, every row of their 13 and 11 lists accounted for (`answers/places1_*`). Matching is by name and distance (`compare_places.py`), so the figures are close, not exact.

| | Reader C | Reader D |
|---|---|---|
| Places about whose land it is (guide's questions 1 to 7) | 239 | 242 |
| of them not in the other list | 9 | 4 |
| Places with entry rules only (question 8) | 151 | 85 |
| of them not in the other list | 55 | 7 |
| Our 87 territories without an ISO entry that the list has | about 75 | about 75 |

*Whose land it is* works: 96% and 98% of the places are in both lists, and the others are three border temples listed as one or as three, or land that is demilitarised but run as usual. *Entry rules* do not work. Both readers took lists of what one nationality needs, which seldom name parts of a country; both miss Zanzibar, Easter Island, Labuan, Lakshadweep, Nakhchivan and Puntland, and one filled its list with closed towns that can never be a territory. Both also miss La Güera.

Changed in [process/2-places.md](../../process/2-places.md): entry rules are looked for country by country, and only for parts that the rules can make a territory; "taken against the will" is dropped, since such land is claimed anyway; a rule says when land is one place and when several.

That last rule does not agree with our edition everywhere: Azad Kashmir and Gilgit-Baltistan have the same holder and the same claimant and hang together, and are two territories; Jammu and Kashmir and Ladakh are in the same position and are one. One of the two must change; open.

### Round 2, 2026-12-23: plain questions instead of the kind

26 other places, two readers who got the folder `process/` and "do step 3" (`outputs/round2_differences.csv`).

| Field | The two readers agree |
|---|---|
| civilians, claimants | 19 of 20 each |
| line | 18 of 20 |
| owner, zone | 20 of 20 |
| holder | 15 of 20 |
| which claimants keep their claim up | 18 of 20 |
| rule, in force, since, unit | 5, 6, 4 and 5 of 6 |
| **territory or not** | **24 of 26** |

92%, after 88%; still under 95%. Samples of this size cannot tell the two apart; the causes can be named, and that is what counts. The outcome differed for Sool, Sanaag and Cayn (is the edge that of the claimed provinces or the front?) and for Sabah (is the rule asked about, which covers two states, or the place, which is one?). `holder` differs most, on passes and lines that each side runs in part; it decided nothing here. All are answered on the page now.

**Where both readers agree against our edition:**

- *Sakteng* is a territory with us because China's claim was counted as kept up in 2020, 2021 and 2023. The acts of 2021 and 2023 are talks about the whole border that do not name it. Our own rule (R051 as amended by D071) does not count such acts, and two talks of the same kind in 2024 and 2026 are already marked so. By the rule it is a special place. Corrected on 2026-12-23: it is a special place now. Ilemi rested on such an act too; another year was found for it (2023), and it stays.
- *Shebaa Farms*: the open question about uninhabited land taken by force, above.
- *Antarctica* and the overlapping claims there: the guide lacked a word on treaties that set claims aside; added.
- *KaNgwane and Ingwavuma*: the readers took the border of the former homeland for the edge of the claim; the page now says that the claimed land counts.

### The list of places, second version of the guide, 2026-12-23

First of two agents (H), from an empty folder: 245 places, 7 lists with every row accounted for, 249 countries checked for entry rules (`answers/places2_h_*`). Of our 87 territories without an ISO entry it has about 75, as before, but other ones: Easter Island, Jeju and Lakshadweep are found now.

- Missing: Ghajar, La Güera, Macquarie Island, Nakhchivan, Labuan, Chukotka, Zanzibar, Minicoy. Saint Helena is what remains of its entry.
- Joined with a neighbour: Gilgit-Baltistan, Penghu, Kinmen and Matsu.

Why the entry rules were missed: the guide asked for a rule for "a foreign visitor", while by R044 and R056 one nationality is enough, the state's own citizens included. Nakhchivan rests on a rule for Iranians, Minicoy for Maldivians, Penghu for citizens of China, Labuan for Malaysians. And the page about a whole country often does not name the part. Both pages of the process say so now, and the island and special units of each country are looked at one by one.

Second agent (G): 240 places, 7 lists, 249 countries. The two lists against each other (`compare_lists.py`, by name and distance, so close and not exact):

| | G has, H has it too | H has, G has it too |
|---|---|---|
| Whose land it is | 194 of 206 (94%) | 202 of 217 (93%) |
| Entry rules only | 25 of 34 (74%) | 26 of 28 (93%) |

Read by eye, about a third to a half of the first row's differences are the same place under another spelling, or Antarctica cut into sectors in different ways; without them it is about 96 to 97%. The page had no word on treaties that set claims aside when these two began; it has now.

**Found in our edition:** Zanzibar rests on its "own immigration checks on arrival from the mainland", which no source in the register supports. What is sourced is an insurance, and by R056 (5) payments do not separate. Looked for on 2026-12-23: Wikivoyage's page on Zanzibar says that a passport is needed "even if you come from mainland Tanzania"; the Immigration Act extends to both parts alike. Open until a better source is found.

### The list of places, third version of the guide, 2026-12-23

First of two agents (J), from an empty folder: 270 places, 8 lists with every row accounted for, 249 countries checked (`answers/places3_j_*`).

81 of our 87 territories without an ISO entry are in it as places of their own (93%, after 86%), Zanzibar, Puntland, Chukotka, Macquarie Island and Ghajar among them. Matches by name were read by eye.

- Missing: La Güera, Nakhchivan, Labuan.
- Joined with a neighbour: Gilgit-Baltistan with Azad Kashmir, Penghu with Taiwan, Minicoy with Lakshadweep.
- Not done as the page says: the search per country was made for about 25 countries only, because the search engine refused the program.

Second agent (I), also from an empty folder: 344 places, 6 lists, 249 countries (`answers/places3_i_*`). Of the 87 territories only La Güera and Nakhchivan share no name with a place of its list; Labuan is there. Not read by eye as J's was. It used four helpers and searched for every country.

| The two lists against each other | I has, J has it too | J has, I has it too |
|---|---|---|
| Whose land it is | 221 of 232 (95%) | 216 of 224 (96%) |
| Entry rules only | 48 of 112 (43%) | 43 of 46 (93%) |

*Whose land it is* has reached the goal. *Entry rules* have not, and the reason is one question the page does not answer: does an uninhabited island that is closed, or open by permit only, as a nature reserve count? I listed about 40 of them, J a handful. Our edition has three uninhabited places on entry rules alone: Macquarie Island, Clipperton Island and Jan Mayen. Decided on 2026-12-24, see below. Smaller open points: rules for "everything but the capital", and one rule over many units.

**Found, and unknown to our census of entry rules:** the Kermadec Islands, the Prince Edward Islands, Iwo Jima, the Desertas Islands, the Tiwi Islands, Groote Eylandt, Oecusse, Isla Apipé, the outer atolls of the Marshall Islands. Checked against R056 on 2026-12-23; none is a new territory:

- *Oecusse*: British travel advice asks for a separate visa only when coming overland, at the Wini border checkpoint, that is after leaving the country through Indonesia. It names no rule for the ferry or the plane.
- *Tiwi Islands*, *Groote Eylandt*: permits of the land councils for Aboriginal land. On Groote Eylandt three communities, public roads and the mining lease are free. The Tiwi permit is Australia's general system for such land, not a rule written for the islands (R056, item 6); this reading is ours.
- *Isla Apipé*: one sentence in Wikipedia; the newspaper article it cites is gone and its title speaks of teachers. No other source found.
- *Outer atolls of the Marshall Islands*, *outer islands of Tuvalu*, *the four states of Micronesia*: one rule over many units, known from guides for yachts or, for Micronesia, from British travel advice (immigration is cleared on domestic flights too). Q015 is open on such rules.
- *Kermadec, Prince Edward and Desertas Islands, Iwo Jima*: nobody may land without a permit, and no ordinary residents are described. See closed uninhabited islands, below.

**Closed uninhabited islands.** Reader I listed 44 places that are closed or open by permit for everybody as a reserve or military land. Our edition has three such: Macquarie Island, Clipperton Island, Jan Mayen. The rule has to treat all alike. Within 40 km the catalogue of Track Your Regions has a place on six of the islands (Macquarie, Cocos Island, Auckland, Antipodes, Snares, Aldabra), and none at Jan Mayen, Clipperton, Kermadec or the Prince Edward Islands. **Decided on 2026-12-24 (D091, R071):** land where nobody lives does not become a territory by its entry rule, if the base substrate lets it be cut out later. Looked up in GADM for the three and for the islands found by the readers: the three are whole units; the others that GADM draws are islands and so separate pieces. No piece was found at the coordinates given for the Prince Edward Islands and the Northwestern Hawaiian Islands, and a few coordinates lie nearer to another island. The pages of steps 2 and 3 and the script of step 4 say so now; no reader has tried the new wording.

**Azad Kashmir and Gilgit-Baltistan** stay two territories (owner, 2026-12-23). They have the same holder, claimant and views, and readers who start from nothing join them; joining them here would be work that the travel canon probably undoes. Such a difference in division is not counted as a disagreement.

**Zanzibar** stays, with weak evidence: several travel guides describe an immigration check on arrival from the mainland, others say that none is needed, and no official text was found. The insurance does not count (R056, item 5), and by British travel advice the mainland asks for one too.

**Found by a reader of step 3 (L):** Armenia's prime minister said in August 2026 that Karki, Barkhudarli and Yukhari Askipara are Azerbaijani and Artsvashen Armenian, by the principle both sides agreed on (caliber.az, 2026-08-20). Done the same day: a holder that says it does not claim the land is no party to it (`inputs/holder_does_not_claim.csv`), and Armenia's view of Karki is Azerbaijan (`data/state-positions/positions.csv`). Artsvashen is unchanged: Armenia counts it as its own. An exchange was proposed in October 2026; no agreement was found.

### Round 3, 2026-12-23: the corrected page

26 places not used before, two readers (`outputs/round3_differences.csv`). **Territory or not: 26 of 26.** Holder 17 of 18, claimants 16, civilians 15, line, owner and zone 18; rule, in force and unit 8 of 8, since 5 of 8. The goal of 95% is reached on this sample; with 26 places the true share may still lie some points lower.

Against our edition both readers differ on La Güera and the Gazakh exclaves (uninhabited land taken by force, the open question above) and on the Tort-Kocho road, a neutral strip that the script took for unclaimed land; a zone is now asked for before that. Taiwan and the Chagos Archipelago are territories in the edition as ISO entries.

**Whose land a special place is drawn with.** "With its holder" (R051) fails where the holder does not claim the land itself: Mauritania holds La Güera and says it has no claim to it, Armenia holds the Gazakh exclaves and its prime minister calls them Azerbaijani. The script now says (`drawn_with`): the holder, if it says that the land is its own; else the only claimant; else the neighbouring territory that the same states claim. Adopted the same day as R070 (D090), together with the answer to the open question: uninhabited land taken by force is a special place like any other. On the 24 disputed places of rounds 2 and 3 that are no territories it gives the same answer for both readers wherever both name one holder.

### Round 4, 2026-12-24: the page after the run from nothing

38 places chosen because the run from nothing had read them differently from our edition, or because they are hard; two readers for the 20 about whose land it is, two others for the 18 about entry rules.

| | Same outcome |
|---|---|
| Whose land it is | 19 of 20 |
| Entry rules | 17 of 18 |
| **Together** | **36 of 38 (95%)** |

Where one reader divided a place between its holders and the other did not (Beyul, Sool), the outcome was the same, and it is counted once. In the entry rules all values of `rule`, `in_force` and `unit` agree; only `since` differs.

The two differences and what was done:

- *Gaza Strip east of the Yellow Line*: is a part of a detached strip, cut by a moving front, a "detached" unit? The rule on entry is made for the whole strip. The page now asks for the rule of the whole piece, in a row of its own.
- *Savanes (Togo)*: one reader found no page older than a year with the permit, the other found the case of an aid worker of August 2023. The page now asks for two searches, one in the language of the country, and has them logged.

Two more words were made plain although the readers agreed: a check at the border between all parts of a country counts, and a model law that many councils apply is a rule for a kind of place. By the second the Torres Strait Island Region would be no territory, against both readers here. No reader has tried these words.

**When does a claim end?** (Decided on 2026-12-24, D093: by an explicit act, or when its steps are out of the ten years; so both readers were right, and Hatay is in the list.) Both readers keep Syria's claim to Hatay (acts of 2018 and 2021), although all acts are of the government that fell in December 2024 and the school books of the new one show the province in Turkey (Türkiye Today, 26 October 2026, on a report by IMPACT-se). By D068 only an explicit act in force ends a claim. Our register called the dispute resolved, which D068 did not support; it is corrected.

### Round 5, 2026-12-26: the page after run 2 from nothing

Written before the readers start. 35 places: those where run 2 and our edition differ, and three neighbours of theirs (Sool, Ivangorod, and Akrotiri and Dhekelia as two rows). Two readers who know nothing of each other, of us or of run 2 do step 3 for all 35 on the pages as of today; both have the whole `places.csv` of run 2 with the column `doubt` emptied, a row for Labuan added, and question 6 added to Akrotiri and Dhekelia. The choice is hard on purpose, so the share of agreement says nothing about the whole set.

- **The words are good enough** if both come to the same outcome for at least 33 of the 35, and `line` has the same answer everywhere except where the two found different sources.
- **Not good enough** if one field has three or more differences that come from its words.
- Facts on which both agree, and whose quotes are found on their pages, go into our register, whatever they do to the list.

**Result: not good enough.** The same outcome for 26 of 35 (`answers/round5_a.csv`, `round5_b.csv`). `line`, the word that had caused most differences in run 2, has the same answer for all 20 places that were asked it.

| Place | Difference | Cause |
|---|---|---|
| Kafia Kingi, Dubăsari villages | statements of the claimant found or not | words of `act`: when does a statement about a wider land count? |
| Siachen | does anybody live there | the page asks for the whole piece; one reader answered for the glacier alone |
| Nagorno-Karabakh, Mergui | `unit` | the rule reaches into parts of units, or leaves whole islands free: the page did not say what then |
| Socotra | `rule` | the visa of the island is an offer beside the ordinary one; the page says `none`, one reader passed over it |
| Artsvashen, Orange River | does anybody live there | one reader found a newer or a better source |
| Dahlak | `since` | one reader found an older source |

Six come from words, three from what was found. Mended the same evening: the paragraph on one piece says when to look at the neighbouring rows, and `3-check.py` lists rows that may belong together and differ; `act` says when a wider land counts; `unit` says what is left out; `rule` begins with the question that decides Socotra; possessions are compared with their own state.

### Round 6, 2026-12-26: the mended words once more

Written before the readers start. 25 places: the nine above; 13 drawn at random (seed 20261226) from the 36 places outside round 5 for which run 2 noted another possible answer in one of the fields `civilians`, `act`, `claimants`, `zone`, `rule`, `unit`, `people`; and three pieces of land held by Israel beside zones and lines, because the paragraph on one piece is new. Two new readers, everything else as in round 5.

- **Good enough:** the same outcome for at least 23 of 25, and no field with more than one difference that comes from its words. Then run 3 starts on these pages.
- **Not good enough** otherwise: the word is mended again.

**Result: not good enough.** The same outcome for 20 of 25 (`answers/round6_a.csv`, `round6_b.csv`). Of the nine places that differed in round 5, seven now have the same outcome; Nagorno-Karabakh has it for two different reasons (one reader found acts of Armenia in one year, the other in two). Of the 13 drawn at random, ten; of the three held by Israel, all.

| Place | Difference | Cause |
|---|---|---|
| Siachen | is the claim kept up | words of `act`: does "forcibly occupied by India" say whose the land is; and acts were looked for the glacier alone, not for the piece |
| Jebel Megeinis | `line` | words: one reader took the two national outlines for the edge without having seen them at this place. Joda and Debba el-Fukhar differ in the same way, without a different outcome |
| Orange River | does anybody live there | one reader found a report of a family there; the other concluded "no" from the course of the river |
| Kurdistan Region | `rule` | one reader answered for foreigners only, the other found the rule for Iraqis from elsewhere |
| Thmor Da | does anybody live there | words: people who were driven out in the last year |

Mended: an act for one part of a piece counts for all of it, and "occupied" counts where the claimant's own law or map has the land; an outline is an edge only if it was seen at the place; people who cannot go back do not live there; `no` for residents needs a source that says it, and `unknown` needs two searches, which `3-check.py` asks for; `rule` is asked twice, for foreigners and for the state's own citizens.

### Round 7, 2026-12-27: once more, 20 places

Written before the readers start. The five places above with Joda, and 14 drawn at random (seed 20261227) from the 23 that are left of the 36. Two new readers, one after the other; everything else as before.

- **Good enough:** the same outcome for at least 18 of 20, and no field with more than one difference that comes from its words.
- **Not good enough** otherwise.

These places are the doubtful ones of run 2, so the share says how the words work and not how well two whole runs would agree.

**Result: good enough.** The same outcome for 18 of 20 (`answers/round7_a.csv`, `round7_b.csv`), the least that was asked. `rule`, `who`, `unit`, `claimants`, `zone` and `owner` have the same answer everywhere.

| Place | Difference | Cause |
|---|---|---|
| Jebel Megeinis | `line` | one reader found a small overview map with both lines, the other found none. At Joda the same map makes the same difference, without a different outcome |
| South Georgia | does anybody live there | one reader found two officers with their spouses on a page without a date, the other a dated page that names employees only |

Whether `line` meets the second condition depends on the count: it has two differences. Both come from the map that only one reader found, so they are counted as a matter of sources. The words are made clearer all the same: a map must be good enough to draw the place from, and a dated source wins over one without a date.

South Georgia would have become a territory in both cases: its largest island has 3,537 km² on the base map of run 2, more than the 2,500 km² of rule 9. Nobody had measured it, and `4-decide.py` called it small. The script now says "not measured yet", `8-build.py measure` measures such entries too, and `build` stops until the area is entered.

### Round 8, 2026-12-27: other words, another model, and places whose answer is known

Written before the readers start. All readers so far were the same model with the same page, so they may have understood an unclear word alike ([note](../../docs/research/2026-12-27-agreement-between-readers.md)).

**First, a reader who does not answer.** One helper looked for sentences of `process/3-facts.md` that two careful people can read in two ways. It found 25; four contradict another sentence of the page, and one, "a judgment that binds the claimant", said something else than the decision it comes from (D068: a ruling that the claimant accepts). All are mended; where the rules did not decide, the reading nearest to the words was taken. Our edition stays the same with the mended words, as far as its tables show the facts (327 of 327).

**Then three readers**, one after the other or two at a time, who know nothing of each other or of us:

| Reader | Page | Model |
|---|---|---|
| a, b | as it stands | the one used so far (Opus) |
| c | the same content in other words and another order | another one (Sonnet) |

**Places** (`inputs/round8_places.csv`): 24 real ones from the table of run 3 that no reader of rounds 5 to 7 had: 14 drawn from those with a question of whose land, 6 from those with an entry rule, 4 from those that run 2 and run 3 decided differently (seed 20261228). So for the first time most of the sample is drawn blindly. And 10 invented ones with a file of invented sources each (`inputs/round8_dossiers/`), whose right answers are fixed beforehand (`inputs/round8_expected.csv`); they are written to hit the mended sentences.

- **Good enough:** a and b come to the same outcome for at least 23 of the 24 real places; c agrees with a, and with b, for at least 22; every reader has the expected outcome for all 10 invented places; and no field has more than one difference that comes from its words. Then the whole run with two readers for each place starts on these pages.
- **Not good enough** otherwise: the words behind the differences are mended and tried on other places.
- Where a and b agree and c differs, the cause is looked up in c's `doubt` and sources: the words, the model or the search. The round changes words and model together, so without that look it cannot tell them apart.

`python3 experiments/rule-agreement/compare_readers.py round8 --readers a b c --day 2026-12-27`

**Result: not good enough.** Real places with the same outcome: a and b 20 of 24, a and c 18, b and c 18 (`answers/round8_*.csv`, `outputs/round8_differences.csv`). Of the 20 drawn blindly: 18, 14 and 16. On the invented places a and c were right in 9 of 10, b in 10. The one is a mistake of the file, not of the readers: the treaty for Port Osk names an annexed map that the file does not contain, and `unknown` is what the page asks for then.

| Place | Difference | Cause |
|---|---|---|
| Nagorno-Karabakh | is Armenia a claimant | search: a found no word of its government, b and c found the prime minister's of 2019 and 2020. Words: nothing told a to look for the act that ended an old claim |
| Abu Musa | `stated` | search: a and b opened the map of 1971, c did not find it |
| Pohnpei, Chuuk | `since` | search: b found no source older than this year |
| Croatian land east of the Danube | is the claim kept up; does anybody live there | words: does a statement about the line count for the land behind it? Search: a source of 2010 that names residents |
| Ingwavuma | `stated` | words: which land is meant, the town, the district or the whole claim? |
| Foulness | `unit` | words: the rule is that of a military range larger than the island |
| Guernsey | `rule` | words: is a limit of 90 days for everybody a limit of stay, if a permit to live there lifts it? |

- On the same dossiers all three understood the page alike, on the open web they did not. So four of the eight differences come from what one of them did not find, and no wording mends that.
- c, with other words and another model, differs from both others more often than they do from each other, as was to be expected; its own differences come from the search or from words that a and b had also noted in `doubt`. No case was found where the reworded page itself was understood differently.

**Mended.** The words named above, and 17 smaller ones that the helper who reworded the page had found. And the step itself: two readers for every place and a third who settles what they do not agree on ([3-settle.md](../../process/3-settle.md), `process/3-join.py`). On the tables of this round 9 to 17% of the answers would go to the third.

### Round 9, 2026-12-27: two whole teams

Written before the readers start. What has to be reproducible is now the result of a team, so two teams are compared: each has two readers and a third who settles. They know nothing of each other.

| Team | Readers | Third |
|---|---|---|
| 1 | Opus, Opus | Opus |
| 2 | Opus, Sonnet | Opus |

All have the page as it stands: round 8 did not show that other words of the same page lead to other answers. The two models stay in, because a and b were closer to each other than to c.

**Places** (`inputs/round9_places.csv`): 24 of the table of run 3 that no reader of rounds 5 to 8 had, 16 with a question of whose land and 8 with an entry rule, all drawn blindly (seed 20261229); and the invented places of round 8, with the map for Port Osk put in, and Guernsey, Foulness, Ingwavuma and Nagorno-Karabakh once more, to see whether the mended words hold. These four and the invented ones are counted apart.

- **Good enough:** the two teams have the same outcome for at least 23 of the 24 new places (95.8%), both are right on all 10 invented ones, and no two differences come from the same words. Then the whole run starts.
- **Not good enough** otherwise.

`python3 experiments/rule-agreement/compare_readers.py round9 --readers t1 t2 --day 2026-12-27`

**Result (2026-12-27): good enough, exactly at the bar.**

| Compared | 24 new places | 4 old hard ones | 10 invented, right |
|---|---|---|---|
| **team 1 – team 2** | **23** | 4 | **10 and 10** |
| t1a – t1b (Opus, Opus) | 24 | 4 | 10 and 10 |
| t2a – t2b (Opus, Sonnet) | 22 | 2 | 10 and 10 |

All three conditions are met: 23 of 24, all invented places right, and with a single difference no two can share their words. In the 23 the two teams give the same reason too, not only the same outcome.

- **The one difference, Bhasan Char** (Bangladesh): both found that a permission is needed. Team 2 has a visitor's account of October 2023, so the rule is in force; team 1 found nothing newer than January 2021 and wrote `unknown`, which makes it a special place with the mark "little information". A matter of search.
- **What the third is good for:** t2b was alone with its answer on Savanes and Guernsey, and the third of team 2 put both right from the sources; the teams agree on all four old hard places, the readers did not. The third had 12 answers of 9 places to settle in team 1, 32 of 13 in team 2.
- **Single answers still differ** where the outcome does not: `civilians` in 3 of 21 places, `claimants` in 2, `stated` in 2, `unsettled` in 1, `since` in 3 of 10. In another year such an answer may decide.
- **What it does not show.** 23 of 24 is 96%, with a 95% interval of about 80 to 99%: the whole set may agree less well. The bar was met with nothing to spare. The teams started from the same table of places, so step 2 (finding the places) is not tried here. All readers are Claude models. For Drey Valley both teams wrote `split` where our expected `holder` was one side; by the letter of the page `split` is right, the outcome is the same.
- **Cost:** in tokens weighted by price about 6.4 million for each reader of 38 places and 1.6 million for each third; run 3 as a whole was 64 million. With two readers and a third, run 4 comes to about 130 million, twice run 3.

**Mended after the round:** the words that the two thirds noted ([team 1](guides/round9_t1_defects.md), [team 2](guides/round9_t2_defects.md)): what kind of statement makes a claimant, which treaty ends a claim, `permit` when nobody tells who can get it, a third search for newer sources of a rule, what does not show the year of its beginning, `split` with a small foothold, open maps. No reader has tried these words yet.

### Round 10, 2026-12-27: finding the places with entry rules

Written before the searchers start (the owner's word for it: 2026-12-27). Rounds 5 to 9 gave the readers a ready table of places. 12 of the 26 causes of run 3 lie before that, in question 6 of [2-places.md](../../process/2-places.md): which parts of a country are entered under a rule of their own. The page was mended after run 3 (every part whose page speaks of a rule is written down; what is left out needs a reason) and nobody has tried it.

Two teams of two searchers. Nobody knows of the others. What a team has found is what at least one of its two has in `places.csv`: step 3 judges the rest, a place that is missing here is lost for good.

| Team | Searchers |
|---|---|
| 1 | Opus, Opus |
| 2 | Opus, Sonnet |

**Countries** (`inputs/round10_countries.csv`): all 38 in which our edition or a run had a territory by an entry rule, and 24 more drawn blindly (seed 20261231), mixed; the searchers are not told which is which.

**What is compared.** 48 places known to count (`inputs/round10_known.csv`: 40 of our edition, 8 of run 3 alone), 27 of class 1 and 21 of class 2 of [importance-classes](../importance-classes/README.md). Added to them: every new place that only one team has, if by the page of step 3 and `4-decide.py` it is a territory (looked up afterwards, by me). The ten places that only runs 1 or 2 took for territories, under older words, are counted apart. A place counts as found if a row names this land, or a larger or smaller piece under the same rule; this is judged by hand and written down (`outputs/round10_found.csv`).

- **Good enough:** the teams differ on at most 1 place of class 1 and at most 2 of class 2 (the bars of importance-classes, 95% and 88%), and no two differences come from the same words. A place that both teams miss is no difference, but is named.
- **Not good enough** otherwise: mend the words and the way of searching, then try again.
- **Also looked at:** whether two searchers find more than one. If each alone would do as well as a pair, the pair is not worth its price. The process has one searcher for step 2 today.

**What it cannot show:** the questions 1 to 5 (whose land); countries where nobody has ever found such a place are only 24 of 211.

**Result (2026-12-27): the numbers are met, the third condition is not. Not good enough by the letter; the page is mended.**

| | Team 1 – team 2, the same | Allowed to differ |
|---|---|---|
| class 1, 27 known places | **26** | 1 |
| class 2, 21 known places and 1 new | **20** | 2 |

| Found of the 48 known | Opus (t1a) | Opus (t1b) | Opus (t2a) | Sonnet (t2b) | Team 1 | Team 2 |
|---|---|---|---|---|---|---|
| | 43 | 38 | 45 | 33 | **45** | **45** |

- **A pair is worth its price.** Two single searchers have the same for 36 to 44 of the 48 places, the two teams for 46.
- **The three differences.** *Khartoum*: only team 2 read "the requirements for each state are different" as a rule for each of the 18 states of Sudan. *Sokh* (an exclave of Uzbekistan) and *Rodrigues* (an autonomous island of Mauritius, new; immigration officers check passports on the flight from the main island, by [travellers of May 2024](https://flight-report.com/fr/report/67773/air-mauritius-mk127-port-mathurin-rrg-port-louis-mru/) and [January 2025](https://flight-report.com/fr/report/75146/air-mauritius-mk127-port-mathurin-rrg-port-louis-mru/)): only t1a found them.
- **Sokh and Rodrigues have one cause.** All four had opened or could open the encyclopaedia's page, which says nothing. t1a alone then searched for the part by its name; the page did not ask for it. The same search gave it Dahlak, which team 2 lacks as well (one of the ten counted apart). The search that the page does ask for, one for each country, showed the pages that tell of them to nobody.
- **Both teams miss two.** *Nagorno-Karabakh and the districts around it*: all four left it out as "districts on the mainland", but in Azerbaijan the districts are the units of the first level. *Bhasan Char*: the page about it speaks only of refugees who may not leave.
- **Of the places that one team alone has,** about 50 (17 of them states of Sudan), I judged by the words of step 3 from the pages the searchers gave, with a few searches of my own; no reader has gone through them: most are no territory, because the rule has ended (Phú Quý, Cồn Cỏ, Changdao), belongs to a border zone (Kolguyev, Vaygach, Seskar), concerns only residents of the other side (Torres Strait), or nobody lives there. For Sokh the only source is of 2021, so by today's words it is a special place with the mark "little information"; it counts as a difference all the same, as written beforehand.
- **What it does not show:** the questions 1 to 5; whether the mended words work. That step 2 agrees says nothing yet about the facts found afterwards.
- **Cost:** 11.7 million weighted tokens for the four searchers, about 0.7% of the weekly limit by our conversion; with preparing and comparing about 0.9% by the count of the whole session. The forecast for run 4 (8 to 8.5%) leaves out the same things and may come to 10 or 11%; 70 to 91 searches for each searcher.

**Mended after the round** in [2-places.md](../../process/2-places.md): a silent page is no answer, and which parts are searched for by name; a first-level unit counts also if it is called a district; three governments' advice where permits are needed between parts; a rule that by its page has ended is left out (all four asked how far back "old" goes); two searchers for question 6, and what one finds is kept. The searches by name have to be counted into the 4,000 of the README before run 4.

**How the differences are counted.** Among the 48 known places there are two (Khartoum, only team 2; Sokh, only team 1), so 46 agree. Rodrigues (only team 1) is the third; it was not known before and stands beside the 48.

**Proposed next:** one new pair with the mended page (about 0.5% of the weekly limit with the comparing). The words were mended by what happened in these 62 countries, so trying them there again would be a trial on known answers. Therefore 56 countries drawn blindly from the 187 that round 10 did not have, and 6 of the old ones only to see whether the mended words are followed (Azerbaijan, Bangladesh, Eritrea, Mauritius, Sudan, Uzbekistan), counted apart. In the new countries no run has found a territory by an entry rule, so there is no list to compare with: what counts is how much each of the two finds that the other lacks, and from that how much both may have missed. If such places are as rare there as we think, the trial can show a gross gap, not a percentage.

## Status

Rounds 5 to 7 tried the pages after run 2; the last one was good enough, and run 3 from nothing followed. It did not reach the 95% asked for. Round 8 showed why: one reader overlooks sources, and some words were open. Round 9 tried the mended page with two whole teams of two readers and a third: good enough (23 of 24 new places, all 10 invented ones right). Round 10 tried step 2: two teams agree on 46 of 48 known places with entry rules, but two of the three differences had one cause; the page is mended. Proposed next: one new pair on the mended page, then run 4 from nothing; both on the owner's word. Steps 1 to 3 have been through four rounds. Facts, and the places about whose land it is, have reached 95%; entry rules have reached it for given places (17 of 18), and finding the places with entry rules (step 2) is close to it for a pair of searchers. The pages of steps 5 to 8 and the script `process/8-build.py` are written and not tried by a reader yet.

The script was tried on a world-sized map on 2026-12-23: the finished display map as the base, 89 of our own outlines, `measure` in 38 seconds. 37 of the outlines could be compared with the areas in the package; 29 agree within 2%. The base map already holds the finished set, so some outlines find their land gone or under another code (17 are reported as having no land; Bir Tawil, Gornja Siga, Lawa and Western Sahara come out near zero). The other four differ by 3 to 15% and were not looked into. It shows that the script copes with the size, not that a set built from nothing is right.
