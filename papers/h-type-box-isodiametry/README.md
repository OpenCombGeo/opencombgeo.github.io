# Isodiametric sets for box distances on H-type groups

Alexander Tolmachev, 25 December 2026. All results are analytic. The illustration shows a meridional section of the sharp construction and the symplectic four-point cycle; no numerical computation is used in the proofs.

## Build

In this directory, with TeX Live (including geometry, lmodern, amsmath, amssymb, amsthm, microtype, xcolor, graphicx, hyperref and needspace), Python 3, NumPy, Matplotlib, lxml and Pandoc installed:

    python3 figure.py
    pdflatex -interaction=nonstopmode -halt-on-error paper.tex
    pdflatex -interaction=nonstopmode -halt-on-error paper.tex
    python3 build_reader.py

The canonical manuscript is `paper.tex`, with the shared publication style `opencombgeo-journal.sty`. The figure is supplied as PDF and PNG; `figure.py` generates both. The reader script generates the native-MathML reading edition under `reading/h-type-box-isodiametry/`, using `card.json` and `citation.bib`.
