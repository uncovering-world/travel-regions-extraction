# Step 3: who runs each place, and who claims it

**Put together from two pages on 2027-01-01 and tried as a whole by run 5; what it found unclear about land with places was mended the same day.**

What the answers are used for stands in [rules.md](rules.md). Do not open it, nor `4-decide.py`, while you do this step: answer without knowing the result.

Answer the questions below for each row of `places.csv`, all of them in the same way, large or small, known or unknown. Places whose status is `settled` need them too: it shows whether the claims have really ended. Take nothing from memory: every answer needs a page that you opened.

"Today", "this year" and "the last ten years" or "months" are counted from the day of the edition, not from the day on which you read. Of an edition for the end of 2026 the last ten years are 2017 to 2026.

Write one row for each place and field. The words of a source that speak against your answer go into `doubt`, with their address.

## Which land

The place is the land that the claimants' own words describe, not what its short name in `places.csv` happens to mean elsewhere. If a claimant told a court or the United Nations that it claims a part, or showed that part on a map there, the claim is to that part, also where a law of its own names the whole without drawing a line. If its words say where the land begins and no source says how far it reaches, the place is the land that the words surely cover; name the open edge in `doubt`. If their words name it only as a town or a district inside a wider claim, the place is the land of the wider claim, and all questions are about that land; say in `doubt` what land you answered for. Where a name fits several pieces of land, the point given in `places.csv` decides which is meant. If your answers hold only for a part of the land that the row names (the state claims the south of the country, not all of it), put the name and a point of that part in the row: "Ruritania south of the Orsa". The rest gets a row only if somebody claims it or runs it otherwise. A note in `doubt` is not enough: the later steps draw what the name says. If one row names several pieces that do not hang together, give each piece a row of its own. The piece with the point of the old row keeps its name, and the name says now what it stands for ("Doklam (held by China)").

**Is the answer the same for every part?** Look for parts that another government runs and parts that another state claims: in the encyclopaedia's articles on the place, the dispute and the borders, and by one search for news of this year. A part that differs is a place of its own: give it a row in `places.csv`, and answer for it. Stop when the answers are the same everywhere inside.

- Two authorities, each in a part of its own, and a line that stands still divides the parts (a line of control since a ceasefire, a river, a treaty line, islands named one by one): two places. Write the holder in brackets behind the name of each.
- A front that still moves divides them, or nobody can say where the one part ends: one place. Write `split` as its `holder`, and name each holder and its part in `doubt`, with the day of the source.
- The holders have an agreement, which none of them has ended, that the land is one territorial unit or that sharing its administration does not divide it, and none of them has made its part its own, by a law or decree in force or by running it as a state of its own: one place. An authority that runs its part because the agreement gives it that part has not made it its own by that, whatever it calls itself. Write `split` as its `holder`, quote the agreement, and name each holder and its part in `doubt`. Look for a newer law or an end of the agreement before you use this.

## `holder`: who runs it

Whose laws apply there in fact, and whose police and officials work there, recognised or not. Code of ISO 3166-1 (two letters). An authority without a code by its usual English name written as one word, with underscores for spaces (`Northern_Cyprus`), the same in every row; the Sahrawi Republic is `EH`. If no source says who is there: `unknown`.

- An authority that calls its land a state of its own is named, as long as it runs some land. A province or a member state of a federation is not: write the state. An armed group that fights the government of its own state and does not call its land a state of its own is not named either, also if it has set up a government for the whole state: write the state, and the group in `doubt`.
- If law, police and the control of entry are in different hands, the answer is whoever's police and officials deal with the people there from day to day. Soldiers of another state who guard the land do not change it.
- If two do this in the same place, write `none` and name them in `doubt`. So too if peacekeepers or observers sent by an international organisation decide who may enter a zone, also if a state administers single villages in it; they are no holder themselves.
- If two states run the land together or in turns by an agreement in force, write `none`, quote the agreement, and see `zone`.
- One building or site is no land of its own here: the answer is whose laws and police apply on the land that it stands on. Who keeps it, owns it or guards it (a church, a museum service, a foundation of another state, soldiers at its gate) does not change the answer; name them in `doubt`.
- Where nobody lives, it is whoever's soldiers or border guards stand on the ground and decide who may come. If guards of two states stand there, it is the one that, by the newest source, keeps the other or its visitors out; if neither does, `none`.
- If nobody is there, it is the one that last sent officials, soldiers or ships. But if both sent them within the last ten years and no source says that one turned the other away: `none`. So too if nobody ever came. A state that says that the land is not its own and has nobody there is no holder.

