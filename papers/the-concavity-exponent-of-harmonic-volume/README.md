# The concavity exponent of harmonic volume

Alexander Tolmachev, 27 December 2026. Research preprint for the OpenCombGeo collection.

## Files

* `paper.pdf` is the typeset article. `paper.tex`, `opencombgeo-journal.sty`, `figure-1.pdf` and `make_figure.py` are its sources.
* `index.html` is the full reader with native MathML. `reader.css` is its local stylesheet; the relative links to the site's shared typography, reading script and Note are intentional.
* `card.json` and `citation.bib` describe the article; the `integration` sidecars identify formula spans and exact reader excerpts.

## Reproducing the finite example

Extract `verification.zip` in a new directory and run `python3 -B -O verify.py`. This expands the two polynomials obtained by slicing the stated polyhedral cone, differentiates exactly at the rational center, checks both normalized rational derivatives, and verifies that the curvature is strictly positive in the certified rational interval. Dependencies: Python 3 standard library only. There is no data download, optimization or floating-point computation. The separate analytic proof of eventual failure, the asymptotic upper remainder, the planar theorem, and the symmetric-cone formula are in the article, not machine-verified by this calculation.

## Rebuilding the document

With Python, NumPy and Matplotlib installed, run `python3 make_figure.py`. Compile the source three times with `pdflatex paper.tex`. After the final pass run `python3 build_reader.py` with Pandoc and Python lxml installed to regenerate the reader and citation. The finished PDF, figure, reader and complete verification archive are included.
