# Multiple Borsuk Numbers and Dihedral Symmetry in Three Dimensions

Alexander Tolmachev, 31 December 2026.
[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

Every finite Euclidean three-dimensional set without a diametral tetrahedron has a multiple Borsuk bound of ceil(7k/2), sharp for a single six-point set. Dihedrally symmetric extremal diameter graphs can avoid all generalized Mycielskians of odd cycles, answering Hujter and Lángi's Problems 1 and 3. The earlier solution of their Problem 2 by Pullagurla is credited for its related grid and height construction.

## Reading and checking the argument

- In the square reduction, interior vertices retract onto an alternating boundary. Three common neighbors would force a further reducible square.
- The triangle and shortest-odd-cycle cases construct two-fold seven-colorings. Disjoint palettes then give the sharp all-k bound.
- The odd wheel is equipped with a projective quadrangulation, which is subdivided into odd square grids. The absence of nonfacial four-cycles excludes extremal proper subgraphs at the original diameter.
- The spatial construction invokes the previously published equivariant diameter realization theorem. Figure 1 is a schematic of the coarse graph and one labeled face, not a geometric realization.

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

[PDF](../../preprints/multiple-borsuk-numbers-spatial-diameter-graphs.pdf) · [HTML](../../reading/multiple-borsuk-numbers-spatial-diameter-graphs/index.html) · [Notes](../../notes/multiple-borsuk-numbers-spatial-diameter-graphs/index.html)
