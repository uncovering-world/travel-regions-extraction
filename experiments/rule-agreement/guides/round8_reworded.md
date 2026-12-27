# Step 3: gather what is true of every place

Work through this step without knowing what follows from an answer. That is written in [rules.md](rules.md); leave that page closed until you are done, and `4-decide.py` as well.

**This page is being tried out** (`experiments/rule-agreement` in the project): where two people followed it and their results differed, its words are changed.

The column `questions` of `places.csv` tells which part a row needs:

| Number in `questions` | Answer |
|---|---|
| any from 1 to 5 | part A |
| 6 | part B |
| 6 and any from 1 to 5 | parts A and B |

Part A is wanted for places with the status `settled` too, since it brings out whether the claims are truly over.

The day of the edition is the day from which you reckon "today", "this year" and "the last ten years" or "months"; the day on which you happen to read is not.

## Part A: to whom the land belongs

Every field of every place gets a row of its own.

**The same land, however it is cut up, gets the same answers.** This applies to land which has a claimant beside its holder, which its holder does not claim, which is a `zone`, or which has an `owner`. Where the holder is the only one to claim the place, look at nothing but the place.

- What hangs together: pieces of land that touch each other by land, and islands which the claimant names as one group. Other islands do not.
- Suppose that land hanging together with your place has the same `holder`, `claimants`, `zone` and `owner`. It may be another row of `places.csv` or missing there; that is all one. Then treat the whole as a single piece when you answer `stated`, `unsettled`, `front`, `civilians` and, later, `area_km2`. All its rows get one and the same answer, and `doubt` names these rows. `front` alone may come out differently, because it has its own rule for how far it reaches.
- `act` works likewise: whatever is an act about the whole piece, or about some part of it, is an act for every row of the piece.
- Before answering these fields, therefore, search `places.csv` for rows of this kind, other people's rows included. If villages belong to the piece, the uninhabited glacier or valley next to them is `yes`. Rows that perhaps belong together but were answered differently are listed by `3-check.py`.
- Where a name (of a valley, a province, a district) cuts a part out of a larger claim, that part is not judged separately.

**`zone`**: `yes` where neither side's ordinary rule applies to the land because an agreement, or a resolution of the United Nations, that is in force today has made it such a zone: either it is administered by a body of its own or by both sides together, or it is peacekeepers or an agreement that settle who may go in. In all other cases `no`. If one state keeps its laws, police and officials there and nothing but arms or soldiers are barred, the answer is `no`, even where people speak of a buffer zone or a demilitarised one.

**`owner`**: write a code here only when two things are true: a lease or a treaty is the ground on which the holder runs the land, and the holder itself says that the land belongs to another state. The code is that other state's. In every other case write `-`. When a town and land were leased together, the two are one place.

No quote is needed where these two fields say that there is nothing (`zone` = `no`, `owner` = `-`); let `doubt` tell where you looked.

**`holder`**: which state or authority runs the place? It is the one that has officials, border guards, soldiers or police on the land. Where no one is present, it is the one whose ships or officials were the last to be sent there to enforce its rule. Give the two-letter code of ISO 3166-1. For an authority that has none, take its usual English name, joined into one word by underscores (`Northern_Cyprus`), and spell it alike in every row. `EH` stands for the Sahrawi Republic.

- If daily life is run by an authority with its own police and officials, that authority is the holder, even though another state's soldiers guard the land and it has agreed to that.
- Observers and peacekeepers whom an international organisation has sent never count as a holder.
- Armed groups that fight their own state's government without calling their land a state of its own are no authority, even when they have formed a government for the entire state. The state is the holder of their land; `doubt` names the group.
- When there are two holders and each has its own part, ask whether you can tell where one part stops and the next starts: by a river, a treaty line, a line of control, or islands listed by name.
  - You can: they are two places. Each gets a row in `places.csv`, its name followed by the holder in brackets, and answers of its own.
  - You cannot: the value is `split`, and `doubt` names the parts. It is `split` in every case for a zone, a line or a pass which each side runs as far as the middle or as far as the other side's position, even one whose middle is marked.
