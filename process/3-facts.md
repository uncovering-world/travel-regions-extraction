# Step 3: find the facts about each place

What the answers are used for stands in [rules.md](rules.md). Do not open it, nor `4-decide.py`, while you do this step: answer without knowing the result.

**Under test** (`experiments/rule-agreement` in the project): the wording changes where two people who followed it came to different results.

**A short form.** [3-short.md](3-short.md) asks only who runs a piece of land and who claims it, by the same rules. Whether two people find the same answers (rule 30) is checked with it. Where it reads differently from this page, one of the two is wrong: write it into `defects.md`.

For each row of `places.csv` answer the questions below. Places whose status is `settled` need them too: it shows whether the claims have really ended.

"Today", "this year" and "the last ten years" or "months" are counted from the day of the edition, not from the day on which you read.

## Whose land

Write one row for each place and field.

**Which land?** The place is the land that the claimants' own words describe, not what its short name in `places.csv` happens to mean elsewhere. If a claimant told a court or the United Nations that it claims a part, or showed that part on a map there, the claim is to that part, also where a law of its own names the whole without drawing a line. If its words say where the land begins and no source says how far it reaches, the place is the land that the words surely cover; name the open edge in `doubt`. If their words name it only as a town or a district inside a wider claim, the place is the land of the wider claim, and all questions are about that land; say in `doubt` what land you answered for. Where a name fits several pieces of land, the point given in `places.csv` decides which is meant. If one row names several pieces that do not hang together, give each piece a row of its own.

**`civilians`**, only if `zone` is `yes`: does anybody live there on the day of the edition? `yes` or `no`.

- `yes`: a census, an official count or a report by someone who was there names residents, or a village that is lived in, in the last ten years (the year of the count or of the visit, not that of the page).
- A source older than ten years, if nothing newer speaks of residents and nothing later says that they left or that nobody lives there: `yes`, with the year in `doubt`.
- `yes` too: families live there, even if only as long as one of them works there. A school, houses for families or a spouse who came along are enough. But if a dated source says that only employees live there, it wins over a page without a date that names families, and over a census that only counts heads.
- `no`: a source says that the place is uninhabited, abandoned or under water; or it names only people who are there without a family for their work: soldiers, police, scientists, rangers, lighthouse keepers, crews and workers on shifts, however long they stay.
- To live there is to have one's home there through the year. Pastures, huts and fishing camps to which people come for a season only are `no`. Monks and hermits live where they stay.
- Living there without a permission of the holder, or as a settler of one side, is living there. One family is enough, also if the place is long and empty otherwise.
- People who fled or were driven out and cannot go back do not live there, also if their houses stand; those who have come back do.
- No source says anything about it: `unknown`, after two searches for residents (families, a village, farms, evictions), at least one of them in the language of the country; write them into `searches.csv` with `civilians` in the column `who`. Do not conclude `no` from silence, nor from what the land must be like: `no` needs a source that says it.

**`holder`**: who runs it? The state or authority whose police, soldiers, border guards or officials are on the land; if nobody is there, the one that last sent its officials or ships to enforce its rule. Code of ISO 3166-1 (two letters). An authority without a code by its usual English name written as one word, with underscores for spaces (`Northern_Cyprus`), the same in every row; the Sahrawi Republic is `EH`.

- Peacekeepers and observers sent by an international organisation are not a holder. If they decide who may enter a zone, its holder is `none`, also if a state administers single villages in it; name that state in `doubt`.
- Where an authority has officials and police of its own who run daily life, it is the holder, also if soldiers of another state guard the land with its consent.
- Two of them, each in a part of its own: if a line that stands still divides the parts (a line of control since a ceasefire, a river, a treaty line, islands named one by one), these are two places. Give each its own row in `places.csv`, with the holder in brackets behind the name, and answer for each. If a front that still moves divides them, or nobody can say where the one part ends, the whole land that is claimed is one place: write `split`, and name each holder and its part in `doubt`, with the day of the source.
- But the land stays one place if its holders have an agreement, which none of them has ended, that it is one territorial unit or that sharing its administration does not divide it, and none of them has made its part its own: by a law or decree in force, or by running it as a state of its own. Then `holder` is the party whose country the rest of the land belongs to; quote the agreement, and name the other holders in `doubt`. Look for a newer law or an end of the agreement before you use this.
- An armed group that fights the government of its own state and does not call its land a state of its own is not an authority, also if it has set up a government for the whole state: its land is held by the state. Name the group in `doubt`.
- Two of them in the same part, or nobody ever: `none`. Nobody is there and both have sent ships, patrols or officials within the last ten years, and no source says that one turned the other away: `none` too. If one turned the other away, it is the holder; so it is if only it has come in these ten years; if neither has, the one that came last. A state that says that the land is not its own and has nobody there is no holder. Two states that take turns by an agreement run the land together: `none`, and see `zone`. You found no source that says who is there: `unknown`.

