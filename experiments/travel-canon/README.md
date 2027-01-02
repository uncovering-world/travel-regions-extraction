# The search for the way to build the travel canon

**Experiment, not the canon.** Issue: [#28](https://github.com/uncovering-world/travel-regions-extraction/issues/28). Every method runs on the same countries and the same data and is measured by the same [yardstick](yardstick.md), written before the first run.

## Question

By which rules can the world be divided into regions of the size people travel to and tick, so that anybody who follows them gets the same regions and a traveller finds them right? [Nobody we know of has such rules](../../docs/research/2027-01-02-how-others-divide-the-world.md).

Assumed: the released political territory set ([political-territory-set-2026](https://github.com/uncovering-world/travel-regions-extraction/releases/tag/political-territory-set-2026)) and its base units. Stage 2 only refines Stage 1 (R041). Nothing here is adopted.

## What would change our mind

Written on 2027-01-02, before the first run.

1. **Official divisions alone pass the yardstick** in most working countries: then the cleverer methods have to earn their cost, and the canon can be a level per country with a few rules.
2. **ERP divides regions people know (Tuscany) or swallows empty land into whatever is next to it**, and neither a lower limit nor choosing the bases first mends it: then computing regions from small areas is no method for the whole world, and at most a check on the borders of another.
3. **A method is right in the working countries and wrong in the control countries**: it was tuned, and it is out.
4. **A small change of a parameter moves many places to another region** (below 90% of the pairs of places unchanged for a change of a quarter): its borders are accidents of the parameter.
5. **No method passes**: a second round, as #42 says.

## Order

1. A simple first version of two methods on two countries, Italy and Thailand: official divisions ([#36](https://github.com/uncovering-world/travel-regions-extraction/issues/36)) and ERP ([#39](https://github.com/uncovering-world/travel-regions-extraction/issues/39)). It shows whether the data and the yardstick work.
2. The data and the bench for all working countries ([#35](https://github.com/uncovering-world/travel-regions-extraction/issues/35)), then the other methods.
3. The control countries, once, at the comparison ([#42](https://github.com/uncovering-world/travel-regions-extraction/issues/42)).

## Status

Begun on 2027-01-02. No method has run yet.
