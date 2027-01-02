# The political territory set, from the sources to the package. What each step does and what a person or an agent does
# before it: docs/release-process.md
PY := .venv/bin/python
# a Python of your own with requirements.txt: make check PY=/path/to/python

.PHONY: help setup tables package from-scratch check check-map compare map report

help:            ## this list
	@grep -E '^[a-z-]+: .*##|^[a-z-]+:  *##' $(MAKEFILE_LIST) | sed 's/:.*##/ —/'

setup: $(if $(filter .venv/bin/python,$(PY)),.venv/ok)  ## Python environment in .venv, with the pinned versions

.venv/ok: requirements.txt
	python3 -m venv .venv
	$(PY) -m pip install --quiet -r requirements.txt
	touch $@

tables: setup    ## after a change of facts that moves no border: the package without the land, in minutes
	$(PY) experiments/release-draft/make.py --tables $(ARGS)

package: setup   ## build the package; downloads what is missing, uses the caches
	$(PY) experiments/release-draft/make.py $(ARGS)

from-scratch: setup ## delete every derived file, build all again, compare with the committed package
	$(PY) experiments/release-draft/make.py --clean $(ARGS)

compare: setup   ## build nothing; is what is on disk the committed package?
	$(PY) experiments/release-draft/make.py --compare

check: setup     ## the checks done after every change: tests, schema, quotes, statements, outlines
	$(PY) tools/check_all.py

check-map: setup ## the same and the drawn map (after a build; needs GADM)
	$(PY) tools/check_all.py --map

report: check    ## the interactive report, tools/report/out/report.html, built and tried out in Chrome
	$(PY) tools/report/build.py $(ARGS)
	node tools/report/look.mjs

map: setup       ## the map in a browser, after a build (needs Node.js)
	cd tools/map-viewer && npm install && npm run dev
