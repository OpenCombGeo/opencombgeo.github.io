# The spherical dimension law for pairs of diameter simplices

[PDF](../../preprints/spherical-dimension-law-diameter-simplices-v2.pdf) · [Read online](../../reading/spherical-dimension-law-diameter-simplices-v2/index.html) · [Overview and history](../../notes/spherical-dimension-law-diameter-simplices/index.html)

First published 28 December 2026. Revised 31 December 2026 (version 2).

The first edition allows cross distances equal to one. The new section determines the strict disjoint equal-size dimension through the critical radius and gives a construction proving a discontinuous drop above it. The revision also proves explicit linear dimension lower bounds for two disjoint cliques of arbitrary sizes with every cross distance strictly shorter than their common edge length. The earlier Hall-ratio result already established a qualitative linear gap. The upper bounds above that radius need not be exact.

- [First edition](https://opencombgeo.github.io/preprints/spherical-dimension-law-diameter-simplices.pdf)
- [Project and history](https://opencombgeo.github.io/notes/spherical-dimension-law-diameter-simplices/)

## Reproduction

In a disposable copy of this checkout, start in this edition’s source directory and copy the article card from the same commit:

    cp ../spherical-dimension-law-diameter-simplices/card.json .

All proofs are analytic. In a working copy, use Python 3 and Matplotlib with DejaVu Sans. Run python3 -B make_figure.py for the original figure and python3 -B make_strict_figure.py for the added comparison (the dashed portion is an upper bound). With XDG_CACHE_HOME set to a populated Tectonic cache, run sh compile.sh. The supplied paper.tex and opencombgeo-journal.sty can also be compiled in a compatible LaTeX environment. Use python3 -B build_reader.py with lxml and Pandoc to generate the MathML article.

This edition replaces no first-edition source, PDF or reader.
