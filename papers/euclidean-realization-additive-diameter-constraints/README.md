# Euclidean realization of additive diameter constraints

Alexander Tolmachev, 1 January 2027.

[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

[PDF](../../preprints/euclidean-realization-additive-diameter-constraints.pdf) · [Read online](../../reading/euclidean-realization-additive-diameter-constraints/index.html) · [Overview](../../notes/euclidean-realization-additive-diameter-constraints/index.html)

Adding a large constant to the distances between distinct letters can make them Euclidean, but the same shift on the diagonal would put a letter at positive distance from itself. We replace each letter by a finite set on a sphere. On any prescribed bounded interval of inverse temperatures this realizes the ordinary and cross pressure of any symmetric cost table up to an explicit factor, even in a product with another table.

For a finite metric and a positive lower cutoff on the diameter budget per coordinate, one construction preserves the exponential rates for relative set size, relative cross size and partition number after shifting the budget. It also preserves minimum Rényi partition entropy rates for independent letters with any common distribution lifted uniformly within each fiber. This works for every fixed block bound and for unrestricted sets. Distances in a product are sums of Euclidean distances, not Euclidean distances between concatenated vectors. The transfer fails at zero budget for nonsingleton metrics.

## Reproduction

Use Python 3 with NumPy, Matplotlib, Pillow and lxml, Pandoc, and Tectonic. For an offline build, set and export TECTONIC_BUNDLE to the absolute path of a populated local bundle and XDG_CACHE_HOME to the matching populated cache root. Run these commands in the source directory:

    : "${TECTONIC_BUNDLE:?Set the local bundle path}" "${XDG_CACHE_HOME:?Set the local cache root}"
    export TECTONIC_BUNDLE XDG_CACHE_HOME
    export SOURCE_DATE_EPOCH=1798761600 FORCE_SOURCE_DATE=1 MPLCONFIGDIR="$PWD/mpl-cache"
    python3 -B make_figure.py
    sh compile.sh
    sh compile.sh
    python3 -B build_reader.py

Compilation uses --only-cached and --untrusted. Retain paper.aux for the native MathML reader and check its formulas and cross-references against the PDF. Byte identity depends on matching tools, fonts, bundle and cache.

## Online edition

[PDF](../../preprints/euclidean-realization-additive-diameter-constraints.pdf) · [HTML](../../reading/euclidean-realization-additive-diameter-constraints/index.html) · [Notes](../../notes/euclidean-realization-additive-diameter-constraints/index.html)
