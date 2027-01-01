# Step 1: the day and the countries

## The day

The set describes the world on one day. Take the day you begin, unless you were given another. Write it down once and use it everywhere: "today" on all pages means this day. A thing that happens after it does not count.

`edition.json`: `{"day": "YYYY-MM-DD", "made_by": "person" or the model's name and version}`

## The places of the consumer

Track Your Regions, for which the set is made, has a list of places that travellers go to, now or soon. Whoever gives you the task gives you the list: `catalogue.csv`, `name,lat,lon`. Step 5 needs it, to know where an outline has to be found and where a border has to be exact; "a place of Track Your Regions" on all pages is a row of it. It does not say which land is to be looked at: steps 2 and 3 are done for the whole world, and do not use it. If you were given none, say so in the report, and go on as if no land had such a place.

## The countries

Every entry of ISO 3166-1, the standard's list of countries and dependent territories with two-letter codes, is a territory from the start, whatever its status. Get the list from the standard's publisher; if its site cannot be read by a program, from a published copy that names its version, and compare the number of entries with the number the publisher states (if its page cannot be opened either, as an encyclopaedia quotes it).

`countries.csv`: `code,code3,name`, sorted by code. `name` is the English short name as the list gives it.

## Check

- The number of rows is the number of entries the publisher states. No code twice.
- `sources.csv` names where the list came from, its version, the day and the sha256.
