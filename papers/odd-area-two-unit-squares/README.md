# Odd area of two unit squares and Diophantine approximation

Alexander Tolmachev, 31 December 2026.
[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

For two unit squares related by a horizontal translation of length greater than one, odd area vanishes exactly at irrational displacements. A power-law upper bound holds precisely for non-Liouville irrationals.

## Reading and checking the argument

- Section 1 states the decay criterion, the rational threshold and a universal lower bound.
- Section 2 reduces arbitrary shifts to the one-dimensional problem.
- Section 3 pairs six endpoints using two continued fraction convergents.
- Section 4 counts coefficients to determine the least number of copies at rational displacements. Figure 1 uses shifts 0, 1, 3, 4, 5, 7 and 8 in units of one third. The plotting script checks the parity in every cell.
- Section 5 eliminates shifts via cycles in an endpoint matching.
- Section 6 proves the decay criterion and explains why no common upper rate works.

## Reproduction

The proofs are analytic. With Python, NumPy, Matplotlib, and a populated Tectonic bundle and cache, run:

    export SOURCE_DATE_EPOCH=1798675200 FORCE_SOURCE_DATE=1 MPLCONFIGDIR="$PWD/mpl-cache"
    python3 -B make_figure.py
    sh compile.sh
    sh compile.sh
    python3 -B build_reader.py

Set TECTONIC_BUNDLE to an absolute path of the populated bundle and XDG_CACHE_HOME to a populated local cache if necessary. The native MathML reader requires Pandoc, Python and lxml; keep paper.aux from compilation for the cross-references. Byte identity depends on matching tools, fonts and cache.

## Online edition

[PDF](../../preprints/odd-area-two-unit-squares.pdf) · [HTML](../../reading/odd-area-two-unit-squares/index.html) · [Notes](../../notes/odd-area-two-unit-squares/index.html)
