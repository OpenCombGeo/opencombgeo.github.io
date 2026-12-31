# Distinguishing intersection graphs of homothets and similarities of convex bodies

Alexander Tolmachev, 31 December 2026.
[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

This article answers the first question of Section 8 of Abrahamsen and Walczak (2026) on nonsmooth convex disks. It establishes the full inclusion relation for homothet and direct similarity graph classes in every Euclidean dimension at least two, with a common linear map criterion for compact normalized families.

## Reading and checking the argument

- Section 2 constructs the source grid and tests, normalizes target marked points, and bounds the sum of spherical diameters to the dimension power.
- Section 3 controls the critical Sobolev energy and obtains a nonconstant limit in measure. The mean-zero normalization excludes collapse to one point.
- Section 4 transfers finite interior and exterior sample relations, excludes singular nonzero differentials using disjoint tests, and recovers every shape using a common linear map.
- Section 5 classifies singleton and rotation-orbit families. The auxiliary radial argument is an elementary even-part injectivity proof for equatorial averaging.

The figure illustrates the planar source mesh and a larger test body; it is not a numerical certificate.

## Reproduction

The proofs are analytic. With Python, NumPy, Matplotlib, and a populated Tectonic bundle and cache, run:

    export SOURCE_DATE_EPOCH=1798675200 FORCE_SOURCE_DATE=1 MPLCONFIGDIR="$PWD/mpl-cache"
    python3 -B make_figure.py
    sh compile.sh
    sh compile.sh
    python3 -B build_reader.py

Set TECTONIC_BUNDLE to an absolute path of the populated bundle and XDG_CACHE_HOME to a populated local cache if necessary. The native MathML reader requires Pandoc, Python and lxml; keep paper.aux from compilation for the cross-references. Byte identity depends on matching tools, fonts and cache.

## Online edition

[PDF](../../preprints/intersection-graphs-homothets-similarities.pdf) · [HTML](../../reading/intersection-graphs-homothets-similarities/index.html) · [Notes](../../notes/intersection-graphs-homothets-similarities/index.html)
