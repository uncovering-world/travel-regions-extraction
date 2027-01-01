---
name: ctr-report
description: Use when the political territory set is to be shown to people - the owner, a reader from outside, anybody who does not know the project - as a page, a map or a presentation of the results; when the interactive report is out of date or has to be changed; or when somebody asks for a file of the map that may be passed on.
---

# Show the political territory set to people

There is one report for everybody: an HTML file built from the tables by `tools/report/`. What is in it and how it is built stands in `tools/report/README.md`; what to do before it leaves your hands, in `docs/release-process.md`, "Report". Read both, then:

1. Commit. The page shows the checks only if they were made on the same commit.
2. `make report` (with a Python of your own: `make report PY=/path/to/python`). For a person from outside build with `--reader` as well, and try that file with `look.mjs` too.
3. Open the pictures that `look.mjs` leaves and look at them.
4. Hand over the one file, never its folder: `reader.html` if this person is to answer the questions first and so check the rules, `report.html` if not. Whoever has seen `report.html` can no longer be the one who checks. If the request does not say which, prepare both and ask whoever asked you.

| What may go out | What stays here |
|---|---|
| `report.html`, `reader.html` | the viewer `tools/map-viewer` and its data: GADM forbids passing them on |
| counts of the consumer's places | their names and coordinates, except the few a person from outside is asked about; those stay out of git |
| | the key to the questions |

To change what the page says, change `texts.json`, both languages; what it shows comes from the tables and is changed there. A sentence that could be read as more than the data hold (an empty year as silence, agreement as truth) is a mistake of the page.

When you hand it over, say what the page does not show; it is its last section.