**`claimants`**: every state or authority whose government says officially that the land, or a part of it, is its own; or that it should by right become its own and that whoever holds it has no right to keep it. The holder is among them only if it says so itself: some states run land that they do not claim. If the holder says that it does not claim the land, quote that in `doubt`, with its address; it decides whose land the place is drawn with. Codes in alphabetical order, separated by spaces; `none` only if a source says that nobody claims it. You found nothing about it: `unknown`.

- To claim means to say "this is our territory", or "it should by right become ours, and the other side has no right to keep it" (to demand it back is that too). The two halves of the second may stand in different official statements; quote both. A proposal to let a vote or a court decide does not take the claim away. A wish to have the land, for security or because its people are kin, is no claim if the state does not say that it has a right to it; nor is a wish to unite with it if its people agree; nor support for their self-determination. Owning a road or a building there is not a claim. Nor is a protest against what the other side does there, a demand that it leave, a word like "colonial", or a border left out of a map, if it does not say whose the land is; the word "disputed" alone does not say it. One statement is enough to make a claimant, if it is of a kind that counts as an `act` (see below) and covers this land.
- A province or a member state of a federation is not an authority of its own; what it says counts as said by its state only if the state says it too. An authority that calls itself an independent state is one, as long as it runs some land; a government in exile that runs none is not.
- A resolution that binds nobody, a bill not yet adopted, or a plan or call to annex the land is no claim by itself: it does not say that the land is the state's by right.
- If a treaty in force has divided the place, each side is a claimant of its own part only.
- Before you leave out a state that `places.csv` or your source names as a claimant, now or earlier, look for the act that ended its claim. If you find none, it is a claimant, and its acts are asked for below like those of every other.
- A claim ends only by an act in force: a treaty, a judgment about whose the land is that the claimant accepts, or a change of the claimant's own constitution or law. The treaty must itself say whose the land is or where the border runs there. An act ends the claim that was there before it, not a later one. If the government says after it, as of right, that the land has to come back under its own sovereignty (it asks for the restitution of the territory, says that it upholds its claim to sovereignty, or that the other side's rule there breaks its territorial integrity), this is a claim like any other, though the state itself says that it once gave the land up by a treaty. Only what it said after the act counts then towards the two years of the last ten. To ask that bases or troops leave, that the status be talked over or that a colonial past end is none, as long as the state does not ask for the land under its own sovereignty. A joint statement, a treaty that is signed or initialled and not yet in force, and the rules by which a border commission works end nothing. It accepts a judgment if its government says so, signs an agreement to carry it out, or has carried it out. As long as it rejects the judgment or has said nothing, it stays a claimant; quote in `doubt` what it said. What its government or a politician says does not end it, also if they say that the land is the other's: the state stays a claimant, and such a statement is no `act`. Nor do maps, logos or school books on which the claimant leaves the land out; and acts of an earlier government count like those of the present one.
- A judgment or treaty of the last months may not be in reference works yet: look for the newest news on the dispute before you answer.

**`act`**: for each claimant except a sole holder (if `holder` is `split`, `none` or `unknown`: for every claimant): when did it last say so officially? One row for each act, `value` = code and day, for instance `XX 2020-05-17` (`2020-05` or `2020` if the source gives no more). Find two acts in two different calendar years among the last ten years, this year counted; then stop. In each source start with the newest and go back. Look in this order, and stop as soon as you have two years:

  1. the encyclopaedia's articles on the place and on the dispute: open every footnote of the last ten years that reports what the claimant's government did or said (no search needed);
  2. a search with the name of the place and the claimant's foreign ministry;
  3. one with the United Nations or the regional organisation;
  4. one in the claimant's language;
  5. two for the head of state, the government or parliament and the place, one naming the first five of the ten years, one naming the last five.

  Then write the acts that you found.

  Write each of the five searches into `searches.csv` when you make it: `place,who,query,made`; `who` is the claimant, `made` is `yes`, or `no` if the search engine refused or you left it out. Without all five, "no act found" is not an answer: the claim would look given up although nobody looked. Rows with `no` are made up before step 4.