- The bullet before this one gives way, and the land remains a single place, when both of these are true. First, the holders have agreed that the land is one territorial unit, or that it is not divided by their sharing its administration, and not one of them has ended that agreement. Second, not one of them has made its part its own, whether by a decree or law in force or by running it as a state of its own. The `holder` is then the party to whose country the rest of the land belongs. Quote the agreement and put the other holders into `doubt`. Before relying on this, search for an end of the agreement or a more recent law.
- The value is `none` when two are present in the same part, or when there has never been anybody.
- When nobody is present, the last ten years decide:

| Who sent officials, patrols or ships in those ten years | `holder` |
|---|---|
| both, and no source tells of one turning the other away | `none` |
| only one | that one |
| neither | whichever came last |

- The value is `unknown` when you found no source telling who is there.

**`claimants`**: list each state or authority whose government calls the land, or part of it, its own. Put the codes in the order of the alphabet with a space between them. The holder belongs in the list only when it says this itself, for there are states that run land without claiming it. Where the holder says that it does not claim the land, put its words and their address into `doubt`; it decides whose land the place is drawn with. Write `none` only when a source tells you that the land is claimed by nobody, and `unknown` when you have found nothing on the matter.

- Whoever claims says: "this territory is ours". Having a building or a road there is no claim. The following are none either, unless they say whose the land is: objecting to what the other side does there, demanding that it go, using a word like "colonial", leaving a border off a map.
- Calls or plans to annex the land are no claim, nor are bills that have not been adopted and resolutions without binding force: they show that it is not yet the state's own.
- What a member state of a federation, or a province, says is counted as its state's word only when the state says it as well; neither is an authority of its own. A body that calls itself an independent state is one if it runs at least some land. A government in exile running no land is not.
- Where a treaty in force has shared out the place, neither side is a claimant of anything but its own part.
- For a claim to end there must be an act in force. Three kinds will do: a treaty; a change in the constitution or law of the claimant itself; a judgment on whose the land is, if the claimant accepts it.
  - A judgment is accepted when the claimant's government declares this, when it signs an agreement on carrying the judgment out, or when it has carried it out. While the claimant rejects it or is silent, it remains a claimant, and what it said is quoted in `doubt`.
  - No words of a politician or of the claimant's government bring a claim to an end, not even the words that the land belongs to the other side. The state remains a claimant, and words of this kind are not an `act`. School books, logos and maps in which the claimant omits the land do not end a claim either. The acts of an earlier government weigh as much as those of the present one.
- Reference works may not yet know a treaty or judgment of the last months. Read the newest news about the dispute first, then answer.

**`act`**: on what day did each claimant last say officially that the land is its own? Ask it of every claimant but one who is the sole holder; where `holder` is `none`, `split` or `unknown`, ask it of all claimants. An act takes one row, and its `value` is the code followed by the day, as in `XX 2020-05-17`; if the source is less exact, `2020-05` or `2020`. What you need is two acts that fall in two different calendar years out of the last ten, the present year being one of the ten. Within each source, begin with the newest and work backwards. The order of the places to look is fixed, and with two years found you are finished:

  1. encyclopaedia articles, both on the place and on the dispute: go to every footnote from the last ten years which reports something that the claimant's government said or did (this takes no search);
  2. a search joining the claimant's foreign ministry and the name of the place;
  3. a search joining the place and the United Nations or the regional organisation;
  4. a search in the language of the claimant;
  5. two searches joining the place and the government, the parliament or the head of state: the first with the earlier five of the ten years named in it, the second with the later five.

  Whatever acts have turned up by then are the ones to write down.

  Each of the five searches goes into `searches.csv` (`place,who,query,made`) at the moment you make it. The claimant stands in `who`. In `made` stands `yes`, or, for a search that you skipped or the search engine refused, `no`; such rows are to be made up before step 4 begins. "No act found" may be said only after all five, for otherwise a claim that nobody looked into would seem abandoned.

- These are acts:
  - an official map, a decree or a law that was issued in the year in question;
  - a hearing, a written pleading or an application before an international court, each counted in its own year;
  - a speech, note or letter addressed to an international organisation or to another state;
  - a resolution of parliament, or a press release or statement by the government, the head of state, or any ministry or government agency that speaks for the government. What an ambassador in office, a minister, or a spokesperson of a ministry or the government says counts in any setting, interviews among them.
