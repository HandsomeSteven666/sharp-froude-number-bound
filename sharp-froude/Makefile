PYTHON ?= python3
JOBS ?= 1
LATEX ?= pdflatex
TEXFLAGS = -interaction=nonstopmode -halt-on-error -output-directory=build

.PHONY: pdf verify cross-check constants integrity

pdf:
	mkdir -p build
	$(LATEX) $(TEXFLAGS) paper.tex
	$(LATEX) $(TEXFLAGS) paper.tex
	$(LATEX) $(TEXFLAGS) paper.tex

constants:
	$(PYTHON) proof/constants.py

verify: constants
	mkdir -p build
	$(PYTHON) proof/verify.py --jobs $(JOBS) > build/bounds.csv
	$(PYTHON) proof/table.py build/bounds.csv

cross-check: constants
	mkdir -p build
	$(PYTHON) proof/verify.py --jobs $(JOBS) --cross-check > build/cross.csv
	$(PYTHON) proof/table.py --cross-check build/cross.csv

integrity:
	sha256sum --check SHA256SUMS
