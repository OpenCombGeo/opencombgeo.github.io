# Exact covering rates for rotated scalar-alphabet codes

Alexander Tolmachev, 25 December 2026. All statements are analytical. The figure illustrates the explicit binary formula and is not required for the proof.

## Build

In this directory, with TeX Live (including geometry, lmodern, amsmath, amssymb, amsthm, microtype, xcolor, graphicx, hyperref and needspace), Python 3, NumPy, SciPy, Matplotlib, lxml and Pandoc installed:

    python3 figure.py
    pdflatex -interaction=nonstopmode -halt-on-error paper.tex
    pdflatex -interaction=nonstopmode -halt-on-error paper.tex
    python3 build_reader.py

The canonical manuscript is paper.tex, with the shared publication style opencombgeo-journal.sty. Both figure formats depict the same curves. The reader script generates the native-MathML reading edition under the site's reading/rotated-scalar-alphabet-codes/ directory, using the metadata in card.json and citation in citation.bib.

