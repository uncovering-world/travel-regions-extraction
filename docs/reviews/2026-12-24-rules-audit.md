# Audit of the rules of the political territory set, 2026-12-24

> **Status: input, not adopted.** Written on 2026-12-24 by an agent that had not taken part in the work, asked for after D094. Nothing in it is a decision; its proposals wait for the owner or for a check. Scripts under `~/.cache` are not kept.
>
> Checked afterwards by the main session, by reading the code: findings 1 and 2, and what `run.py` does with `kind` (3). Finding 1 needs one addition: 24 of our disputed territories were never asked whether their claim is kept up, and by the facts of the run from nothing 21 of them pass; only Migingo, Rincón de Artigas and the Lawa headwaters do not. The other findings are not checked one by one.

Independent, read-only. Repository at 00f4909. (a) = `docs/spec.md` + `experiments/stage1-list/run.py` + tables; (b) = `process/`.
Scripts used: `~/.cache/ctr-from-nothing/audit/honest.py`, inline runs of `4-decide.py` on the facts of run 1 and round 4.
**V** = verified in files or by running code. **S** = suspected or inferred. No web source was opened; no fact about the world was checked.

## Verdict

The condition of D094 is not met, and another run cannot meet it as things stand: (a) and (b) are two different rule sets. The evidence that they agree ("all 194 areas", `experiments/rule-agreement/README.md:58`) comes from a script that supplies the missing answers itself (finding 1). `4-decide.py` as a function of its facts is deterministic and has no names in it. The trouble is which facts it is given, and that the edition is not made with it.

With today's `4-decide.py` on run 1's facts: 68 of our 89 territories without an ISO entry come out (Hatay and nine others have no row in `matches.csv`; crediting the ten added later gives the project's own 78), and 34 territories come out that `matches.csv` ties to nothing of ours; 9 of those 34 were added to our list afterwards. (V. Run 1's facts were collected under older words.)

---

## Ranked findings

### 1. The equality check of (a) and (b) is made true by its own defaults [V, critical]
`experiments/rule-agreement/against_register.py`:
- `years = acts[i] if kind == "paper_claim" else [str(YEAR), str(YEAR - 1)]`: invents two years of acts for every claim that is not a paper claim.
- `"holder": [c.get("holder") or "none"]`: passes the raw text `split:CN IN`, which `4-decide.py:104` (`one("holder") == "split"`) does not recognise.
- `if kind == "islets_for_maritime_zone" and not others: f["claimants"], f["act"] = ["YY"], ...`: invents a claimant.
- `" ".join(others) or "-"`: avoids the value `none`, which would make territories of land with no recorded claimant.

Without the invented acts, **23** areas that are territories in the edition become `no`, "the claim is not kept up": Abkhazia, Akrotiri and Dhekelia, Artsvashen, Crimea, Demchok, East Jerusalem, Ghajar, Golan, Kafia Kingi, Kalapani, Karki, Kinmen and Matsu, Kosovo, Lawa, Migingo, Northern Cyprus, Paracel, Rincón de Artigas, Somaliland, South Ossetia, Spratly, Tigri, Transnistria. With `split` passed properly, Demchok and Spratly are `no` for a second reason. (That the repository holds no acts for them does not mean there are none: run 1 found them for most.)
**Mend:** export the register to a `facts.csv` in the format of step 3, run `4-decide.py` on it, and make that the edition. Delete the decisions in `run.py`. One decider, no equality test needed.

### 2. "Is the claim kept up?" is asked of every claim in (b), of paper claims only in (a) [V, critical]
- (a) `run.py:205` `elif kind == "paper_claim" and lives == "yes" and not pressed(...)`; `spec.md:466` "a **paper claim** with resident civilians is a political territory only if the claimant has pressed it". Inhabited line disputes (`run.py:189`), islets (`:207`), land taken by force and breakaway states (`:256`) are never asked. In the edition 24 of the 52 `area/` territories have a claimant, are no zone, and have no row in `steps.csv` (the 23 above and Western Sahara).
- (b) `4-decide.py:106,112`: everybody is asked.
- Outcome differs already: run 1 found only one year for Migingo and Rincón de Artigas and none for the Lawa headwaters. All three are territories of ours.

**Owner must choose:** ask all, or not. Asking all is the rule without a "kind". Then acts for the 24 must be collected, and Migingo, Rincón and Lawa may go.

