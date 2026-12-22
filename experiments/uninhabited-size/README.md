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

## Conclusion

A size rule works: sizes leave a wide range where the threshold does not matter. The first proposal of 1,000 km² was at the edge of it. Proposal: **500 km² per connected piece**, with the outline known and the claim pressed. It does not support giving territories to islets, and it says nothing about how these territories relate to travel regions.

## Status

Concluded, 2026-12-22. The threshold is the owner's decision.
