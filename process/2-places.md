# Step 2: find the places whose status is not ordinary

**Under test** (`experiments/rule-agreement` in the project): the wording changes where two people who followed it came to different results.

You start from `countries.csv` alone. The result is a list of all places in the world, on land, for which "whose is it, and who lets you in?" has no ordinary answer on the day of the edition.

## What counts as a place

A piece of land counts if at least one of these is true:

1. Two states or authorities say that it is theirs, or one says so about land that another runs. An authority that calls itself a state counts like a state, as long as it runs some land. Land that a state holds by force although it does not say that it is its own counts too, if the state it was taken from wants it back.
2. A state runs it under a lease or a treaty, and both sides say that it belongs to the other: it decides who may enter. A base on which the host's own law and officers still decide who may enter the country does not count.
3. An agreement or a resolution of the United Nations makes it a zone where neither side's ordinary rule applies: a buffer zone, a neutral zone, land that two states run together. Land that one state runs as usual, but may not fortify or enter with soldiers, does not count.
4. No state says that it is theirs.
5. Two states meet there and have not agreed where the border runs on that stretch. The place is the land between their two lines.
6. For at least one group of travellers, who may enter it or for how long is ruled otherwise than for the rest of the country: a visa or permit of its own, entry without a visa, a limit of stay, no entry, or a check of foreigners' passports between it and the rest. The permission of a landowner, a community or a nature reserve for its own land does not count. A group is everybody of one or more nationalities; the state's own citizens from elsewhere in the country are one too. And it is one of these: a whole unit of the first level below the state; an island or group of islands; a part with no land connection to the rest. Leave out towns, districts, border strips, military sites and single crossings on the mainland, whatever their rules; but a unit of the first level counts also where the state calls its units districts or cities (ISO 3166-2 tells), and several whole ones under one permission are one place. A rule does not count if it is only about paying (a fee, a tax, an insurance), people in transit, organised groups, or residents of the other side of the border.

   An island or other land where nobody lives does not count for 6, however strictly it is closed: name it in `entry_checked.csv` with "(nobody lives there)" behind it, and do not list it unless one of 1 to 5 is true. Crews who take turns at a station, a reserve or a base do not live there; families do.

Also list a place for which one of 1 to 5 was true and was settled within the last ten years by an agreement or judgment in force; its `status` is `settled`. If one side rejects the agreement or judgment, or the claim only fell silent, the status is `now`.

Leave out:

- an entry of `countries.csv` as a whole, unless 1 is true for all of its land (then list it, even if the claim looks like a formality: step 3 finds out whether it is kept up); a member of the United Nations that only some states do not recognise is not such a case;
- sea and seabed, and reefs that are never above water at high tide, unless a state has built on them;
- a dispute inside one country between its own parts;
- a claim that no government makes, only a party, a movement or a person; land held by an armed movement that does not call itself a state;
- single buildings, embassies and airports.

Land for which a treaty in force sets all claims aside is one place, whatever the claims overlap.

**You do not decide here whether a rule counts.** Every part for which a page that you open speaks of a permit, a visa, a check, a limit of stay, a closed or a restricted area goes into `places.csv` with the number 6, also if the page is old or you think that the rule was lifted: step 3 finds out. The same if the page says that the *rest* of the country needs something and this part does not. Only a rule of which the page itself says that it has ended, with the year or the act, goes into `left_out.csv` instead, with these words. If you leave such a part out all the same, because it is a town, a district or another thing named under 6, write a row in `left_out.csv`: `list` = `6`, `row` = the part, `reason` with the words of the page and its address.

**One place or several?** Land with the same holder and the same claimants is one place if it hangs together or is one group of islands. Where the holder or the claimants change, a new place begins. (One exception, for land that its holders have agreed to treat as one unit: see `holder` in step 3.) If there is an edition before this one, keep its division: do not join or split its territories unless a fact about them has changed. Without one, a different division of land with the same holder and the same claimants is no error, because every point of view shows both the same, and step 3 answers for the whole piece. Still, do not cut it by provinces or districts only because a list has one row for each. No two places overlap: if you know lists that cut the same land differently, take one cut and name the other in `doubt`. A part for which 6 is true is a place of its own, also inside another place, and the larger place is then the rest without it.