- These are not: what a party, a governor, the speaker of parliament or one of its members says; the word of a person who has not yet taken office; a draft that has not been adopted; a paper from which its year cannot be seen; a remark which the government itself described as personal.
- The act must reach the place, in one of two ways. Either the place is named in it. Or a wider area is named in it, with the words that this area is the claimant's own or that its limits are these and these, and an official map, a law or an earlier statement by the claimant, no matter from which year, shows the place to be within that area; then quote the act and put the map or law and its address into `doubt`. It follows that where the claim is written in the claimant's law or constitution, each statement by which the government upholds those limits is an act for all places within them.
- The words have to tell whose the land is: "our sovereignty", "ours", "occupied". A statement that the other side occupies the land is therefore also an act, provided that the claimant's official map or law shows the land as its own; it tells that the claim is alive. Objecting to an arrest, a visit or a road there without telling whose the land is: no act. Promising merely to defend the state, its independence or its unity, with no word on which land belongs to it: no act.
- When the two sides hold official talks on whose the place is, and the report names the place, both have an act in the year of the talks. Talks "about the border" in which the place is not named are no act.
- Something said or done about another place, or about the sea next to this one, is no act.

**Three questions about the edge** follow: `stated`, `unsettled` and `front`. Every one gets its own row, its own source and its own answer, even when you think that one of the others has decided the matter already. With `unsettled` and `front` you ask whether something has been said or reported, so a search that brings up nothing of the sort means `no`. With `stated`, `unknown` is allowed in one case only: a source names a text or a map that has the line, but you were unable to open it; `doubt` then says which. Lines are never guessed or drawn by you: the question is whether somebody has stated one. An island that a list lumps together with other land becomes a separate place. All places in the examples are invented.

**`stated`**: go round the whole edge: has somebody stated each stretch of it?

- `yes` for a reef, a rock or an island, whose edge is its shore.
- `yes` also when each stretch is of one of the four kinds below; `doubt` tells the kind of each. For every stretch you must have opened a text saying where the line runs at this place, or a map, good enough for drawing the place in step 5. Units with published borders are good enough, and so is a text that names the points of the line; an overview map that shows the place as a thin strip or a mark is not. You may also use a third publisher's map, if both lines are on it and it tells whose each one is.
  - A coast, or a state border that no one disputes.
  - A line stated by a claimant: as a river, as the borders of administrative units which it names, on its official map, or in a treaty to which it appeals. You need the claimant's own words or a source reporting them (*What a source must be*, 0). How far the claim goes cannot be learned from a former state, a park or a district that merely shares its name with the place.
  - Where the place is the land which both sides include, the national outline published by each side. It does not suffice that such maps are known to exist. Of several lines named by one side, the one it stated last is used.
  - Where the place stops within disputed land since another holder starts there, and `front` is `no` at that point: the line to which each side holds, drawn by an open map, a neutral publisher or a party. Before saying that no dataset or map has it, search for one. A line is not made of names of towns.
- `no` in all remaining cases, such as sources that offer nothing but a size, a direction or a name.
- Where nobody claims the land, or its holder does not, put the same question to whoever states the edge.
- *Invented example, `yes`:* the constitution of Quillia names the counties of Dorn and Nether Dorn as Quillian land; Brenmark runs both. Brenmark's official atlas shows the borders of the two counties, and on the one side that they leave open the edge is a coast.
- *Invented example, `no`:* a magazine reports that Quillia claims "a strip of forest, some 120 km², east of Velm". Where the strip begins or ends stands in no statement, law or map.

**`unsettled`**: is there a stretch of the edge about which both governments themselves say that no border has been agreed there and that its course has still to be settled between them?

