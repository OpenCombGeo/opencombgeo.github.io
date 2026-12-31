# Seven blue points and the sharp eight-point obstruction for separated red clusters

Alexander Tolmachev, 31 December 2026.
[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

Every seven-point configuration has a blue copy by rotation and translation if the red clusters are separated by more than their common diameter bound. The note also determines the smallest obstruction in the standard disk coloring of Csizmadia and Tóth.

## Reading and checking the argument

- Section 1 states the finite rotation theorem and sharpness corollary. Figure 1 draws two placements, not a proof of the eight-point obstruction. The centers are a lattice point and the centroid of an elementary lattice triangle.
- Section 2 distinguishes translation from direct congruence and explains the role of seven families.
- Section 3 controls the number of deficient labels in an open cover via a minimal filling over the field of two elements.
- Section 4 follows the neighbors of one cluster through all tested orientations.
- Section 5 uses compactness for periodic open red sets at equality. The unrestricted unit-distance problem remains open here.

## Reproduction

The proofs are analytic. With Python, NumPy, Matplotlib, and a populated Tectonic bundle and cache, run:

    export SOURCE_DATE_EPOCH=1798675200 FORCE_SOURCE_DATE=1 MPLCONFIGDIR="$PWD/mpl-cache"
    python3 -B make_figure.py
    sh compile.sh
    sh compile.sh
    python3 -B build_reader.py

Set TECTONIC_BUNDLE to an absolute path of the populated bundle and XDG_CACHE_HOME to a populated local cache if necessary. The native MathML reader requires Pandoc, Python and lxml; keep paper.aux from compilation for the cross-references. Byte identity depends on matching tools, fonts and cache.

## Online edition

[PDF](../../preprints/seven-blue-points-separated-clusters.pdf) · [HTML](../../reading/seven-blue-points-separated-clusters/index.html) · [Notes](../../notes/seven-blue-points-separated-clusters/index.html)
