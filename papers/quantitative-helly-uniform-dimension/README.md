# Quantitative Helly numbers of the integer lattice with uniform dimension dependence

Alexander Tolmachev, 31 December 2026.
[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

This article answers Question 2 in Section 1.5 of Averkov et al. (2017), on uniform dimension dependence of quantitative Helly numbers. It proves an additive bound for the quantitative Helly parameter and a quasipolynomial dimension factor in a vertex estimate expressed in terms of total lattice sites.

## Reading and checking the argument

- Section 2 gives the polytopal representation inequalities and the lattice normalization tools.
- Section 3 proves the vertex estimate. Global slicing handles a small number of occupied levels. In the complementary case the outer parallel surface supports a local section argument. Check the matching tangential radii in the cylinder and surface area estimates, and the geometric sum against the dimension-dependent potential.
- Section 4 counts same-parity triples using their midpoint triples, then applies the vertex bound and an induction on dimension.
- Section 5 establishes the lower bounds by explicit vertical fibers and states the applications. The schematic figure is illustrative, not a numerical certificate.

## Reproduction

The proofs are analytic; no solver or external data is required. With Python, NumPy, Matplotlib, and a populated Tectonic bundle and cache, run:

    export SOURCE_DATE_EPOCH=1798675200 FORCE_SOURCE_DATE=1 MPLCONFIGDIR="$PWD/mpl-cache"
    python3 -B make_figure.py
    sh compile.sh
    sh compile.sh
    python3 -B build_reader.py

Set TECTONIC_BUNDLE to the absolute path of the populated bundle and XDG_CACHE_HOME to a populated local cache if necessary. The native MathML reader requires Pandoc, Python and lxml; keep paper.aux from compilation for the cross-references. Byte identity depends on matching tools, fonts and cache.

## Online edition

[PDF](../../preprints/quantitative-helly-uniform-dimension.pdf) · [HTML](../../reading/quantitative-helly-uniform-dimension/index.html) · [Notes](../../notes/quantitative-helly-uniform-dimension/index.html)
