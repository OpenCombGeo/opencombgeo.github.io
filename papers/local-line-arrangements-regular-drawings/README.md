# Local Line Arrangements and Face Shapes in Regular Drawings of Complete Graphs

Alexander Tolmachev, 1 January 2027.  
[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

Draw all sides and diagonals of a regular polygon of circumradius one. Theorem 2 prescribes the local pattern of chords up to a fixed positive tolerance, with no extra chords. Corollary 3 gives a superquadratic lower bound for the number of faces approximating a given convex polygon. The exponent depends on the number of sides. This is not a claim of exact similarity or of priority for eventual existence of each face size alone.

## Guide to the proof

- Section 3 groups chords by length. Each target line is assigned a group. Two coordinates of the disk center vary to bring one chord from each chosen group into position.
- Lemmas 4 and 5 estimate oscillatory integrals and average over the angular coordinate. Lemma 6 bounds the cost of excluding one further group, including the case of near tangency.
- Section 6 sums those costs, packs disjoint disks and checks that the same disks still work after sufficiently small displacements of the vertices.

## Illustration

The reader and card use a separate illustration, not a figure in the manuscript. A regular nonagon has vertices at angles (2j − 1)π/9 for j from 0 to 8. The disk centered at (0.55, 0) with radius 0.155 meets precisely the chords joining vertex pairs (0,3), (0,4), (1,6), (1,7) and (2,8). The right panel magnifies the disk without rotating it. The shaded pentagon is one face. The drawing illustrates the definition, not an estimate for the threshold in the theorem. The floating-point checks in make_figure.py are for the illustration only; the proof is analytic.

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

[PDF](../../preprints/local-line-arrangements-regular-drawings.pdf) · [HTML](../../reading/local-line-arrangements-regular-drawings/index.html) · [Notes](../../notes/local-line-arrangements-regular-drawings/index.html)
