# Diameter partitions in Cartesian powers characterize D'Atri spaces

Alexander Tolmachev, 31 December 2026.
[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

The article gives a criterion for D'Atri spaces entirely through two exponential covering and partition rates in geodesic products. For non-D'Atri spaces it calculates the leading gap from the first nonzero odd volume jet. The six-dimensional Wallach flag example has a fifth-order gap with explicit positive coefficient.

## Reading and checking

- Sections 2–3 establish the radial balancing and quantitative transport estimate.
- Sections 4–5 construct legal nonradial costs, balance the adjoint kernel, and use a finite population of tilted center laws to obtain worst-case covers.
- Section 6 proves the even alternative and cubic coefficient.
- Section 7 derives the flag manifold coefficient from curvature blocks and Gaussian moments without computer assistance.

The figure is schematic, not an optimal configuration or numerical certificate.

## Reproduction

The proofs are analytic. With Python, NumPy, Matplotlib, and a populated Tectonic bundle and cache, run:

    export SOURCE_DATE_EPOCH=1798675200 FORCE_SOURCE_DATE=1 MPLCONFIGDIR="$PWD/mpl-cache"
    python3 -B make_figure.py
    sh compile.sh
    sh compile.sh
    python3 -B build_reader.py

Set TECTONIC_BUNDLE to the absolute path of a populated bundle and XDG_CACHE_HOME to a populated local cache if necessary. Pandoc, Python and lxml generate the native MathML reader from the LaTeX source and auxiliary file. Byte identity depends on matching tools, fonts and cache.

Companion article: [Curvature corrections to diameter partitions and ball coverings in Cartesian powers](../../reading/curvature-diameter-partitions-cartesian-powers/index.html).

## Online edition

[PDF](../../preprints/datri-spaces-diameter-partitions.pdf) · [HTML](../../reading/datri-spaces-diameter-partitions/index.html) · [Notes](../../notes/datri-spaces-diameter-partitions/index.html)
