# Dense visibility in allowable sequences with double and triple crossings

Alexander Tolmachev, 31 December 2026.
[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

The article proves a uniform density improvement on a linear-size blocker-closed restriction of an allowable sequence with only double and triple crossings, and deduces six-clique supersaturation without realizability. The corresponding clique-count result for real planar sets is already known; arbitrary clique sizes for nonrealizable sequences are not settled.

## Reading and checking the argument
- Section 1 states the visibility model and explains the obstruction when only the initial order is given.
- Section 2 combines a sequence bisection with harmonic span weights and estimates deviations from the rank midpoint.
- Section 3 selects an interval and determines the limiting pair densities.
- Section 4 compares sign-crossing mass and shows that a deterministic midpoint law contradicts the bisection.
- Section 5 deduces clique supersaturation and logarithmic part sizes.

The figure illustrates a triple reversal; it is not a computational certificate.

## Reproduction

The proofs are analytic. With Python, Matplotlib, and a populated Tectonic bundle and cache, run:

    export SOURCE_DATE_EPOCH=1798675200 FORCE_SOURCE_DATE=1 MPLCONFIGDIR="$PWD/mpl-cache"
    python3 -B make_figure.py
    sh compile.sh
    sh compile.sh
    python3 -B build_reader.py

Set TECTONIC_BUNDLE to an absolute path of the populated bundle and XDG_CACHE_HOME to a populated local cache if necessary. The native MathML reader requires Pandoc, Python and lxml; keep paper.aux from compilation for the cross-references. Byte identity depends on matching tools, fonts and cache.

## Online edition

[PDF](../../preprints/dense-visibility-allowable-sequences.pdf) · [HTML](../../reading/dense-visibility-allowable-sequences/index.html) · [Notes](../../notes/dense-visibility-allowable-sequences/index.html)