- An act is: a law, decree or official map issued in that year; an application, written pleading or hearing before an international court, each in its year; a letter, note or speech to another state or an international organisation; a statement or press release of the head of state, the government, any ministry or government agency speaking for it, or a resolution of parliament. The words of a minister, a spokesperson of the government or a ministry, an embassy or an ambassador in office count wherever they were said, also in an interview. The words of a single member or the speaker of parliament, a governor or a party do not. A draft that was not adopted is none, nor is a word of somebody not yet in office, nor a document that does not show its year. A paper about several years counts for the year in which it was written; the day on which a catalogue entry was changed is not the day of the map. Words that a newspaper gives without telling who said them are none.
- It names the place; or it names a wider piece of land and says that this is the claimant's own or that its bounds are such and such, and a law, an official map or an earlier statement of the claimant, of whatever year, shows that the place lies in this wider land. Quote the act, and give the law or map with its address in `doubt`. So, for a claim that stands in the claimant's constitution or law, a statement in which the government upholds those bounds is an act for every place inside them. If the claimant's law or official map has the land as its own, a statement that the other side occupies it is an act too: it says that the claim stands. The words must say whose the land is or should by right be: "ours", "our sovereignty", "occupied", "we are one of the states that claim it". If both halves of a claim to land that should become the state's own are shown (see `claimants`), words that uphold either half are an act: that the other side holds it unlawfully, or that it will be the claimant's. A name such as "the dependency" alone does not. A protest against a road, a visit or an arrest there that does not say it is none. Words that only promise to protect the state, its unity or its independence, without saying what land it has, are none. Official talks with the other side about whose the place is, which the report names, are an act of both, in the year in which they were held. A statement that the border runs along a line which leaves the place on the claimant's side says whose the place is: it is an act, also if it names the line and not the place; so are talks if the report gives this as the claimant's position. Talks "about the border" of which no more is told are none. To appoint a body or an envoy whose task is to get the land back is an act of whoever appoints them. A note or protest of which only the subject is reported, not that the claimant called the land its own, is none. An act about the sea beside it, or about another place, is none, for instance land that the claimant wants in exchange. So is a remark that the government itself called personal. So is a statement whose speaker says in it that the state makes no claim, or that the borders are to stay as they are: read the whole speech, not one sentence of it.

**`owner`**: only if the holder runs the land under a lease or a treaty and says itself that it belongs to another state: the code of that state. Otherwise `-`. Land leased together with a town is one place with the town.

**`zone`**: `yes` if an agreement or a resolution of the United Nations, in force today, makes this land a zone in which neither side's ordinary rule applies: it has an administration of its own or of both, together or in turns, or peacekeepers or an agreement decide who may enter. Otherwise `no`. Land from which only soldiers or arms are kept out, while one state's officials, police and laws stay, is `no`, also if it is called demilitarised or a buffer zone.

`owner` and `zone` with the answer that there is nothing (`-`, `no`) need no quote: write in `doubt` where you looked.

## Sources

0. A fact needs one source that says it itself: the authority concerned, the text of the rule, somebody who was there, or a publisher that names where it has it from. The article of a newspaper, a magazine or a news agency counts as such a publisher if it has a day and names its author or editor, also in a travel magazine; a site of travel tips does not. A page that anybody can edit, without a footnote for the sentence, a forum or a travel agent's page is not enough for `rule`, `who`, `in_force`, `civilians` or `act`: look for a better one, and if there is none, write `unknown` and the weak source in `doubt`.

1. Use the newest source that speaks about the day of the edition, not the most famous one. Where two sources disagree, the one whose observation is later wins (a newer article that only mentions the fact in passing has not observed anything); where both are from the same year, the one that was there or the authority concerned wins over one that repeats others. Name the losing source in `doubt`.
2. Wikipedia is a way in and may be quoted (with the address of the revision you read, `oldid`), but follow its footnote when the fact decides something and the footnote can be opened.
3. An old source is better than none: write its year in `doubt`.

## When you have finished

Two people do this step for every place, without knowing each other's answers. [3-settle.md](3-settle.md) says how their tables become one. Do not read it before you have finished if you are one of the two.

## Result

`facts.csv`: `place,field,value,source_url,quote,doubt`. `place` is the name in `places.csv`, or its number if it has one. And `searches.csv`, see `act`.

## Check

- Every place has exactly one row for `holder`, `claimants`, `owner`, `zone`; a zone also one for `civilians`. `act` may have none or several. The fields `drawn` and `places` are not yours: step 5 writes them.
- Every quote is on the page that its row names: open each page again with a script and look for the passage.
- Every one of your places is in `facts.csv`: the script does not know which were yours.
- `python3 process/3-check.py facts.csv --searches searches.csv` finds no unknown value and no claimant without acts for whom a search is missing.
