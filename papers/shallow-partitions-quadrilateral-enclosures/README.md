# The Sharp Crossing Number of Planar Shallow Partitions with Quadrilateral Enclosures

Alexander Tolmachev, 31 December 2026.
[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

Consider n points in the plane in general position and parts of size k with at most one smaller remainder. Test lines avoid the points and have at most k points on one side. Write r=n/k. The worst-case optimal number of parts split by a shallow line is asymptotic to min(k, log r/log log r) as k and r tend to infinity. Convex polygons with at most four vertices attain the upper bound (1+o(1)) log r/log log r uniformly in k. The original unrestricted triangular-enclosure problem is not solved here.

## Reading and checking the argument

- Lemma 3: the endpoint ordering and removal of one full group per decision node are important to the leading coefficient; residual buckets are regrouped separately.
- The common core uses the Tukey-depth geometry in Har-Peled and Sharir. Check the depth of exterior intervals, and verify that the enclosing triangle cannot create an exterior query direction beyond the interval span.
- Core points are enclosed using the boundary cap and an interior radial center. This step requires at most four vertices.
- The lower bound adapts the tree of Mulzer and Werner, using a growing branching factor and a conditional collision count. The geometric examples and all asymptotic estimates are analytic.
- Figure 1 illustrates the constructions; it is schematic, not a certificate or extremal example.

## Reproduction

Use Python 3 with NumPy, Matplotlib and lxml, Pandoc, and Tectonic. For an offline build, set and export TECTONIC_BUNDLE to the absolute path of a populated local bundle and XDG_CACHE_HOME to the matching populated cache root. Run these commands in the source directory:

    : "${TECTONIC_BUNDLE:?Set the local bundle path}" "${XDG_CACHE_HOME:?Set the local cache root}"
    export TECTONIC_BUNDLE XDG_CACHE_HOME
    export SOURCE_DATE_EPOCH=1798675200 FORCE_SOURCE_DATE=1 MPLCONFIGDIR="$PWD/mpl-cache"
    python3 -B make_figure.py
    sh compile.sh
    sh compile.sh
    python3 -B build_reader.py

Compilation uses --only-cached and --untrusted. Retain paper.aux for the native MathML reader and check its formulas and cross-references against the PDF. Byte identity depends on matching tools, fonts, bundle and cache.

## Online edition

[PDF](../../preprints/shallow-partitions-quadrilateral-enclosures.pdf) · [HTML](../../reading/shallow-partitions-quadrilateral-enclosures/index.html) · [Notes](../../notes/shallow-partitions-quadrilateral-enclosures/index.html)
