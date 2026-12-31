# Reconstructing convex bodies from intersection graphs of congruent copies

Alexander Tolmachev, 31 December 2026.
[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

This article settles the intersection-graph classification for rotated translates, an open direction identified by Abrahamsen and Walczak (2026, Section 8). Equality of graph classes characterizes similarity up to reflection in all dimensions at least two, for either direct congruent copies or arbitrary congruent copies.

## Reading and checking the argument

- Section 2 uses finite packing witnesses to obtain large-scale rigidity.
- Section 3 constructs a stationary law of rooted copy families and recovers exact straight chains.
- Section 4 compares ceilings of distant-copy gap lengths to recover support functions modulo a common odd term.
- Section 5 eliminates that term modulo translations using an orthogonal projection and rotation averaging.
- Section 6 gives conditional necessary comparisons for one-way inclusion.

The figure illustrates a diameter bridge in the plane; it is not a computational certificate.

## Reproduction

The proofs are analytic. With Python, Matplotlib, and a populated Tectonic bundle and cache, run:

    export SOURCE_DATE_EPOCH=1798675200 FORCE_SOURCE_DATE=1 MPLCONFIGDIR="$PWD/mpl-cache"
    python3 -B make_figure.py
    sh compile.sh
    sh compile.sh
    python3 -B build_reader.py

Set TECTONIC_BUNDLE to an absolute path of the populated bundle and XDG_CACHE_HOME to a populated local cache if necessary. The native MathML reader requires Pandoc, Python and lxml; keep paper.aux from compilation for the cross-references. Byte identity depends on matching tools, fonts and cache.

## Online edition

[PDF](../../preprints/intersection-graphs-congruent-copies.pdf) · [HTML](../../reading/intersection-graphs-congruent-copies/index.html) · [Notes](../../notes/intersection-graphs-congruent-copies/index.html)
