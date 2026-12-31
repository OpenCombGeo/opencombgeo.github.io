# Extremal Strictly Antipodal Graphs in Three-Space and Their Smooth Norm Realizations


Alexander Tolmachev, 31 December 2026.
[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

Ziegler determined the maximum number of strictly antipodal pairs. This article classifies the abstract equality graphs for all sufficiently large orders. It does not classify the point configurations or determine the first order at which the classification holds.

## Reading and checking the argument

- Section 1 states the classification and relates diameter graphs to tangencies. Figure 1 shows a balanced example without a universal vertex. The script constructs all three sets of cross edges and checks the degrees and edge count.
- Section 2 records the geometric restrictions proved by Ziegler. Section 3 first finds three nearly complete cross relations, then uses four-cycle links and five-clique dependences to force equality.
- Section 4 samples rational points on four parabolic arcs. The two positive leaf clusters have no edges between them. The resulting ordinary and strict antipodality graphs coincide.
- Section 5 separates the centers from their leaves and smooths a convex envelope away from the prescribed chords. One compact set in a fixed smooth norm with positively curved unit sphere realizes every join $E_b*E_c*S_{r,s}$ with $b,c\ge1$ and $r,s\ge0$, including unbalanced sizes.
- Section 6 distinguishes the eventual classification from the open question of which graphs a prescribed norm realizes.

## Reproduction

The proofs are analytic. With Python, NumPy, Matplotlib, and a populated Tectonic bundle and cache, run:

    export SOURCE_DATE_EPOCH=1798675200 FORCE_SOURCE_DATE=1 MPLCONFIGDIR="$PWD/mpl-cache"
    python3 -B make_figure.py
    sh compile.sh
    sh compile.sh
    python3 -B build_reader.py

Set TECTONIC_BUNDLE to an absolute path of the populated bundle and XDG_CACHE_HOME to a populated local cache if necessary. The native MathML reader requires Pandoc, Python and lxml; keep paper.aux from compilation for the cross-references. Byte identity depends on matching tools, fonts and cache.

## Online edition

[PDF](../../preprints/extremal-strict-antipodal-graphs-three-space.pdf) · [HTML](../../reading/extremal-strict-antipodal-graphs-three-space/index.html) · [Notes](../../notes/extremal-strict-antipodal-graphs-three-space/index.html)