### 3. The ten "kinds" decide outcomes in (a) and do not exist in (b) [V, critical]
`run.py:21-23,166-259` branches on `kind`. It is a judgement: `data/disputed-areas/UPDATING.md:110` "When an area fits two kinds, choose by what a person standing there would meet". Our own readers agreed with the register on 18 of 24. What a kind changes on equal facts:

| kind | effect in (a) |
|---|---|
| `paper_claim` | must be pressed; the others need not be |
| `no_agreed_boundary` | never a territory (`run.py:196`), inhabited or not: Mazraat Deir al-Ashayer |
| `resolved_recently` | never a territory, recorded claimants ignored (`run.py:200`): Oyster Pond, whose own row says "the Netherlands had still to ratify" (`claims.csv:145`): by D068 a treaty not in force ends nothing, the mistake that D093 corrected for Hatay. No territory follows, since no residents are recorded |
| `islets_for_maritime_zone` | a territory without any claim being asked for (`run.py:202-210`) |
| `de_facto_state`, `occupied_or_annexed` | not asked for acts; an entry rule alone is enough |

**Mend:** as 1. Drop `kind` as an input to decisions; keep it as a label.

### 4. One rule over many first-level units: the outcome depends on how rows were cut [V, critical]
Q015 is open (`docs/open-questions.md:175`: "whether that gives one political territory per unit or one ... for their union is not decided"), but the tables decide it, both ways:
- Micronesia: `data/entry-rules/facts.csv:93` `fm-chuuk,own_rule,one rule for each of the four states`: four rows, `top_level`, **four territories**.
- Mexico: `facts.csv:247` `mx-southern-border-tvr,unit_level,not_a_unit`, quoting "los estados de la frontera sur: Campeche, Chiapas, Tabasco, Quintana Roo y Yucatán": one row, **no territory**. Five whole states, a rule for nationals of whole countries. D050 calls this case one that "separates each of them ... (a known rough case, Q015)".
- Papua: `census.csv:51`, one row, `zone_or_band`, `whole_named_unit = no`: no territory.
- Sikkim, Manipur, Mizoram, Nagaland: `own_rule = list`, one row each: four territories.

(b) `3-facts.md:78` says "It does not matter whether other units have the same rule", so Mexico should give five. Run 1 wrote the five states as one place and got `other`; a helper who writes five rows gets five territories.
**Mend:** "A rule that covers several whole first-level units gives one row for each unit". Then Mexico gives five and Papua as many as the rule covers whole. If that is unwelcome, the **owner must choose** the opposite for all, which removes Micronesia's four too. Close Q015 before the next run.

### 5. `check`, and "the rest of the country", contradict themselves [V, critical]
`3-facts.md:64` defines the rule as something travellers "need ... for this part of the country that they do **not** need for the rest", and in the same paragraph says that a check "**the same in every other part of the country, makes no difference**". Micronesia passes only by the second clause. The words came in after the readers met that case (commit bdd031f).
The mirror clause, `3-facts.md:71` "If the rest of the country asks for a permit and this part does not, it is `permit` too", makes **Maekel** a territory: the part *without* a rule. Its own fact says so: "nothing here; a travel permit everywhere else". The five regions where the permit is needed are one row (`er-outside-asmara`, `whole_named_unit = no`) and no territory. By finding 4's logic all six regions qualify. R056 (6) asks for "a place with **its own** entry rule" and has no mirror clause, so (a) here goes beyond its spec.
**Mend:** compare the part with the rule that holds in most of the country's first-level units, and separate only what differs from that. Maekel would stay, now by a stated rule; Micronesia would have no majority and needs the owner's word.

### 6. Unknown facts have opposite defaults [V, critical]
| Fact unknown | (a) | (b) |
|---|---|---|
| start of an entry rule | territory, marked open (`run.py:114-119`) | no (`4-decide.py:120-122`) |
| in force | territory, marked open (`run.py:112`); only the exact word `no` stops it | no unless exactly `yes` (`:118`); the page writes `yes` for an old source (`3-facts.md:74`) |
| unit | territory, marked open (`run.py:108`) | no (`:123`) |
| whole unit | hand flag `whole_named_unit`; `no` stops everything (`run.py:104,122`) | no such field |
| edge | drawable unless listed in `no_outline.csv` | not drawable unless shown |
| no claimant recorded | stays inside its country, marker | `none` = "no state claims it" = **territory** (`4-decide.py:100`), even with a holder |
| act of the claimant | assumed (finding 2) | absent |