## `claimants`: who claims it

A state claims land if its government said officially one of two things: "this land is ours"; or "it should by right become ours, and whoever holds it has no right to keep it". Codes as for `holder`, in alphabetical order, separated by spaces. One such statement is enough to stand here; whether the claim is kept up is asked under `act`. `none` only if a source says that nobody claims the land; if you found nothing about it, `unknown`.

- **Whose the land is.** The words must say whose the land is, or by right should be. A call to leave, a protest against what the other side does there, a border left out of a map, "colonial" or "disputed" alone do not say it. Nor does a wish to have the land, for security or because its people are kin, or support for the self-determination of its people. Nor does a wish to unite with it if its people agree, as long as the state accepts that the other holds the land lawfully until then. Owning a road or a building there is no claim.
- **Unlawful, and to become ours.** A state that calls the other's rule there unlawful ("illegal occupation") and wants the land for itself ("it will become part of our country") claims it, also if it calls the land disputed and asks that a vote or a court decide. Such a proposal does not take a claim away. The two halves of "it should become ours, and the other has no right to keep it" may stand in different statements, also in ones older than ten years; quote both. To demand the land back as of right says both at once.
- **Ministers who disagree.** The words of a minister other than the foreign minister count as the government's, unless its head of state, head of government or foreign ministry said in the last ten years that the state does not want that land ("we have no intention of annexing it"). Then they are neither a claim nor an act.
- **Maps and courts.** An official map counts for the land that it shows inside the state's border as its own. If it marks the land as disputed or undecided, the map alone does not say that the land is the state's: look at what the government says of it. If the state's claim before a court is narrower than its map or its law, the claim before the court is the claim.
- **"Ancestral" or "historical" land** is no claim if the speaker does not say that it is the state's today.
- **No claim by itself:** a resolution that binds nobody, a bill not yet adopted, a plan or a call to annex the land.
- **Who can claim.** What a province or a member state of a federation says counts only if the state says it too. An authority that calls itself an independent state can claim, as long as it runs some land; a government in exile that runs none cannot. The owner of leased land is its owner, not a claimant (see `owner`).
- **Whoever runs the land** stands here too if it says that the land is its own: some states run land that they do not claim. If it says that the land is not its own, quote that in `doubt`, with its address; it decides whose land the place is drawn with.
- **Whom you leave out.** Before you leave out a state that `places.csv` or your source names as a claimant, now or earlier, look for the act that ended its claim. If you find none, it is a claimant, and its acts are asked for like those of every other.

**What ends a claim.** One of two things. *An act in force:* a treaty that itself says whose the land is or where the border runs there, a judgment about whose the land is that the state accepts, or a change of its own constitution or law. *The word of its own government:* its head of state, head of government or foreign minister in office, or a text that the government or the foreign ministry issued in its own name, says that the land is the other's, is not its own, or that it gives the claim up.

