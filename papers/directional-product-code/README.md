# Sharp asymptotics for scalar-alphabet spherical covering

Alexander Tolmachev, 25 December 2026. All assertions have analytic proofs. The figure plots the exact limiting expression and logarithmic-period potential, not a numerical certificate.

## Build

In this directory, with TeX Live (including geometry, lmodern, amsmath, amssymb, amsthm, microtype, xcolor, graphicx, hyperref and needspace), Python 3, NumPy, Matplotlib, lxml and Pandoc installed:

    python3 figure.py
    pdflatex -interaction=nonstopmode -halt-on-error paper.tex
    pdflatex -interaction=nonstopmode -halt-on-error paper.tex
    python3 build_reader.py

The canonical manuscript is paper.tex, with the shared publication style opencombgeo-journal.sty. Both figure formats depict the same curves. The reader script generates the native-MathML reading edition under the site's reading/directional-product-code/ directory, using the metadata in card.json and citation in citation.bib.