A latent flood: in run 1 **17** places fail only because `since` is unknown: Dahlak, Corisco, Annobón, Kharg, Gorgona, Pyongyang, Rason, Coco Islands, Rodrigues, Agaléga, Guna Yala, Balochistan, Khyber Pakhtunkhwa, Seychelles' Outer Islands, Gorno-Badakhshan, Dashoguz, Annette Island. The page now says to take the oldest source and that `unknown` holds "only if nothing older than a year shows it". A new run will therefore turn many of these into territories; of the 17 the edition has Gorno-Badakhshan only. (The list is V; that they will turn is S.)
**Mend:** adopt (b)'s defaults for both. Before the next run, put these 17 through the current page and enter or refuse them by it.

### 7. `line` question 1 removes Somaliland if applied as written [V for the logic, S for the reading]
`3-facts.md:45`: if a front "is part of the edge, or runs through the land that one side claims there as one piece. Then it is `no` for **that whole piece and for every part of it**, on both sides of the front". Somalia claims Somaliland as one piece; the front with the North Eastern State runs through it. Two round-4 readers took that fighting as a war going on (A1 `defects.md`, item 4; its facts say "if it is not a war, yes"). With `line = no`, `4-decide.py` on run 1's own facts turns Somaliland from "territory" into "no, the entry rule does not cover a whole unit": six million people with their own government vanish. The edition has it as a territory and only Sool as a place without an outline. The same reading can take Crimea, if Ukraine's claim to all occupied land counts as one piece (`4-decide.py` then gives `no`).
Undefined: "a war that still goes on", "piece". (a) uses 25 battle deaths a year (R049) for conflict and a free-text field starting with `none` for the line (`run.py:247`).
**Mend:** (i) a war goes on if the conflict is in the latest UCDP year; (ii) the front takes out only the land between the front and the nearest border, ceasefire line or first-level border behind it, not the whole claim.

### 8. The words were fitted so that Guantánamo stays; it hangs on 19 people [V]
- D057 counted leases by holder, which let in a road and a tomb. D058 added residents so that "small sites like these" are curiosities, and rejected another test because it could not be applied "**without excluding Guantanamo Bay**" (`decisions.md:557`).
- (a) records `inhabited = yes` from "about 6,100, including military personnel, civilian employees, and family members".
- (b) `3-facts.md:15` "Families that are there only as long as one of them works there count with the workers", so all of those are `no`. The next sentence, "Somebody who stays on without such work, for instance after retiring, has a home there", fits this one place.
- Run 1 answers `yes` only because of "19 Cuban exiles" reported in 2021, "aged 78 to 92 ... If none of the 19 is left today, the answer is `no`". With `no`, the script gives "leased, and nobody is known to live there".

Further, **the same words mean two things**: for part A such families do not live there (`3-facts.md:15`), for part B "families live there, even if only as long as one of them works there" (`:84`; R071 (2), written so that Ascension stays).
**Mend:** one definition for both. "Families live there" for both keeps Ascension and Guantánamo by a plain fact.

### 9. "Two years of ten" was chosen for its outcome, and most cases sit on its edge [V]
- D070's basis is the wish "Оливенса - курьёз должна быть" ("Olivenza must be a curiosity"). D071 rejects one year because it "keeps Olivenza pressed" and three because they "split Ceuta from Melilla".
- What it decides now: of 30 inhabited paper claims, 26 have two years or more; Olivenza and Sakteng have one, the Estonian claim and Heglig none. Exactly two: Hatay, Ilemi, Junagadh, Melilla, Shaksgam (all territories), KaNgwane, North Korea, the Saudi–Emirati border. One page fewer flips the first five.
- Ilemi: two searches, two answers. Ours rests on two vice-presidents (2023, 2026), and the 2023 article also quotes a minister calling it "not ours" now. Run 1 found one year: `no`.
- Which acts count is a hand column, `steps.csv` `use`, 15 rows struck. Olivenza's minister is struck because he called his words personal; the justice ministry's 2024 answer about the nationality of people born there counts, although it does not say whose the land is. All four Estonian acts are struck because of one answer of the foreign minister in 2020, including two acts of 2021, after it.
- The page tells the reader to stop at two acts, so nobody can see how safe a "yes" is.

