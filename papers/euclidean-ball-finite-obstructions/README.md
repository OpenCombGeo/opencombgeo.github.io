# Finite obstructions for covering Euclidean balls

Alexander Tolmachev, 25 December 2026. All arguments are analytic. The schematic illustrates the optimal three-disc covering and its contact points before and after a rotation.

## Build

In this directory, with TeX Live (including geometry, lmodern, amsmath, amssymb, amsthm, microtype, xcolor, graphicx, hyperref and needspace), Python 3, Matplotlib, NumPy, lxml and Pandoc installed:

    python3 figure.py
    pdflatex -interaction=nonstopmode -halt-on-error paper.tex
    pdflatex -interaction=nonstopmode -halt-on-error paper.tex
    python3 build_reader.py

The canonical manuscript is paper.tex, with the shared publication style opencombgeo-journal.sty. Both figure formats depict the same schematic. The reader script generates the native-MathML reading edition under the site's reading/euclidean-ball-finite-obstructions/ directory, using the metadata in card.json and citation in citation.bib.
