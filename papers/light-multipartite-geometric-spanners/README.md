# Light Multipartite Geometric Spanners and a Logarithmic Bound in the Plane


Alexander Tolmachev, 1 January 2027.  
[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

Theorem 2 constructs a spanner of a complete multipartite Euclidean graph in the plane. At stretch just above three, its number of edges per vertex and its weight relative to a minimum spanning tree of the multipartite graph are both at most logarithmic in the reciprocal of the excess stretch. Only edges between points of different colors are allowed.

## Guide to the proof

- Section 1 states the planar bound and the fixed-dimensional comparison (Theorem 4). The comparison applies to worst cases at the same size cap and stretch, not to the optima for one input. Section 1.1 distinguishes the bound obtainable from the general sparse oracle framework of [Le and Solomon](https://arxiv.org/abs/2111.13748).
- Section 2 reduces the construction to two separated monochromatic clusters. A nearest-neighbor charge pays for the initial graph. The greedy completion satisfies a leapfrog inequality and has bounded degree.
- Section 3 groups planar demands by transverse displacement. A single representative column provides three-edge walks for each group. Counting groups at each scale gives the logarithmic factor.
- Section 4 gives a directional bound in higher dimensions and adapts the [Fung and Tóth](https://arxiv.org/abs/2607.10062v2) lower bound to both sparsity and lightness. The gap between double logarithmic and logarithmic growth in the plane remains open.

The two panels in Figure 1 are schematic and are not numerical certificates. The proof does not depend on a computational search.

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

[PDF](../../preprints/light-multipartite-geometric-spanners.pdf) · [HTML](../../reading/light-multipartite-geometric-spanners/index.html) · [Notes](../../notes/light-multipartite-geometric-spanners/index.html)
