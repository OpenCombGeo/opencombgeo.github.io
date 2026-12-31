# Extremal Betti numbers of Euclidean Vietoris–Rips complexes in growing degrees

Alexander Tolmachev, 31 December 2026 · v2.
[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

The article determines the order of the maximum total reduced Betti number and of the largest individual reduced Betti number for Euclidean Vietoris–Rips complexes in every fixed ambient dimension at least four. The homological degree may grow with the number of vertices.

## Reading and checking the argument

Section 2 derives the threshold for representing arbitrarily many equal parts, using the induced diameter constructions in reference [11]. Section 3 combines these thresholds with flag-complex bounds. Section 4 treats prescribed radii; Section 5 characterizes equality in balanced degrees. Section 6 uses a separator argument to express the common three-dimensional exponential rate in terms of repeatable components. A separate triangle-free graph estimate gives the ceiling 1.227. Section 6.4 applies [Theorem 3 of the companion article](https://opencombgeo.github.io/reading/deciding-geometric-erdos-szekeres-predicates/) to decide whether a graph is repeatable. This makes the rate computable to any prescribed positive rational error given the field characteristic. The limit and its bounds do not depend on the decision theorem. Neither an exact value nor a practical complexity estimate is known from this argument. The figure illustrates two complementary graphs, not Euclidean coordinates or a numerical certificate.

## Reproduction

The proofs are analytic. With Python, NumPy, Matplotlib, and a populated Tectonic bundle and cache, run:

    export SOURCE_DATE_EPOCH=1798675200 FORCE_SOURCE_DATE=1 MPLCONFIGDIR="$PWD/mpl-cache"
    python3 -B make_figure.py
    sh compile.sh
    sh compile.sh
    python3 -B build_reader.py

Set TECTONIC_BUNDLE to an absolute path of the populated bundle and XDG_CACHE_HOME to a populated local cache if necessary. The native MathML reader requires Pandoc, Python and lxml; keep paper.aux from compilation for the cross-references. Byte identity depends on matching tools, fonts and cache.

[Reader](https://opencombgeo.github.io/reading/euclidean-rips-extremal-betti-growth-v2/) · [PDF](https://opencombgeo.github.io/preprints/euclidean-rips-extremal-betti-growth-v2.pdf) · [Overview and history](https://opencombgeo.github.io/notes/euclidean-rips-extremal-betti-growth/)

The first edition remains available as [PDF](../../preprints/euclidean-rips-extremal-betti-growth.pdf), [HTML](../../reading/euclidean-rips-extremal-betti-growth/index.html), and [Notes](../../notes/euclidean-rips-extremal-betti-growth-v1-history/index.html).
