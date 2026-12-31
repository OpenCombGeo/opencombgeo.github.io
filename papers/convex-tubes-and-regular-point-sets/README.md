# Convex Tubes and Regular Point Sets

Alexander Tolmachev, 1 January 2027.
[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

A compact planar set of Hausdorff dimension one need not be tube null for the family of all convex graphs. For every 1 < s < 2 the construction also gives an s-Ahlfors regular example. These results disprove the conjecture following Theorem 1.4 of Shmerkin and Suomala. A sampling theorem then yields the sharp order in the planar case of Problem 14 of Antić, Balko, Furukawa, Glišić and Valtr.

## Reading and checking the argument

- In the dimension-one example the gauge is r times 2 raised to minus the a-th power of log₂(1/r), with 1/2 < a < 1. The set has infinite one-dimensional Hausdorff measure.
- Distinguish closed squares for graph intersections from half-open squares for densities. At level j the current supremum of graph integrals controls the number of relevant squares at every earlier level.
- The graph representatives depend only on choices through level j. Figure 1 illustrates their recorded columns and secants. The slope bands control errors at horizontal grid boundaries.
- Compare the logarithm of the number of codes to the conditional concentration exponent. Both carry the current supremum as a common factor.
- For finite sampling, record endpoint heights relative to parent chords to avoid a logarithmic loss. The sample may depend on the prescribed tube width.
- The finite lower bounds use Lemma 1 and Theorem 6 of [Power-envelope bounds for convex position in spread-constrained point sets, v2](https://opencombgeo.github.io/preprints/spread-convex-position-power-envelope-v2.pdf). The examples satisfy the original factor 1/3 for every subset above the size threshold. The spread multiplier is a sufficiently large fixed constant depending on γ, not an arbitrary prescribed small constant.

## Reproduction

Use Python 3 with NumPy, Matplotlib and lxml, Pandoc, and Tectonic. For an offline build, set and export TECTONIC_BUNDLE to the absolute path of a populated local bundle and XDG_CACHE_HOME to the matching populated cache root. Run these commands in the source directory:

    : "${TECTONIC_BUNDLE:?Set the local bundle path}" "${XDG_CACHE_HOME:?Set the local cache root}"
    export TECTONIC_BUNDLE XDG_CACHE_HOME
    export SOURCE_DATE_EPOCH=1798761600 FORCE_SOURCE_DATE=1 MPLCONFIGDIR="$PWD/mpl-cache"
    python3 -B make_figure.py
    sh compile.sh
    sh compile.sh
    python3 -B build_reader.py

Compilation uses --only-cached and --untrusted. Retain paper.aux for the native MathML reader and check its formulas and cross-references against the PDF. Byte identity depends on matching tools, fonts, bundle and cache.

## Online edition

[PDF](../../preprints/convex-tubes-and-regular-point-sets.pdf) · [HTML](../../reading/convex-tubes-and-regular-point-sets/index.html) · [Notes](../../notes/convex-tubes-and-regular-point-sets/index.html)