- `yes` when both say this. By "both" are meant the two authorities or states which meet at the stretch. Their statements have to name the place, or a sector of the border that contains it. For each of them take its most recent statement of this kind, however old. That they are negotiating does not suffice.
- `no` when it is not said by both. The clearest case is that one of them calls the border already fixed by an old line, by custom or by a treaty. For this it has to name that line, custom or treaty; saying that the land belongs to it does not yet say that the border is fixed.
- `no` also for a reef, a rock or an island: the shore is its edge, and there is no border there to agree on.
- `no` also where a text has agreed the border and only the marking on the ground is still to come.
- Wherever two states meet at the place, search for the words of each government on this question, and whichever answer you give, put what you found into `doubt`.
- *Invented example, `yes`:* Brenmark writes to the United Nations that it and Quillia have yet to agree on a border across the Hask marshes and will have to settle its course. Quillia's prime minister tells parliament the same about the marshes.
- *Invented example, `no`:* Brenmark calls the border in the Velm forest open and wants a commission to settle it. Quillia replies that it follows the watershed, as the protocol of 1887 laid down.

**`front`**: does a front in a war that has not ended form part of the edge?

- One thing decides before all others: if the line has stayed where it was since a ceasefire, the answer is `no`. Deaths and shots after that date alter nothing while each side stands where it stood.
- If that is not so, the answer is `yes` when a source from the last twelve months reports that people were killed there in fighting between the two sides. If only one of the sides says it, that does not suffice: it has to be reported also by the other side, by a neutral body, or by a news agency that does more than repeat the first.
- If nothing of the sort is reported, the answer is `no`.
- Its reach: the answer holds for all the land behind the front that hangs together and has the same holder and claimants, as far as the nearest line that stands still. Such a line is a ceasefire line, a state border, a coast between the piece and the front, or the border of a first-level unit (of the state that held the land before the war) if one side holds that unit whole. Not such a line are the border of a unit which it holds only partly, and an older line which the holder has passed in this war. The land on the far side of the line that stands still is a separate place; that line is its edge, and its `front` is `no`.
- *Invented example, `yes`:* the crest of the Tovar hills lies between the armies of Brenmark, to the north, and Quillia, to the south. Two months ago a news agency with its own reporters there named seven people killed when the two sides fought for the crest. It is the southern edge of what Brenmark holds.
- *Invented example, `no`:* a ceasefire between Brenmark and Quillia is in its ninth year. Last month a neutral body reported three people shot dead across the line, yet neither army has left the positions of the first day.

**`civilians`**: on the day of the edition, is the place somebody's home? Answer `yes` or `no`.

- What living there means: having one's home at the place all year round. If people come to fishing camps, huts or pastures only for a season, that is `no`. For hermits and monks, the place where they stay is where they live.
- `yes` when an official count, a census or a report by somebody who was there names an inhabited village or residents, in the last ten years.
- `yes` also when a source of this kind is more than ten years old, provided that nothing says the people left and nothing newer speaks of residents. Give its year in `doubt`.
- `yes` also when families live there, though it may be only for as long as one member works there. Signs enough are a spouse who came too, houses for families, or a school. A page without a date that names families loses, however, against a dated source which says that nobody but employees lives there.
- Settlers of one side, and people whom the holder has given no permission, live there like anybody else. A single family suffices, even in a long and otherwise empty place.
- Those who were driven out or fled and are unable to return do not live there, even with their houses still standing. Those who have returned do.
- `no` when a source says that the place is abandoned, uninhabited or lies under water, or when all the people it names are there for their work and without a family: workers on shifts, crews, lighthouse keepers, rangers, scientists, police, soldiers. How long they stay does not matter.
- `unknown` when no source says anything on the question and you have made two searches for residents (evictions, farms, a village, families), one of the two in the language of the country. They go into `searches.csv`, where `who` is `civilians`. A `no` has to rest on a source that says it; silence is no ground for it, and neither is what one would expect of such land.

## Part B: who is let in

Where a front (`front`) separates the place from the remainder of a piece of land, the rule is the whole piece's. Enter the piece in `places.csv` as a row of its own with the number 6 and answer part B there; its parts get no part B.

**`people`**: is the place anybody's home? Question and possible answers are those of `civilians` in part A. Where part A is answered for the place as well, take the answer over.

**`rule`**: compare this part of the country with the rest, for people who travel alone. Is there a group that must have something here which it need not have elsewhere in the country, or that is free here of something which the rest demands? By a group is meant everybody of one nationality or of several; citizens of the state itself who come from other parts of the country are a group too.

