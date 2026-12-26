# Multiple affine plank covers of symmetric convex bodies

Alexander Tolmachev, 25 December 2026. All assertions have analytic proofs. The illustration shows the exact three-plank optimum and the explicit four-plank upper-bound construction; no computation is used in their proofs.

## Build

In this directory, with TeX Live (including geometry, lmodern, amsmath, amssymb, amsthm, microtype, xcolor, graphicx, hyperref and needspace), Python 3, NumPy, Matplotlib, lxml and Pandoc installed:

    python3 figure.py
    pdflatex -interaction=nonstopmode -halt-on-error paper.tex
    pdflatex -interaction=nonstopmode -halt-on-error paper.tex
    python3 build_reader.py

The canonical manuscript is paper.tex, with the shared publication style opencombgeo-journal.sty. Both figure formats depict the same constructions. The reader script generates the native-MathML reading edition under the site's reading/multiple-affine-plank-covers/ directory, using the metadata in card.json and citation in citation.bib.
