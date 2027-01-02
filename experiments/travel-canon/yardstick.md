# The yardstick

Written on 2027-01-02, before any method ran ([#34](https://github.com/uncovering-world/travel-regions-extraction/issues/34)). It does not change to suit a method. If it turns out to be wrong, the change is dated here with its reason, and every method is measured again.

## What a good travel region is

A piece of land of which a traveller says "I was there" and another traveller knows what is meant. It is worth a trip of its own, and who has seen its main places has seen the region. It is not so large that two people who both "were there" had nothing in common, nor so small that nobody would name it as the aim of a trip.

## What must hold

A result that breaks one of these is not measured further.

1. Every base unit of the country is in exactly one region (R003, R004), on one level (R005).
2. A region lies in one political territory (R041). Exception: disputed land without a place, and without one that is expected, joins a neighbour (ADR-0356 of Track Your Regions).
3. A region is one piece on the map; islands may be joined to it.
4. Every region and every border has a reason that a person can read: the rule and the numbers it was decided on.
5. No list of favourites. A written exception names its condition and its source, and is counted.
6. The same input gives the same result.

## Three questions our earlier texts answer differently

The experiments answer them; none is decided beforehand.

- **May a program compose a region that no source names?** ERP does, the rules of July do not. Allowed here. Measured: how many regions have a name people use, and what the others could be called.
- **May popularity, population or language decide a border?** Allowed. Each is added separately, so that it is seen what it brings and how much moves when it changes.
- **May a travel guide be a source?** Yes, but what a method reads is no proof for it. It is then measured by the other guides only.

## The countries

What is said of them comes from the [scale survey](../stage2-scale-survey/README.md) and [the survey of guides](../../docs/research/2027-01-02-how-others-divide-the-world.md).

| Working | Why |
|---|---|
| Italy | official regions are the ones guides use |
| Thailand | 78 official units, far more than guides have regions |
| Japan | 47 prefectures; the guides agree with each other |
| Nepal | the guides differ; a destination of its own, Everest, below any official grouping |
| Tanzania | the guides differ; few data; Zanzibar |
| Russia | official units are about as many as a traveller's list has; large empty land |
| United Kingdom | 4 nations or 221 units, nothing between |
| Indonesia | islands |

| Control | |
|---|---|
| Türkiye, China, France, the United States, Peru, Chad | No method is tuned on them. Their results are written but not opened before the comparison, and nobody who builds a method reads their reference divisions |

## What is measured

**1. Agreement with independent guides, by pairs of places.** For every country two or three guides that do not copy each other are read: which destinations each puts into which of its regions. Take every pair of destinations that at least two guides have. If all of them put the two together, the method should; if all keep them apart, it should too; where they differ, the pair says nothing. Two numbers: the share of the pairs kept together rightly, and the share kept apart rightly. No border of a guide is needed, and regions of any number can be compared. Where the guides have larger regions than we want, only "kept apart" counts.

**2. Size.** Regions per country; their area; how many places of the consumer's catalogue each holds (counts only). Reported, not judged by a target. About 1,300 in the world is an expectation.

**3. Steadiness.** Each parameter is moved by a quarter up and down. Of the pairs of places that are together before or after, the share that is together both times. Below 90%, the borders are accidents. (Changed on 2027-01-02 after the [first look](README.md#first-look-2027-01-02-erp-on-italy-and-thailand-with-crude-data), before any measurement: "together or apart as before" would count the many pairs that are always apart and hide every change. This is stricter.)

**4. Names.** The share of regions that match a region a published source names: nine tenths of its places lie in the named region, and nine tenths of that region's places lie in it.

**5. Named cases.**

| Has to come out | Must not come out |
|---|---|
| Tuscany, Sicily, Hokkaido, Bali, Kaliningrad as regions of their own | Thailand as 78 regions |
| the Scottish Highlands apart from Edinburgh and Glasgow | Everest in one region with Kathmandu |
| Everest with its valleys apart from Kathmandu | a region with one large city and empty land the size of a country |
| Zanzibar apart from the mainland of Tanzania | a region that nobody can name or describe |

In the control countries the cases are Provence and Hawaii, and not the Sahara as one region with the south of Chad.

**6. Reading.** A map and a list for each country without the name of the method. For every region: right, wrong because, cannot tell. First two readers who do not know which method it is, then the owner, for two countries of their choice and for every region the readers disagree on.

## When a method passes

- Everything under "what must hold".
- Every named case.
- Nine of ten regions of every control country are read as right.
- Steadiness of 90% or more for every parameter.

The agreement with guides and the names do not decide alone; they explain why a reader says "wrong". Of two methods that pass, the one with fewer parameters and exceptions wins.

The numbers are a proposal of 2027-01-02, set by the criteria of [deciding.md](../../docs/deciding.md). The owner may set the pass mark otherwise before the control countries are opened.
