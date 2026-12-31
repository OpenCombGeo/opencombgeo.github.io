# Extremal Betti numbers of Vietoris–Rips complexes in normed planes and polyhedral spaces

Alexander Tolmachev, 31 December 2026.
[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

The article determines the order of the maximum total reduced Betti number in every normed plane. In arbitrary dimension it characterizes polynomially bounded growth by polytopality of the unit ball.

## Reading and checking the argument

Section 2 bounds homology for ordered bipartite graphs. Section 3 applies this estimate to a planar lens. Section 4 gives lower bounds for nonpolytopal balls. Sections 5 and 6 combine a cube-union bound and a matching construction for polytopes. Section 7 shows why the matching number need not capture the growth exponent. The figure uses two vertical sets at horizontal separation one and computes the matrix directly from the coordinates.

## Reproduction

The proofs are analytic. With Python, NumPy, Matplotlib, and a populated Tectonic bundle and cache, run:

    export SOURCE_DATE_EPOCH=1798675200 FORCE_SOURCE_DATE=1 MPLCONFIGDIR="$PWD/mpl-cache"
    python3 -B make_figure.py
    sh compile.sh
    sh compile.sh
    python3 -B build_reader.py

Set TECTONIC_BUNDLE to an absolute path of the populated bundle and XDG_CACHE_HOME to a populated local cache if necessary. The native MathML reader requires Pandoc, Python and lxml; keep paper.aux from compilation for the cross-references. Byte identity depends on matching tools, fonts and cache.

Companion: [Extremal Betti numbers of Euclidean Vietoris–Rips complexes in growing degrees](../../reading/euclidean-rips-extremal-betti-growth/index.html).

## Online edition

[PDF](../../preprints/normed-planes-rips-betti-growth.pdf) · [HTML](../../reading/normed-planes-rips-betti-growth/index.html) · [Notes](../../notes/normed-planes-rips-betti-growth/index.html)
