# The political territory set, from the sources to the package. What each step does and what a person or an agent does
# before it: docs/release-process.md
PY := .venv/bin/python

.PHONY: help setup package from-scratch check compare map

help:            ## this list
	@grep -E '^[a-z-]+: .*##|^[a-z-]+:  *##' $(MAKEFILE_LIST) | sed 's/:.*##/ —/'

setup: .venv/ok  ## Python environment in .venv, with the pinned versions

.venv/ok: requirements.txt
	python3 -m venv .venv
	$(PY) -m pip install --quiet -r requirements.txt
	touch $@

package: setup   ## build the package; downloads what is missing, uses the caches
	$(PY) experiments/release-draft/make.py $(ARGS)

from-scratch: setup ## delete every derived file, build all again, compare with the committed package
	$(PY) experiments/release-draft/make.py --clean $(ARGS)

compare: setup   ## build nothing; is what is on disk the committed package?
	$(PY) experiments/release-draft/make.py --compare

check: setup     ## tests, and the package against its schema
	$(PY) -m pytest -q
	$(PY) experiments/release-draft/check_package.py

map: setup       ## the map in a browser, after a build (needs Node.js)
	cd tools/map-viewer && npm install && npm run dev
