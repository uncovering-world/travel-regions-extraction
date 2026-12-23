# Do two people who follow the rules get the same answer?

**Experiment.** Asked by the owner on 2026-12-23: the rules must be so clear that a person or a model who follows them gets the same result; where two results differ, the rule is to be mended. Proposal it belongs to: [process-and-editions.md](../../docs/proposals/process-and-editions.md).

## Question

`experiments/stage1-list/run.py` decides from facts which place is a territory; the same facts always give the same answer. Chance can enter only through the facts that a person or an agent fills in. Which of these fields do two independent readers of the same guide fill differently, and does the difference change whether the place is a territory?

Profile `S1-product-v1`; rules as in force on 2026-12-23.

## What would change our mind

Written before the first run.

- **A field is clear** if both readers agree on it in at least 95% of the places. Below that its definition is rewritten and tested again, on places not used before.
- **A field does not matter as it stands** if readers differ on it and the outcome is the same every time. Then it is made simpler instead of clearer.
- **The register is wrong** where both readers agree with each other, against the register, with sources.
- **The search is the problem, not the rule,** where the readers rest on different sources that say different things. Then the guide must say which source wins or when to stop searching.

## Method

1. A random sample of the register's areas, by kind (`inputs/round1_places.csv`: a number, a name and a point, nothing else; seed 20261223). `round1_key.csv` ties the numbers to the register.
2. Two agents with no knowledge of the other's work get the places and the guide (`guides/`), nothing else, and may use the web but not this project. Each answer has its source and a quoted passage.
3. `compare.py` compares the two with each other and with the register, field by field, and applies the decision rules to each set.

Round 1 uses the definitions as they stand in [UPDATING.md](../../data/disputed-areas/UPDATING.md) and in the rules, put together in one page.

**The list of places is a step of its own** and is tested on its own. Two other agents get `guides/places1.md`, which says what counts as a place and how to search, with no list and no address. Their lists are compared with each other and with the register and the census of entry rules. Written before the run: the step is good when each list holds at least 95% of the places that made a territory in our edition, and every place that only one side has can be explained by a sentence of the guide.

In the whole run from nothing, which comes after these tests, no table is given: each step works on the result of the one before.

Limits: both readers are the same model, so they can share an error; the agents run in a session that knows the project's name, and they are told not to open it.

## Status

Running.
