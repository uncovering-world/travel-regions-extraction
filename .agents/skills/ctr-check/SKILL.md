---
name: ctr-check
description: Use when somebody asks whether the political territory set is right, checked, reproducible or ready for release; after tables, rules, outlines or the map were changed; when a set made from nothing is to be compared with the edition; or when a check fails or reports findings.
---

# Check the political territory set

The checks are written once, in `docs/release-process.md`, "Check": four kinds, each for what the others cannot see. Read that section and do what it says; this page only says where to begin.

| You have | Begin with |
|---|---|
| changed tables, rules or code | kind 1: `make check` |
| changed an outline or the map | kind 2: `make check-map`, then look at the pictures of every area the change touched |
| a set made from nothing | kind 3: `compare_land.py`, then a cause for every difference, from the sources |
| the question "is it ready for release?" | all four, and a line for each: done, when, on which commit, with what result |

Python is `.venv/bin/python` after `make setup`, or any Python with `requirements.txt`; GADM is read from `$GADM_GPKG`.

## The answer you give

1. What you were asked, in one sentence: yes, no, or what is missing.
2. One line for each kind of check, with its numbers and the commit. A kind that was not done is a line too: "not done".
3. Findings that nobody has judged yet, with your judgement of each or the words "not looked at".
4. What the checks do not show: equal answers are not true answers.

An exit code of 0 from a check of the map means only that it ended. Its findings are listed, and somebody has to look at them.

To say that a release may go out is the owner's (`docs/deciding.md`). When the owner has said it, the release is made by `tools/release.py` (`docs/release-process.md`, step 13), not by hand.
