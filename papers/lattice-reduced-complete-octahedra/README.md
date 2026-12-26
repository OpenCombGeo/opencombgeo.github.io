# Lattice reduced and complete octahedra

Alexander Tolmachev, 25 December 2026. All assertions have analytic proofs. The figure illustrates the contact patterns for t=1/4; it is not a numerical certificate.

## Build

In this directory, with TeX Live (including geometry, lmodern, amsmath, amssymb, amsthm, microtype, xcolor, graphicx, hyperref and needspace), Python 3, NumPy, Matplotlib, lxml and Pandoc installed:

    python3 figure.py
    pdflatex -interaction=nonstopmode -halt-on-error paper.tex
    pdflatex -interaction=nonstopmode -halt-on-error paper.tex
    python3 build_reader.py

The canonical manuscript is paper.tex, with the shared publication style opencombgeo-journal.sty. Both figure formats depict the same configuration. The reader script generates the native-MathML reading edition under the site's reading/lattice-reduced-complete-octahedra/ directory, using the metadata in card.json and citation in citation.bib.
