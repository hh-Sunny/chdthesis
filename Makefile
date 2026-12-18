# Local XeLaTeX and BibTeX builds. Each edition has separate auxiliary files.
.PHONY: all thesis professional review professional-review
.DEFAULT_GOAL := thesis
all: thesis professional review professional-review

thesis:
	latexmk -xelatex -halt-on-error -interaction=nonstopmode -outdir=build/thesis main.tex

professional:
	latexmk -xelatex -halt-on-error -interaction=nonstopmode -outdir=build/professional -usepretex='\PassOptionsToClass{professional}{chdmaster}' main.tex

review:
	latexmk -xelatex -halt-on-error -interaction=nonstopmode -outdir=build/review -usepretex='\PassOptionsToClass{review}{chdmaster}' main.tex

professional-review:
	latexmk -xelatex -halt-on-error -interaction=nonstopmode -outdir=build/professional-review -usepretex='\PassOptionsToClass{professional,review}{chdmaster}' main.tex
