# Same commands as Windows and Linux. For plain TeX use latexmk -xelatex main.tex.
PYTHON ?= python3
.DEFAULT_GOAL := thesis
TARGETS := thesis professional review professional-review all daily doctor init check preflight word example
.PHONY: $(TARGETS)
$(TARGETS):
	$(PYTHON) thesis.py $@
