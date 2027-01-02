# How others divide the world for travellers

Read on 2027-01-02, for [#33](https://github.com/uncovering-world/travel-regions-extraction/issues/33). Question: is there a known method for a flat, gapless set of regions of the size people travel to (Tuscany, Hokkaido, Bali), which anybody can repeat, and which of our five planned methods have to change? Findings and proposals only; nothing here is adopted.

The evidence, with quotes and addresses, stands in three parts: [clubs and trackers](2027-01-02-how-others-divide/clubs.md), [official bodies and guidebooks](2027-01-02-how-others-divide/official.md), [research and open data](2027-01-02-how-others-divide/research.md). Three AI helpers read the sources. The claims marked ✓ were opened again for this page and the words found there.

## Answer

**No such method was found.** Everybody who divides the whole world splits the task in two: how many regions a country gets, and where the borders go. Rules exist for the first. The second is left to people.

| Who | How many | Where the borders go | Can it be repeated? |
|---|---|---|---|
| NomadMania | a score of 12 inputs, with many exceptions | "a different issue, usually decided based on a country's own administrative divisions or sometimes based on geographical or cultural factors" ✓ | the score yes, the borders no |
| Travelers' Century Club, DXCC (radio) | tests in kilometres, people and status | the outline of a state or an island group | mostly; but they do not divide the inside of a country |
| Most Traveled People | the finer of several older lists | the same | no |
| SISO, frozen ISO 3166-2 | the official units | the official units | yes; Slovenia gets almost 200, Kazakhstan 14 |
| Tourism ministries (Brazil, Japan, Thailand, Türkiye, Peru) | no number | areas apply, are named by decree or drawn in workshops | no, and most leave gaps |
| UN Tourism's framework | no number | "Generation of boundaries based solely on algorithms is not recommended" ✓ | no |
| Labour market areas (Eurostat, United Kingdom) | follows from the rule | an algorithm over commuting, then a repair by hand: "The output of the algorithm may not be the final solution" ✓ | nearly; but it measures the way to work |
| Wikivoyage | "7 ± 2" on each level ✓ | "there is no single rule for regionalization" ✓, but "should never leave any gaps" ✓ | no |
| Lonely Planet, Rough Guides | no rule stated | no rule stated | no |
| Dietz and others 2020, trips of Twitter users | 942 regions on the third level ✓ | communities in the network of trips | with the data, which are not public; "varying granularities in different parts of the world" ✓ |

## What NomadMania's rules teach

The owner likes that there are written rules and does not share these. What to avoid, from their own published table:

- **Weights that are not weights.** The inputs are added in their own units. GDP "weighs 5%", yet gives a third of the score of the United States (305 × 0.05 of 46.2 ✓). An input has to be turned into a share or a rank before it is weighted.
- **A hidden floor.** Six indices run from 0 to about 10 for every country, so that the median country has about two regions before its size is looked at. Andorra scores 3.6 ✓.
- **A number that depends on all others.** New data for one country moves every country.
- **Exceptions that undo the rule.** Greece had 8 regions at a score of 7.56 and got another. Nothing may be deleted ("protected by a grandfather principle" ✓), so an error stays.
- **A quota per country** says nothing about the size or the sense of one region. None of the lists read states what size a region should have.

## Where independent divisions agree

In Japan the three guides agree in outline and differ in whether Tokyo and Kyoto stand alone. In Italy the two publishers follow the official regions and differ in which small ones they join. In Nepal, Tanzania and Thailand they differ much more. So agreement with guides can be demanded in the first kind of country only. In the second a method has to be judged by reasons and by reading.

## What changes in our plan (proposals)

1. **The border inside a country is the real question.** The number of regions should follow from a rule about one region, not from a quota.
2. **ERP ([#39](https://github.com/uncovering-world/travel-regions-extraction/issues/39)).** Two things to try beside the written version:
   - *Dissolve the weakest.* ERP has an upper limit only ("not more than a trip") and never undoes a merge. Labour market areas have a lower and an upper value, trade size against cohesion, and dissolve the weakest area and give its parts away. That may keep Tuscany whole and empty land from sticking to anybody.
   - *Bases first.* Choose the places people stay at and give all other land to the base it is reached from. Peru's manual works that way, in workshops; Japan's zones have to hold a stay of two nights.
   - Cultural distance from the Social Connectedness Index (friendships between areas of 178 countries, CC0), where religion and ethnic data exist per country only. It measures closeness and migration too, so it is an experiment.
3. **Named regions, kept or divided ([#38](https://github.com/uncovering-world/travel-regions-extraction/issues/38)).** Wikivoyage has a published limit by content: divide above about nine destinations, no region below four or five. To be compared with "worth a trip of its own".
4. **The solver ([#40](https://github.com/uncovering-world/travel-regions-extraction/issues/40)).** The open max-p of `spopt` knows a minimum only and keeps a table of every area against every other: about 29 GB at 60,000 areas by calculation. So one country at a time. A newer variant (EMP) takes several conditions at once; its code states no licence.
5. **One method was missing: links between destinations.** Wikivoyage's articles name the next stops, and Wikipedia's clickstream (CC0) counts who reads which two places together. Groups in that network are regions nobody drew. Coverage follows the editors, and nothing makes the groups connected on the map, so it is rather a check of the others or one more measure of closeness than a method that can win alone. Filed as an experiment of its own, small.
6. **Editions.** When a region is divided, clubs give the visit to one part by hand or delete it. Ours needs a table from old to new (#43). NUTS adds what is worth trying: a least interval and a change too small to count.

Not usable: commuting zones and city areas (daily life, not travel), drawing vague regions from texts or photographs (one name at a time, overlapping), asking a language model for borders (answers vary with the wording), areas named by decree.

## Not known

- What ordinary users of these lists complain about: forums are closed to us, and only posts quoted by the clubs were read.
- Every Passport Stamp (broken certificate), the rules of Australia's tourism regions (pages down), the United States, regional tourism zoning in Italy, and writing on tourism regions in languages other than English.
- No open data on where tourists go from one place to the next were found for the whole world.
- Many research papers were read as abstracts only.