How to come to the one value:

1. Put the question once for foreigners and once for the state's own citizens from elsewhere in the country. Both answers go into `doubt`. The value is `none` only when both are `none`.
2. If the rules differ from group to group, the widest group goes first: `all`, after it `own`, after it the longest list (see `who`).
3. If several values are true for this group, and only then, the earliest in this row wins: `closed`, `visa`, `permit`, `visa_free`, `stay_limit`, `check`, `none`.

`check` means that immigration officers look at the passports of foreigners coming in from the rest of the country, say off a ferry or a domestic flight. It does not matter if every other part of the country does so as well, or if citizens have to show papers too.

If the value is `none`, then `who`, `unit`, `since` and `in_force` are `-`. But a rule that has been lifted without another taking its place is not `none`: enter that rule, and `no` for `in_force`.

- Start with two questions. Can a person whom the rest of the country has admitted come here on the strength of that alone, and for as long a stay? And is this place shut to everybody who needs a permission for the rest and lacks it? Twice yes means `none`, except where officers look at passports in the way told under `check`.
- Some nationalities may need a permission for the rest and yet be allowed to come here without any, or to stay here longer: then it is `visa_free`, or `stay_limit`.
- `visa` covers also a visa for this part that is unknown in the rest of the country. But where the ordinary visa is valid here as well, something that travellers may choose instead of it is only an offer, and that is `none`. The case that the ordinary visa is good here and a visa or permit of this place is the only other way in is such an offer: `none`.
- `closed`: travellers cannot get in at all, permission or no permission. As soon as there is a permission that a traveller is able to obtain, however difficult that may be, the value is `permit`; a permission for researchers, soldiers or staff alone is not counted. If a pass opens the place for some part of the year, that is `permit`.
- `permit` covers also a registration or card made out to the traveller by name, without which no one is allowed to enter or to board, even one that everybody receives and that has a price. It covers too a place that nobody can reach except by a booking with a tour company. Where money is the only thing demanded, the value is `none`, even if somebody checks the receipt. Having to register once one has arrived is `none`.
- `none` where nothing is concerned but: organised groups; people in transit; people coming to work or live there; residents from across the border; customs; a tax, a fee, or an insurance that one has to buy.
- `none` where a nature reserve, a community or a landowner gives the permission for its own land, even if the reserve takes up the whole place, and even if it is run by the state itself. The rule that counts is one made by the state, or by the government of this part of it, on who may be in the place as a whole, including its villages and towns. Which office applies it is of no importance, nor is its aim: crowding, nature, defence, immigration. Where the constitution or a law lets a community govern a unit of the first level, that community is the government of this part.
- "The rest of the country" means that which applies in most of the country's units of the first level. The unit that departs from it is the one that differs, even where it alone demands nothing: if a permit is needed in the others but not here, this one gets `permit` and a word in `doubt`, and the others get `none`. If nothing applies in over half of the units, or if officers look at passports on arrival in all of them, every unit differs from those beside it, and each is to be answered.
- If a possession of a state is neither an entry of `countries.csv` nor one of that state's units of the first level, the comparison is with that state and not with the land surrounding the possession.
- The rule asked for is the one of the place's holder.

**`who`**: to whom does the rule apply?

| Value | It applies to |
|---|---|
| `all` | all foreigners; or all but people with listed reasons or the citizens of listed states; or just every visitor |
| `own` | the state's own citizens from elsewhere in the country, when `all` is not true |
| a number | citizens of listed states: the number of states on the list |
| `-` | `rule` is `none` |

If the list is limited in further ways (a reason of travel that any tourist may have, sex, age), count it as though it were not. When only a few states are listed, the rule does not make a territory; from which number on it does is known to the script.

**`unit`**: what kind of place have you been given? Consider this one alone, though others may have the same rule. Go down the list and take the first value that is true.

