# Power-separated arcs for infinite sequences satisfying semialgebraic predicates

Alexander Tolmachev, 31 December 2026.
[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

The geometric theorem concerns infinite witnesses, not arbitrarily long finite ones. Its main assertion is a sharp order of growth for the universal spacing exponent, not first decidability.

## Reading and checking the argument

- Section 1 states the bounds. Figure 1 uses the identity arc and the inequality between cubes and squares on the open unit interval. The figure script checks all six ordered pairs of the four sampled terms by rational arithmetic.
- Section 2 derives the flag criterion for signs, including exact zeros.
- Section 3 controls the rate of decay via the degree of the optimal-value curve.
- Section 4 gives the lower construction and proves both exact boundary cases.
- Section 5 independently recovers qualitative decision by tame pairs.

## Reproduction

The proofs are analytic. With Python, NumPy, Matplotlib, and a populated Tectonic bundle and cache, run:

    export SOURCE_DATE_EPOCH=1798675200 FORCE_SOURCE_DATE=1 MPLCONFIGDIR="$PWD/mpl-cache"
    python3 -B make_figure.py
    sh compile.sh
    sh compile.sh
    python3 -B build_reader.py

Set TECTONIC_BUNDLE to an absolute path of the populated bundle and XDG_CACHE_HOME to a populated local cache if necessary. The native MathML reader requires Pandoc, Python and lxml; keep paper.aux from compilation for the cross-references. Byte identity depends on matching tools, fonts and cache.

Companion: [Deciding the Erdős–Szekeres property for semialgebraic predicates in arbitrary dimension](../../reading/deciding-geometric-erdos-szekeres-predicates/index.html).

## Online edition

[PDF](../../preprints/power-separated-arcs-infinite-sequences.pdf) · [HTML](../../reading/power-separated-arcs-infinite-sequences/index.html) · [Notes](../../notes/power-separated-arcs-infinite-sequences/index.html)
