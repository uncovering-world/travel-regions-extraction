# Step 1: the day and the countries

## The day

The set describes the world on one day. Take the day you begin, unless you were given another. Write it down once and use it everywhere: "today" on all pages means this day. A thing that happens after it does not count.

`edition.json`: `{"day": "YYYY-MM-DD", "made_by": "person" or the model's name and version}`

## The countries

Every entry of ISO 3166-1, the standard's list of countries and dependent territories with two-letter codes, is a territory from the start, whatever its status. Get the list from the standard's publisher; if its site cannot be read by a program, from a published copy that names its version, and compare the number of entries with the number the publisher states (if its page cannot be opened either, as an encyclopaedia quotes it).

`countries.csv`: `code,code3,name`, sorted by code. `name` is the English short name as the list gives it.

## Check

- The number of rows is the number of entries the publisher states. No code twice.
- `sources.csv` names where the list came from, its version, the day and the sha256.
