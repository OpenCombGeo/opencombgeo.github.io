# Two Small Color Classes in Spatial Diameter Graphs and Projective Quadrangulations

Alexander Tolmachev, 1 January 2027.  
[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

A finite set of at least two points in Euclidean three-space can be partitioned into at most four sets of smaller diameter, with one singleton and all but a square-root number of the remaining points covered by just two other parts. The square-root order is best possible.

## Guide to the proof

- Theorems 2 and 3 concern spatial diameter graphs and nonbipartite projective quadrangulations, respectively. The second result answers the projective-plane small-class question in [Esperet and Stehlík, Section 5](https://arxiv.org/abs/1509.07716v2), not the question for every nonorientable surface.
- Section 2 describes the planar diagonal graph and the rainbow-face property. Figure 1 distinguishes the two lifts of a face. Its diagonals have separate length assignments.
- Theorem 7 uses a random partition of the diagonal graph. Within one face the events of cutting the two diagonals use disjoint sets of random variables. Independence across faces is neither required nor asserted.
- Section 4 converts the resulting path into an odd-cycle transversal and proves both bounds for spatial sets. When a new arc is a loop, its vertex already meets all odd cycles. The singleton is chosen as part of the proof, and a color may be unused.

- Section 5 applies the color-factor theorem to the analogous five-color question for Eulerian triangulations of the projective plane.

The constant in the upper bound is not optimized. No computational search is used.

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

[PDF](../../preprints/spatial-diameter-small-color-classes.pdf) · [HTML](../../reading/spatial-diameter-small-color-classes/index.html) · [Notes](../../notes/spatial-diameter-small-color-classes/index.html)