**Mend:** keep the rule, but (i) stop at three years, not two, and publish the count; (ii) list every claim with one or two years as borderline in the report, and give those to a second reader; (iii) write the disowning test into the page: "struck only if the government disowned *that* act". With (iii) alone the Estonian acts of 2021 would count again; whether the claim has ended is finding 9a.

### 9a. What ends a claim differs [V, high]
- (a) D068 (`spec.md`, R045): only "an explicit act in force (a treaty in force, a ruling it accepts, an amendment of its constitution or law)".
- (b) `3-facts.md:33` adds: "or when the claimant's own government **states** that the land is the other's or that it has no claim".

Under (b) both round-4 readers drop Estonia as a claimant on Pechory, because of its foreign minister's words of 2020. (a) keeps the claim and calls it not pressed: same outcome, another reason and another point of view. Under (b) Uganda's statement of 2009 that Migingo is Kenyan can end Uganda's claim; (a) says expressly that it does not (`claims.csv:128`).
Within (b), "Remarks by a single politician do not end it" does not say when a minister speaks for the government.
**Mend:** one text for both. **Owner must choose** whether a government's statement ends a claim.

### 10. 2,500 km² decides one case and was set from that case [V]
`uninhabited-size/README.md`: "The nearest place that must stay out measures 1,409 km², **the one that must come in** 4,577 km²"; D089: "today the rule selects one place, Shaksgam". `large_uninhabited.csv` has one row; every unlisted area counts as 0 km² (`run.py:194`, `.get(..., 0)`), so (a) cannot find a second case by itself. On run 1's facts the number lets in five: Shaksgam, Aksai Chin, the Patagonian ice field, the Guerguerat strip and South Georgia (an ISO entry anyway).
Differences: (a) asks only line and paper claims to be pressed, and never lets islets in by size; (b) treats all alike. R069 (4) says "Separate pieces are measured one by one" (`spec.md:633`); `8-build.py:112` sums all pieces of a file.
It is honestly documented, but it is an exception for one place.
**Owner must choose:** keep, or drop the rule and leave Shaksgam a special place. If kept: measure every uninhabited claimed area by script, by piece.

### 11. Land held in parts: one place or several [V, high]
(b) `3-facts.md:22` gives each holder's part its own row. (a) R048 says so too, but the tables do otherwise:
- **Demchok:** the edition has one territory, which is only the Indian-held part (`data/custom-geometries/sources.csv`: "the part ... controlled by India"); the Chinese-held part, claimed by India, goes to Tibet without a word in the list. Both round-4 readers get **two** territories.
- **Spratly:** one territory "with several holders" in the edition; four places in run 1.
- **West Bank:** fixed by R072. Round 4's readers (before it) got Area C and Areas A and B as two.
- `yalu-tumen-islands`: one special place in the edition; both readers make the North Korean ones a territory, claimed by the Republic of Korea. By that reading any piece of North Korea listed for another reason becomes one.

**Mend:** apply `3-facts.md:22` to the edition; add "a claim to a whole ISO entry does not count for a part of it".

### 12. Round 4's 95% is between readers, not with the edition [V, high]
17 of 18 entry-rule places agree between the readers, but **both** get territories that the edition refused: Central Papua, Rodrigues, Torres Strait Island Region. The README of the release gives "want of a good source" (`release-draft/README.md:72`), a test that is in neither rule set. The same edition accepts Minicoy and Labuan with evidence `unconfirmed` and Lakshadweep `conflicted` (`release/regions.csv`), although R057 (2) says "Evidence below `cited` does not create a boundary in a release". `run.py:101-119` never looks at `evidence` once a row has facts.
**Mend:** state what evidence is enough for a rule (for instance: the authority, or two independent sources), in `3-facts.md`, and apply it to all 37.

### 13. The settling rule (R049) and the exit rule (R055) are absent from (b) [V, high]
No page of `process/` contains three quiet years, "unsettled", or UCDP. (b) takes whoever holds the land today. Effects: the holder, whose land a place is drawn with, `control.csv`. It decides no territory today, but (a) contradicts itself: Azerbaijan's positions in Armenia are `unsettled`, region `AM`, in `control.csv`, and `drawn_with = AZ` in `special_places.csv`; R049 says an unsettled area stays with "its last settled holder".
R055 (3), "the region stays ... merged back if the rule has not returned after three years", is in neither script. It will matter in the 2027 edition: (a)'s spec keeps Puntland or St. Martin's Island for three years, both scripts drop them at once.
"Three quiet years" was chosen from a back-test over 78 seizures and 40 breakaway entities. That is sound.
**Mend:** write R049 into step 4 as a computed column, or drop it from the set and keep it as information. **Owner must choose**; since D086 disputed land has no country, it does little.

