# Popular Distances in Three-Space and Incidences with Nondegenerate Spheres

Alexander Tolmachev, 1 January 2027.  
[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

Each point of a finite set chooses a positive distance independently. How many times can even the least popular of the chosen distances occur at its own center? In three-space the upper bound has exponent 6/11 in place of 3/5. This does not determine the correct order. A different question has an exact answer: once the multiplicity threshold is sufficiently high, the maximum number of centers reaching it is the size of the set minus the threshold plus one.

## Guide to the proof

- Removing all points on a line removes at most two points from any sphere. After pruning rich lines, few possible centers remain on the perpendicular axis of any given circle. This handles spheres with a large fraction of points on one circle.
- For the other spheres the paper proves a point-incidence bound without an epsilon loss. This part works for round two-dimensional spheres in any Euclidean ambient dimension at least three. It is not a result about all higher-dimensional hyperspheres.
- The extremal configurations above the threshold consist of a circle and its axis. The forced periodicity uses the angle-doubling description of suspensions in Swanepoel's work. The paper also determines when a common circle is forced and how many points are needed for a prescribed number of rich centers not all on one line.

## Figure

At left the two axial centers are separated by twice the reciprocal of the square root of three. Each sphere passes through the other center and the same unit circle. The meridian plane cuts this circle in two points. At right the projected diagram shows two common points of the three unit spheres centered at the vertices of a unit equilateral triangle. The plotting script checks the distances in the latter configuration before projection. The diagram is illustrative; the proofs do not depend on floating-point calculations.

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

[PDF](../../preprints/popular-distances-three-space.pdf) · [HTML](../../reading/popular-distances-three-space/index.html) · [Notes](../../notes/popular-distances-three-space/index.html)
