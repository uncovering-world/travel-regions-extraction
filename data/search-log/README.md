# Where we have looked

The other tables of `data/` hold what was found. This one also holds where somebody looked and what came of it, so that next year's check starts there and nobody mistakes "nobody looked" for "there is nothing".

| File | One row is |
|---|---|
| `searches.csv` | a web search: the place, what it was `about` (a claimant whose statements were looked for, or a field of [3-facts.md](../../process/3-facts.md) such as `civilians` or `since`), the words, and what the run had `found` on this question in the end |
| `pages.csv` | a page that a fact rests on, with the fields it was used for |
| `entry_pages.csv` | a country: the pages read for rules of entry that hold for a part of it, and the parts that were found |
| `lists.csv` | a world list that the places were taken from |

`run` says who looked: `run2` is the second run from nothing ([from-nothing](../../experiments/from-nothing/README.md)), `round5-A` and so on are the readers of [rule-agreement](../../experiments/rule-agreement/README.md). `found` = `nothing` means that the question stayed without an answer in that run. Searches from before 2026-12-26 were not written down.

## Use

- **Next edition.** For each place open the pages of `pages.csv` and of the registers again, look for news on the same sites since `day`, then repeat the searches of `searches.csv`, first those that found nothing. After that look for new places.
- **A run from nothing must not open this folder**: it would no longer show whether somebody finds the same alone.
- **After each run or edition** add what was searched: `python3 data/search-log/collect.py <folder of the run> --run <name> --day <day>`. A search made while working on the registers by hand goes into `searches.csv` too, with `edition-<year>` as `run`.

A page that was only opened and not used is not listed. The quotes stand with the facts: in the registers of `data/`, and for the readers in `experiments/rule-agreement/answers/`.