Several units with a rule for 6 are one place if one and the same permission is valid in all of them, or if a source says that whoever was let into one may go on to the others without a new permission or check. Otherwise, also if no source says anything about it, each unit is a place of its own.

A part of an entry of `countries.csv` with the same holder and the same claimants as the entry itself is no place of its own for 1 to 5, wherever it lies: whoever's side one takes, it goes with the entry.

Of an entry of `countries.csv`, list the parts for which something above is true, not the rest that remains. If the places together take in all land of an entry, the entry itself has no territory left; that is no error.

## How to search

**For 1 to 5:**

1. Find lists made by others: at least two that cover the whole world and come from different publishers, one of them a dataset with map features; and one more for each of 2, 3 and 4 alone. Take lists that name their sources. Prefer one changed within the last two years; an older one may serve as the dataset, if you check each of its rows for what happened since.
2. Go through every row of every list. A row that names several places, each with its own location, gives several places; a row that names none ("several islands in the river") gives one. Each row ends either in `places.csv` or in `left_out.csv` with the reason. Let a script count that no row is lost; judge the rows yourself.
3. For every place that you now have, open one page about it and look whether parts of it have another holder or other claimants, and whether it names similar places nearby that you do not have.

**For 6:** two people do this, each alone, without looking at the other's tables; what one of them has found goes into `places.csv`, whether or not the other has it (if they cut the same land differently, take the smaller pieces and join those under one permission). No list is complete, and pages about a whole country often say nothing about its parts. So go country by country, for every row of `countries.csv`:

1. Open a page about who may enter that country and how (an encyclopaedia's page on its visa policy; if there is none, the page of its immigration authority), and read it for parts of the country with a rule of their own.
2. Open the entry requirements in one government's travel advice for that country, and read them for the same. If it speaks of permits for travel between parts of the country, or out of the capital, open the advice of two more governments: list every unit that one of them names as the one that needs none or that may not be left without a permit, not the others.
3. List the country's units of the first level (ISO 3166-2) that are islands or have no land connection with the rest, and those that the state calls autonomous, special or federal territory. Open the encyclopaedia's page of each, and of each inhabited island or group of islands that is not a unit itself but has an article of its own as closed, military, a prison or a restricted area; look for "visa", "permit", "immigration", "passport", "entry", "restricted". **A page that is silent is no answer.** Search once for the part by its own name (`<part> <country> permit passport foreigners visit`) and open what speaks of a permission or a check, if its page tells of no rule and it is one of these: a unit of the first level that is an island or a group of islands or has no land connection with the rest; a unit that the state calls autonomous, special or federal territory; an inhabited piece of the country that lies apart, inside or behind another state; a unit that a page names together with others that have a rule. In a country made only of islands this is not needed for each of them, only for those that lie apart from the main group.
4. Search once for `<country> region island special permit foreigners`, and open what names a part together with a rule, also a part whose own page you have read.
5. For each part whose page you opened and which speaks of nothing of the kind, write a row in `left_out.csv` too: `list` = `6`, `row` = the part, `reason` = "no rule on its page" and the address; if you had to search for it by name, "none found by name either".

 Write one row for each country in `entry_checked.csv`, also when you find nothing. A script may fetch the pages and mark the names of the country's first-level units, its islands, and the words "except", "permit", "region", "island", "province", "zone"; read around every mark yourself.

Stop when every row of every list and every country is accounted for.

## Result

- `places.csv`: `name,lat,lon,questions,parties,status,found_in,source_url,doubt`. `name` is the usual English name; `lat`, `lon` a point inside, from a source; if no source gives one, the nearest place that has one, and say so in `doubt`; never leave it empty; `questions` the numbers above that are true, separated by spaces; `parties` the states or authorities concerned, ISO 3166-1 alpha-2 codes where they have one, the holder first, separated by spaces; `status` is `now` or `settled`; `found_in` the lists that have it.
- `left_out.csv`: `list,row,reason`.
- `lists.csv`: `list,url,version,rows,why_chosen`.
- `entry_checked.csv`: `country,pages,parts`; `parts` is `none` or the names.

## Check

- For every list: rows in `lists.csv` = its rows used in `places.csv` + its rows in `left_out.csv`.
- `entry_checked.csv` has every country once. Every part of a country whose page stands in `pages` is in `places.csv` or has a row with `list` = `6` in `left_out.csv`.
- No two places have the same name, or lie within one kilometre of each other, unless you can say how they differ.
