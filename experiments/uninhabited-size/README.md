# How large must an uninhabited disputed place be to get a territory of its own?

## Question

R051, R052 and R050 (as amended by D063) give a disputed place a political territory of its own only when civilians live there. The owner proposed on 2026-12-22 that a very large place whose outline is known should get one even without residents, so that Shaksgam does not stay inside China under every point of view, while islets stay special places. The agent proposed 1,000 km² without a check; the owner asked for the check first. What does each threshold add, over **every** special place that has no sourced residents?

Assumes nothing adopted: the size rule is a proposal. The rest is as in force (R045, R047, D063, D070, D071). Profile: `S1-product-v1`.

## Related

R050–R052, R045, R047; D045, D046, D063, D070, D071; Q024 item 7. Issue [#22](https://github.com/uncovering-world/travel-regions-extraction/issues/22).

## What would change our mind

- No gap in the sizes: if places spread evenly over the scale, any threshold is arbitrary and a size rule is the wrong tool.
- A threshold that adds many places nobody can point to a benefit for, or none but Shaksgam at every sensible value (then it is an exception for one place, not a rule).
- Large places that would enter by size but have no known outline, or whose claim is dormant: then those conditions, not the size, do the work.
- Places counted as uninhabited only because the fact is missing.

## Method

`python3 experiments/uninhabited-size/run.py` (standard library) takes every special place that is not a lease and has no residents in the register (89 places) and joins the register's area and claims with `inputs/areas.csv`: areas measured on GADM 4.1 and Natural Earth 5.1.2 geometry or read from a source, and what was checked on 2026-12-22 about residents, outline and official steps. A dispute made of separate pieces is counted piece by piece. For each threshold it lists the places that would enter: claimed by another party, not known to be inhabited, claim not known to be dormant. Siachen is left out: the territory it lies in already has the same holder and claimant.

## Result

| Threshold, km² | Would enter, outline known | Large enough, but no outline checked |
|---|---|---|
| 1,500–4,500 | Shaksgam (4,577) | — |
| 1,100–1,400 | + Southern Patagonian Ice Field (1,409) | — |
| **310–1,080** | + Nelang on the India–China line (1,085) | — |
| 270–300 | + Kaurik and Shipki (308) | — |
| 50–250 | + Barahoti and Lapthal (258) | Doklam (269), Armenian border heights (215), Wadi Halfa (210), Danube pockets (100), Susta (50) |
| 5–40 | + Minerva Reefs, the Scattered Islands, Ukatny | + Doi Lang, Noktundo, Wake, Senkaku, Navassa, Glorioso |

- The result is the same for every threshold from about 310 to 1,080 km²; 1,000 lies at the edge of that range (one GADM unit of Nelang measures 984 km²), 500 lies well inside it.
- Of the three places in that range only Shaksgam passes every test today. For the ice field and Nelang, residents and recent official steps are unchecked; Nelang's villages were evacuated in 1962 and are being resettled. The ice field also needs R058 changed: an undelimited stretch is a special place now.
- Five of the 89 places are inhabited after all: southern Belize, Sakteng, Greater Tunb, the north of the Bhutan–China border, and Ivangorod with Pechory. That is a missing fact, not a case for a size rule.
- Two dormant Libyan claims (25,000 and 32,000 km²) stay out only because the claim must be pressed.

**Bounds.** The area is unknown for 41 places. Most are river islands, summits, islets or lines. Al-Fashaga, the Saudi–UAE border, the Ladakh buffer zones and the Sudan–South Sudan and Ethiopia–Somalia borders could be large; no outline is recorded for any of them, so none could enter now.

### Second round, 2026-12-23: does the size matter to anyone?

The first round only showed where the list does not change; that is no reason for a number, and the owner said so. Three direct checks:

1. **Counting places.** No place with a known area and no known residents contains a catalogue point (22,834 points of 2026-12-22), except the Armenian border heights, where only a circle was tested. A territory of its own changes nobody's count for Shaksgam, the ice field, Nelang or any islet (`catalogue.py`, `outputs/catalogue.txt`).
2. **What is seen.** The only effect is the map under a claimant's point of view. Side of the place when the claimant's whole country fits a 1200 × 800 map (`visibility.py`, `outputs/visibility.txt`): Shaksgam 19 px (India), the ice field 7 to 9 px (Chile, Argentina), Nelang 5 to 6 px (China), Kaurik with Shipki and Barahoti 3 px. On maps drawn at that size, with and without the change, Shaksgam shows as a notch in the border and the others are not noticed without a pointer to them.
3. **Practice.** No source read gives a reason for a number near 500. CShapes codes territorial changes from 10,000 km² "to keep the effort manageable" ([R Journal 2010](https://journal.r-project.org/articles/RJ-2010-004/RJ-2010-004.pdf)). Natural Earth states no minimum and notes that small disputed areas "could be better symbolized with a point symbol" ([10m disputed areas](https://www.naturalearthdata.com/downloads/10m-cultural-vectors/10m-admin-0-breakaway-disputed-areas/)), which is what special places are.

### Third round, 2026-12-23: which number makes the fewest mistakes?

`optimum.py` (needs shapely and pyproj; `outputs/optimum.txt`) frames each claimant's country as Track Your Regions does (50 px of padding) and calls a place legible when it covers the published minimum legible area of 0.25 cm² (18.9 px a side at 96 px to the inch; [Cornell map-scale table](https://www.css.cornell.edu/faculty/dgr2/_static/files/pdf/MapScales.pdf), "Vink Definition"). A mistake is a legible place left out, or a territory no claimant can see.

All 38 claimed places with a known area, on a 1600 × 1000 map:

| Threshold, km² | Visible, left out | Added, not visible | Mistakes |
|---|---|---|---|
| 1 | 0 | 18 | 18 |
| 50 | 0 | 6 | 6 |
| 100 | 0 | 5 | 5 |
| 250 | 2 | 4 | 6 |
| 500 and 1,000 | 3 | 2 | 5 |
| 1,400 | 3 | 1 | 4 |
| **1,410–4,577** | 3 | 0 | **3** |
| 5,000 | 4 | 0 | 4 |

The three left out (Doklam for Bhutan, the Armenian border heights, the Danube pockets for Croatia) have no checked outline and could not enter at any threshold. Among places with a checked outline the interval makes no mistake.

Inside the interval the number should stand farthest from both neighbours, because areas differ between sources (Shaksgam: 4,577, 5,180 and 5,316 km²). The best is the geometric mean of 1,409 and 4,577, which is 2,539; rounded, **2,500**. It sorts both right even if an area is wrong by a factor of 1.7; 2,000 allows 1.4, 1,500 only 1.06.

Limits: the result needs a large map. At 1200 × 800 Shaksgam measures 18.4 px, just under the published size, and on a phone 7.5 px; the ice field stays at less than half of Shaksgam on both computer screens. Half of the 74 claimants have maps on which less than 643 km² is already legible, so one number is coarse for small countries.

## Conclusion

2,500 km², outline known, claim pressed. Adopted by the owner as [D089](../../docs/decisions.md) (R069), 2026-12-23.

The decision, step by step:

1. **What the rule is for.** Land where nobody lives normally stays with its holder and gets a point on the map. For a very large place that makes the map wrong for the country that claims it.
2. **What size changes, and what it does not.** Of the large places with an outline none holds a catalogue point, so no count of visited places changes. Only the map does. The right threshold is therefore the one that makes the fewest visible mistakes on it.
3. **The mistakes, counted.** A low threshold adds territories nobody can see (18 at 1 km², 5 at 100 km²). Too high a threshold loses Shaksgam (4 mistakes at 5,000 km²). The fewest, 3, are made anywhere between 1,410 and 4,577 km², and those 3 places have no checked outline, so no number would let them in.
4. **One number from the interval.** The nearest place that must stay out measures 1,409 km², the one that must come in 4,577 km². Sources disagree about areas, by 16% for Shaksgam, so the number should be equally far from both in proportion. That is 2,539 km², rounded to 2,500.
5. **When to look again.** When one of the three places gets a checked outline, when a new claim above 1,000 km² appears, or when Track Your Regions frames countries differently: run `optimum.py` again.

The rule selects Shaksgam today. The earlier proposals (1,000, 500, 2,000) are withdrawn.

## Status

Concluded, 2026-12-23.