### 14. `links.csv` is a judgement that makes or unmakes territories [V, high]
The README calls it "the weakest input" ("made by name ... not from a source").
- **Kinmen and Matsu** have the same holder and claimant as Taiwan (`TW`, `CN`). Pratas, in the same position, is linked to the entry `TW` and vanishes (`links.csv:51`); Kinmen and Matsu are not linked (`:38`) and become a territory "registry: points of view differ". By `part_of`'s own reasoning (`run.py:171`) no point of view differs. In (b) they come in by their entry rule instead, as two places: Kinmen (`top` in our facts), and Matsu, which our facts call `lower` and `list`. (S: ISO 3166-2 lists Matsu's county as a unit of its own; to be checked.)
- `entry_holder`, `part_of` and `iso` decide in the same way for Gaza, the West Bank, the free zone, Bender, Varosha and Sabah.

**Mend:** compute it: a place inside an ISO entry or a wider place with the same holder and claimants is no territory. It then needs only "lies inside", which geometry gives.

### 15. Unclaimed land needs neither size nor people [V]
`4-decide.py:100`, `run.py:198`, R058. **Gornja Siga**, 6 km² of flooded wood, is a territory; the Southern Patagonian Ice Field (1,409 km², uninhabited, claimed) is not. Run 1 also got "Other west-bank pockets of the Danube" as a territory; the edition does not mention them. Croatia's police act there and its ministry says the land is still to be delimited (run 1's `doubt`), so `line` question 2 and R058's second sentence would equally give `no`. Two careful readers can part here.
In (b) the value `none` with a holder present also makes a territory: a base whose lessor's claim was not written down would qualify.
**Mend:** apply the same test (people, or 2,500 km²) to unclaimed land. Gornja Siga goes; so does Bir Tawil (2,005 km²). If that is unwelcome, the **owner must** say that unclaimed land is an exception, and all pockets come in.

### 16. Clauses written for one case [V for the text, S for the motive unless a commit or decision says so]
| Clause | Case |
|---|---|
| R072, `3-facts.md:23` (holders agreed on one unit) | West Bank; D092: "the rule has one case today" |
| `3-facts.md:33` "maps, logos or school books"; "acts of an earlier government count" | Hatay, D093 |
| `3-facts.md:62` "If a front cuts the place off ..." | Gaza, round 4 |
| `3-facts.md:79` "a model law that many councils ... apply" | Torres Strait; the README says it reverses "both readers" |
| `3-facts.md:71` permit in the rest only | Maekel |
| `3-facts.md:54` "Land leased together with a town" | Baikonur |
| `3-facts.md:19` "the Sahrawi Republic is `EH`" | a name in the rules; harmless |
| `5-land.md:48` "only a part of an area named in a treaty is open" | unclear which; undefined "open" |

A clause for one case is not wrong if it is general in form, as these are. But the Torres Strait clause was written after two readers had agreed on the opposite answer, to keep our result. That is fitting.

### 17. Hand tables: can a stranger derive the cell? [V]
| Table | Decides | Derivable? |
|---|---|---|
| `claims.csv` (216 rows; 144 with an `unclear` note, 71 holders `unclear`) | who claims, who holds | Partly. Drafted by an agent "from the register only"; e.g. Ghajar: "stated through the Blue Line, not as 'claims'" |
| `links.csv` | findings 3, 14 | No |
| `lease_holders.csv` | lease becomes a territory | Yes for `lessee`/`lessor`; `split`, `shared` no |
| `no_outline.csv` (16) | removes 11 places that would otherwise be territories (inhabited, and claimed or a zone; e.g. Isla Santa Rosa, Naktuka, Yenga, Sool) | No. It means "we found no polygon", so it depends on the search. (b) has the same hole: `5-land.md:33` |
| `large_uninhabited.csv` (1) | Shaksgam | Yes, if every candidate were measured |
| `holder_does_not_claim.csv` (3) | whose land | Yes. But the La Güera row names two claimants, `claims.csv` has one, so (b)'s rule gives another answer |
| `not_a_witness.csv` (3) | removes three rules | Yes (R056 (3)) |
| `census.csv` `whole_named_unit` | 39 `no` | No written definition. Overrides sourced facts once: Ashmore and Cartier |
| `facts.csv` `unit_level`, `own_rule` | findings 4, 5 | `own_rule` holds free text; only `own` is read |
| `GROUP_ONLY` (`run.py:26`) | a regular expression over free text | No; depends on how a cell is worded |
| `attribution.csv`, `reviewed.csv`, `binding_overrides.csv`, `gadm_leftovers.csv` | whose, and which land; not whether | Mostly; `attribution.csv` duplicates `claims.csv` for 38 areas and can drift |