- `top`: a whole unit of the first level below the state, as listed in ISO 3166-2, or several such whole units forming one place (see step 2), with the rule holding throughout for the group in `who`.
  - It does not hold throughout if whole areas, towns or districts within the unit are free of it.
  - If it also extends into part of another unit, that part is left out: the place consists of the whole units, the answer is `top`, and `doubt` tells of it.
  - Where sources differ on how far the rule extends, travel advice ranks below the authority that applies the rule and below the rule's own text; and of two pieces of travel advice, the one naming exceptions ranks above the one naming none.
- `detached`: a group of islands, an island, or a part that no land connects with the rest of the country, if the rule was made for it alone and holds throughout it for the group in `who` (understood as under `top`).
  - If whole islands of a group are free of the rule, take them out of the place, name them in `doubt`, and answer for those that remain. Free districts or towns on an island are not taken out; because of them the answer is `other`.
  - When one law names islands of one group together and treats them alike, they are one place.
  - The rule was not made for this place alone if it was made for a kind of place, or for a list of places which are not of one group, even one that has this place on it: a model law applied by many communities or councils, islands in different seas, all border zones, all reserves.
- `other`: whatever is left.

**`since`**: in which year did the rule begin? If it came back after having been lifted for more than a year, give the year of its return.

- Among several years in the sources, choose the earliest from which on a rule with the same value of `rule` was in force with no break longer than a year. When a new law carries the same rule on, that is no new beginning.
- When no source tells the beginning, give the year of the oldest source showing the rule in force and put "or earlier" into `doubt`. Also make two searches for older sources, one of the two in the language of the country and for news, and enter them in `searches.csv` with `since` as `who`. The copy of a page in a web archive counts as a source of the day when it was copied.
- If a source is known to exist but cannot be opened, it is not a source; find another one with the same content.
- `unknown` is left for the case that nothing older than a year shows the rule.

**`in_force`**: does the rule apply now?

- `yes` when the rule is found in the law's text as it stands today, on the page of the authority (or in a government's travel advice) as you read it today, or in another source that holds (*What a source must be*, 0) from the year of the edition or one of the three calendar years before. A source is as old as the day on which it was written, whatever the day on which you read it. If a page bears no day of its own, it does not count, unless it is the authority's.
- `no` when a source tells that the rule has expired or was lifted.
- `unknown` when the evidence is only weaker or older and two searches for newer sources, one of the two in the language of the country, have been made. Enter these in `searches.csv` with `in_force` as `who`; put the newest source, with its year, into `doubt`.

## What a source must be

0. One source is enough for a fact if it states the fact itself and is one of these: the text of the rule, the authority concerned, a person who was on the spot, or a publisher who tells where the information comes from. News agencies, magazines and newspapers pass as such publishers with their articles; travel tip sites do not. For `act`, `civilians`, `rule`, `who` and `in_force` three things are too weak: the page of a travel agent, a forum, and a page open to anybody's edits whose sentence has no footnote. Search for something better; failing that, the value is `unknown`, and the weak source goes into `doubt`.

1. Prefer the newest source that speaks about the day of the edition to the best known one. If two contradict each other, the later observation wins, and a newer article which only touches on the fact has observed nothing. If both are of one year, a source that merely repeats others loses to the authority concerned or to one that was on the spot. `doubt` names the source that lost.
2. You may enter through Wikipedia and quote it, giving the address of the revision that you read (`oldid`). But where the fact decides something and the footnote can be opened, go on to the footnote.
3. Better an old source than none; its year goes into `doubt`.

## What you hand over

Two tables. `facts.csv` has the columns `place,field,value,source_url,quote,doubt`; in `place` stands the number of the place if it has one, otherwise its name from `places.csv`. `searches.csv` is described under `act`.

## Before you finish

- Run `python3 process/3-check.py facts.csv --searches searches.csv`. It must report no unknown value, and no claimant without acts for whom a search is missing.
- Let a script open every page once more and look for the quoted passage: each quote must stand on the page given in its row.
- Count the rows of each place: precisely one for each of `zone`, `owner`, `holder`, `claimants`, `stated`, `unsettled`, `front`, `civilians`, and/or for each of `people`, `rule`, `who`, `unit`, `since`, `in_force`. For `act` there may be several or none. Leave out `area_km2` and `drawn`, which are written in step 5.