- The words name the land, or a wider land that plainly takes it in, and carry no condition ("we are ready to recognise, if ..." is none). "We have no plans to claim it", "we have no territorial claims" without the name of the land or of the state that holds it, respect for the other's territorial integrity without the name of the land, and talks are not enough; nor are the words of any other minister, a member of parliament or the other side.
- Look for such words once for each claimant other than a sole holder, in the newest news about the land. If you leave a state out for them, quote them in `doubt` of `claimants`.
- If a treaty divides the land, each side has given up the other's part, not its own.
- An act or such words end the claim that was there before, not a later one. If the government says after it, as of right, that the land has to come back under its own sovereignty (it asks for the restitution of the territory, says that it upholds its claim to sovereignty, or that the other side's rule there breaks its territorial integrity), this is a claim like any other, though the state itself says that it once gave the land up by a treaty. Only what it said after that counts then under `act`, and this too in two different years. To ask that bases or troops leave, that the status be talked over or that a colonial past end is none, as long as the state does not ask for the land under its own sovereignty.
- A state accepts a judgment if its government says so, signs an agreement to carry it out, or has carried it out. As long as it rejects the judgment or has said nothing, it stays a claimant; quote in `doubt` what it said.
- Nothing else ends it: no joint statement, no treaty that is signed or initialled and not yet in force, no rules by which a border commission works, no new map, logo or school book without the land, and no silence.
- A judgment or treaty of the last months may not be in reference works yet: look for the newest news on the dispute before you answer.

## `act`: is the claim kept up

For each claimant except a sole holder (if `holder` is `split`, `none` or `unknown`: for every claimant): when did its government last say so? One row for each act, `value` = code and day, for instance `XX 2020-05-17` (`2020-05` or `2020` if the source gives no more). Find acts in **two different calendar years among the last ten**, this year counted; then stop. In each source start with the newest and go back. Look in this order, and stop as soon as you have two years:

  1. the encyclopaedia's articles on the place and on the dispute: open every footnote of the last ten years that reports what the claimant's government did or said (no search needed);
  2. a search with the name of the place and the claimant's foreign ministry;
  3. one with the United Nations or the regional organisation;
  4. one in the claimant's language;
  5. two for the head of state, the government or parliament and the place, one naming the first five of the ten years, one naming the last five.

  Then write the acts that you found.

  Write each of the five searches into `searches.csv` when you make it: `place,who,query,made`; `who` is the claimant, `made` is `yes`, or `no` if the search engine refused or you left it out. Without all five, "no act found" is not an answer: the claim would look given up although nobody looked. Rows with `no` are made up before step 4.

**What is an act**

- *By whom:* the head of state, the government, a ministry or an agency speaking for it, a spokesperson of these, an embassy or an ambassador in office, wherever they said it, also in an interview; and parliament by a law or a resolution. Not a single member or the speaker of parliament, a governor, a party, or somebody not yet in office. The acts of an earlier government count like those of the present one; if they are all from before, say so in `doubt`.
- *In what form:* a law, a decree or an official map; an application, a written pleading or a hearing before an international court; a letter, a note or a speech to another state or an international organisation; a statement. A draft that was not adopted is none. Official talks with the other side about whose the land is, which the report names, are an act of both; talks "about the border" of which no more is told are none. To appoint a body or an envoy whose task is to get the land back is an act.
- *For which year:* the one in which it was issued, written, held or said, not every year in which a law or a map stands. A later statement that upholds it counts for its own year. A document that does not show its year is none; the day on which a catalogue entry was changed is not the day of the map.
- *About which land:* it names the place; or it names a wider land, and the state's law, official map or an earlier statement, of whatever year, shows that the place lies in it: give that address too, in `doubt`. A claim to the whole counts for each part of it. Words said about one part do not reach another, nor do words about the sea beside it, or about land that the state wants in exchange.
- *What it says:* whose the land is, or by right should be: "ours", "our sovereignty", "we are one of the states that claim it". "Occupied" counts only from a state whose own law or official map shows the land as its own, or which said officially that it should by right become its own. If both halves of a claim to land that should become the state's own are shown (see `claimants`), words that uphold either of them are an act. A statement that the border runs along a line which leaves the land on the speaker's side is one, also if it names the line and not the place.
- *None:* a name such as "the dependency" alone; a protest against a road, a visit or an arrest that does not say whose the land is; words that only promise to protect the state, its unity or its independence; a note of which only the subject is reported; a remark that the government itself called personal; words that a newspaper gives without telling who said them; a speech that says in the same breath that no claim is made or that the borders are to stay as they are: read the whole of it, not one sentence.

## `owner` and `zone`

**`owner`**: only if the holder runs the land under a lease or a treaty and says itself that it belongs to another state: the code of that state. Otherwise `-`. Land leased together with a town is one place with the town.

**`zone`**: `yes` if an agreement or a resolution of the United Nations, in force today and carried out on the ground, makes this land a zone in which neither side's ordinary rule applies: it has an administration of its own or of both, together or in turns, or peacekeepers or an agreement decide who may enter. Otherwise `no`; so too if an administration was set up on paper and has not begun to run the land. Land from which only soldiers or arms are kept out, while one state's officials, police and laws stay, is `no`, also if it is called demilitarised or a buffer zone.

`owner` and `zone` with the answer that there is nothing (`-`, `no`) need no quote: write in `doubt` where you looked.

## `civilians`, only if `zone` is `yes`

Does anybody live there on the day of the edition? `yes` or `no`.

- `yes`: a census, an official count or a report by someone who was there names residents, or a village that is lived in, in the last ten years (the year of the count or of the visit, not that of the page).
- A source older than ten years, if nothing newer speaks of residents and nothing later says that they left or that nobody lives there: `yes`, with the year in `doubt`.
- `yes` too: families live there, even if only as long as one of them works there. A school, houses for families or a spouse who came along are enough. But if a dated source says that only employees live there, it wins over a page without a date that names families, and over a census that only counts heads.
- `no`: a source says that the place is uninhabited, abandoned or under water; or it names only people who are there without a family for their work: soldiers, police, scientists, rangers, lighthouse keepers, crews and workers on shifts, however long they stay.
- To live there is to have one's home there through the year. Pastures, huts and fishing camps to which people come for a season only are `no`. Monks and hermits live where they stay.
- Living there without a permission of the holder, or as a settler of one side, is living there. One family is enough, also if the place is long and empty otherwise.
- People who fled or were driven out and cannot go back do not live there, also if their houses stand; those who have come back do.
- No source says anything about it: `unknown`, after two searches for residents (families, a village, farms, evictions), at least one of them in the language of the country; write them into `searches.csv` with `civilians` in the column `who`. Do not conclude `no` from silence, nor from what the land must be like: `no` needs a source that says it.

## Sources

0. A fact needs one source that says it itself: the authority concerned, the text of the rule, somebody who was there, or a publisher that names where it has it from. The article of a newspaper, a magazine or a news agency counts as such a publisher if it has a day and names its author or editor, also in a travel magazine; a site of travel tips does not. A page that anybody can edit, without a footnote for the sentence, a forum or a travel agent's page is not enough for `civilians` or `act`: look for a better one, and if there is none, write `unknown` and the weak source in `doubt`.

1. Use the newest source that speaks about the day of the edition, not the most famous one. Where two sources disagree, the one whose observation is later wins (a newer article that only mentions the fact in passing has not observed anything); where both are from the same year, the one that was there or the authority concerned wins over one that repeats others. Name the losing source in `doubt`.
2. Wikipedia is a way in and may be quoted (with the address of the revision you read, `oldid`), but follow its footnote when the fact decides something and the footnote can be opened.
3. An old source is better than none: write its year in `doubt`.

## An example

The four southern Kuril Islands, for the end of 2026 (the columns `source_url` and `doubt` are left out):

| field | value | quote |
|---|---|---|
| `holder` | `RU` | "The islands have been under Russian administration since their 1945 invasion by the Soviet Union" |
| `claimants` | `JP RU` | 「我が国固有の領土でございます」 (the foreign minister in parliament: "our country's inherent territory"); Russia's own words are quoted in the same way |
| `act` | `JP 2025-03-25` | the same |
| `act` | `JP 2026-08-14` | 「我が国固有の領土です」 (a minister's message) |

The other Kuril Islands are not in Japan's words: they are no part of this place.

## When you have finished

Two people do this step for every place, without knowing each other's answers. [3-settle.md](3-settle.md) says how their tables become one. Do not read it before you have finished if you are one of the two.

## Result

`facts.csv`: `place,field,value,source_url,quote,doubt`. `place` is the name in `places.csv`, or its number if it has one. And `searches.csv`, see `act`.

## Check

- Every place has exactly one row for `holder`, `claimants`, `owner`, `zone`; a zone also one for `civilians`. `act` may have none or several. The fields `drawn` and `places` are not yours: step 5 writes them.
- Every quote is on the page that its row names: open each page again with a script and look for the passage.
- Every one of your places is in `facts.csv`: the script does not know which were yours.
- `python3 process/3-check.py facts.csv --searches searches.csv` finds no unknown value and no claimant without acts for whom a search is missing.