No script names a place to change whether it is a territory. `build.py:210` `CLAIMS_AS_OVERLAY = {"AQ": "D040"}`, `run.py:185` `!= "AQ"` and `positions.py` `ENTITY = {"XK": ...}` are declared or technical. (b) covers Antarctica by a general sentence (`2-places.md:48`), which is better: use it in (a).

### 18. Views: (a) uses statements, (b) forbids them [V, low]
R066 (1) puts a state's latest statement first (`positions.csv`, 8 rows, 2 views in the package); `6-views.md:7` "use them completely, and nothing else ... A single statement ... does not go in". (b)'s reason is right. **Mend:** drop R066 (1), or limit it to parties.

### 19. Land [V for the text, S for the size of the effect]
(b) picks a base map by "the most vertices ... your computer can handle" (`5-land.md:9`), so two people get two maps; (a) pins GADM 4.1. R063, R064, D072 and D073 have no counterpart in (b). 27% of the areas differed by more than 5% in run 1. **Mend:** name the dataset and version, with a fallback, or do not call land part of "the same set".

---

## Absurd results, in short
- Maekel is a territory because it is the only part of Eritrea *without* a permit rule (5).
- Micronesia has no land of its own and four territories; Mexico's five states under one rule have none (4).
- Gornja Siga (6 km², uninhabited) in; Southern Patagonian Ice Field (1,409 km²) out (15, 10).
- Hatay is in for two editions although D093 itself says the present government, "to judge by its maps", no longer pursues it (9). This is the declared price of the ten years.
- Nakhchivan is a territory because Iranians may stay 15 days without a visa, by a source of 2020 (`facts.csv`: "latest source found; no 2025-2026 statement"). Minicoy: Maldivians only. Penghu: citizens of China only. Andaman and Nicobar: whole-unit only for citizens of Afghanistan, China and Pakistan. "One valid class suffices" (D032, R056) carries these four. (V from the tables; I did not go through all 37.)
- Somaliland would vanish under `line` question 1 (7).

## Other ambiguities
- "**the rest of the country**" when the rest is not uniform (5).
- "**one group of islands**": no distance or name rule (Kinmen with Matsu; Andaman with Nicobar).
- "**a different division ... is no error**" (`2-places.md:50`) and "keep its division": Azad Kashmir and Gilgit-Baltistan are two, Jammu and Kashmir with Ladakh one, for no reason but history. An edition from nothing can never match; count such cases as equal by script, not by eye.
- `line` 2, "both governments say themselves": round-4 reader A1 says others "may well decide the other way round".
- "Two searches" and "one search": what is found depends on the search engine of the day. The largest source of chance that wording cannot remove.
- `RELEASE_YEAR = 2026` and the year pattern `20[0-2]\d` (`run.py:27,114`) break for later editions; `min(years)` takes any year named in a free-text cell.

## Sound
- `4-decide.py`: short, pure, no names, tested; asks no kind.
- Unknown residents = nobody known to live there, in both.
- D053, D067, D068, D090, D091: general, few exceptions, reasons given. D090's four cases were found by applying one test evenly.
- "Entry rule at least a year old": same result in both; blocks no territory today, and lets Puntland (September 2025) in.
- Counterarguments in the decisions are honest. Most of the fitting above is quoted from the project's own words.

## Order of work
1. Owner: findings 2, 4, 5, 9a, 10, 13, 15.
2. One decider: register to `facts.csv` to `4-decide.py` (1, 3, 6, 14).
3. Mend the words: 7, 8, 9, 11, 12.
4. Re-decide the edition by the result and accept what falls out or comes in.
5. Only then two new runs. Before that they measure known differences.
