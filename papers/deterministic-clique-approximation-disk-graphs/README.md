# Deterministic Clique Approximation in Disk and Three-Dimensional Unit-Ball Graphs

Alexander Tolmachev, 1 January 2027.
[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

Deterministic approximation with improved accuracy dependence and nearly quadratic graph-input time for unrestricted planar disks (unweighted), nearly linear adjacency-list time for three-dimensional unit balls (including rational weights), and an additive approximation for bounded induced odd-cycle packing without a VC dimension restriction.

## Reading and checking the argument

- The two radius tests use the metric at the start of the round; the total probability charge uses at most two tests per packed odd cycle.
- The stationary expander walk uses one fixed, unknown independent set as the conditioning event. The lower containment bound follows from spectral Jensen, and the degree-sensitive lemma uses a list of transversals, not a single objective tailored to the unknown optimum.
- In the faster implementation the low-degree leaf uses breadth-first search, layer deletion and approximate bipartite matching. Kernel mean compression recompresses the root to prevent logarithmic input factors from entering the branching exponent.
- The disk neighborhood phase argument uses the published shallow-trace bound and applies to unit weights. In three dimensions the overlapping radius-two neighborhoods have bounded total squared sizes, including for the ticket-weight reduction.
- Exact clique complexity and unrestricted multiplicative approximation on graphs of bounded induced odd-cycle packing number are not resolved. No geometric representation is used by the algorithms.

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

[PDF](../../preprints/deterministic-clique-approximation-disk-graphs.pdf) · [HTML](../../reading/deterministic-clique-approximation-disk-graphs/index.html) · [Notes](../../notes/deterministic-clique-approximation-disk-graphs/index.html)
