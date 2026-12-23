# Step 2: find the places whose status is not ordinary

**Under test** (`experiments/rule-agreement` in the project): the wording changes where two people who followed it came to different results.

You start from `countries.csv` alone. The result is a list of all places in the world, on land, for which "whose is it, and who lets you in?" has no ordinary answer on the day of the edition.

## What counts as a place

A piece of land counts if at least one of these is true:

1. Two states or authorities say that it is theirs, or one says so about land that another runs. An authority that calls itself a state counts like a state.
2. A state runs it under a lease or a treaty, and both sides say that it belongs to the other.
3. An agreement or a resolution of the United Nations makes it a zone where neither side's ordinary rule applies: a buffer zone, a neutral zone, land that two states run together. Land that one state runs as usual, but may not fortify, does not count.
4. No state says that it is theirs.
5. Two states meet there and have not agreed where the border runs on that stretch. The place is the land between their two lines.
6. A foreign visitor travelling alone enters it under another rule than the rest of the country (its own visa, visa-free entry, permit, limit of stay, or no entry), and it is one of these: a whole unit of the first level below the state; an island or group of islands; a part with no land connection to the rest. Leave out towns, districts, border strips, nature reserves, military sites and single crossings, whatever their rules.

Also list a place for which one of 1 to 5 was true and was settled within the last ten years by an agreement or judgment in force; its `status` is `settled`.

Leave out:

- an entry of `countries.csv` as a whole, unless 1 is true for all of its land; a member of the United Nations that only some states do not recognise is not such a case;
- sea and seabed, and reefs that are never above water at high tide, unless a state has built on them;
- a dispute inside one country between its own parts;
- a claim that no government makes, only a party, a movement or a person;
- single buildings, embassies and airports.

Land for which a treaty in force sets all claims aside is one place, whatever the claims overlap.

**One place or several?** Land with the same holder and the same claimants is one place if it hangs together or is one group of islands. Where the holder or the claimants change, a new place begins. A part for which 6 is true is a place of its own, also inside another place.

## How to search

**For 1 to 5:**

1. Find lists made by others: at least two that cover the whole world and come from different publishers, one of them a dataset with map features; and one more for each of 2, 3 and 4 alone. Take lists that name their sources and were changed within the last two years.
2. Go through every row of every list. Each row ends either in `places.csv` or in `left_out.csv` with the reason. Let a script count that no row is lost; judge the rows yourself.
3. For every place that you now have, open one page about it and look whether parts of it have another holder or other claimants, and whether it names similar places nearby that you do not have.

**For 6:** no list is complete, so go country by country. For every row of `countries.csv` open a page about who may enter that country and how (an encyclopaedia's page on its visa policy; if there is none, the page of its immigration authority), and read it for parts of the country with a rule of their own. Write one row for each country in `entry_checked.csv`, also when you find nothing. A script may fetch the pages and mark the names of the country's first-level units, its islands, and the words "except", "permit", "region", "island", "province", "zone"; read around every mark yourself.

Stop when every row of every list and every country is accounted for.

## Result

- `places.csv`: `name,lat,lon,questions,parties,status,found_in,source_url`. `name` is the usual English name; `lat`, `lon` a point inside, from a source; `questions` the numbers above that are true; `parties` the states or authorities concerned, ISO 3166-1 alpha-2 codes where they have one, the holder first; `status` is `now` or `settled`; `found_in` the lists that have it.
- `left_out.csv`: `list,row,reason`.
- `lists.csv`: `list,url,version,rows,why_chosen`.
- `entry_checked.csv`: `country,page,parts`; `parts` is `none` or the names.

## Check

- For every list: rows in `lists.csv` = its rows used in `places.csv` + its rows in `left_out.csv`.
- `entry_checked.csv` has every country once.
- No two places have the same name, or lie within one kilometre of each other, unless you can say how they differ.
