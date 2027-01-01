---
name: ctr-build
description: Use when asked to make the political territory set of the world, wholly or one step of it, from nothing or as the next edition - "build the map of the world", "collect the territories", "prepare next year's edition", "rebuild from scratch" - or when a source it is built from has changed or disappeared.
---

# Build the political territory set

The process is written once, for people and agents alike. The rules are on one page, `process/rules.md`; this skill holds none. It only says which page is yours; follow that page to the letter and add nothing of your own.

| You were asked to | Read and follow |
|---|---|
| make the set from nothing, or one step of it | `process/README.md` |
| bring an existing edition to a new day | `docs/release-process.md`, "Prepare the next edition" |
| build the package from the tables that are in the repository | `docs/release-process.md`, "Build the edition"; it is `make from-scratch` |
| replace a source that changed or is gone | `docs/release-process.md`, "When a source has changed or gone" |

When the set is built, check it with `ctr-check` and show it with `ctr-report`.

From nothing means: copy `process/` into a new empty folder outside the repository and work there, without opening the repository's `data/`, `experiments/` or `docs/`, so that nothing of the earlier result leaks into the new one.

Before a step with web searches (steps 2, 3 and 6, a new edition, a source that is gone), run `printenv CLAUDE_CODE_MAX_WEB_SEARCHES_PER_SESSION`. Missing or below 4000: advise the person, once and before starting, to restart with `CLAUDE_CODE_MAX_WEB_SEARCHES_PER_SESSION=4000 claude --resume`, and say why: all agents of a session share one limit, and refused searches make claims look given up. "Before you begin" in `process/README.md` says what to do if they do not.

If you hand a step to another agent, give it the folder and the number of the step, nothing else. An explanation it needs and does not find on the page is a defect of the page: write it into the page.
