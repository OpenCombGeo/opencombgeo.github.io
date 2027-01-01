# Aperiodic totally separable packings with connected regular contact graphs

Alexander Tolmachev, 1 January 2027.

[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

[PDF](../../preprints/aperiodic-connected-separable-packings.pdf) · [Read online](../../reading/aperiodic-connected-separable-packings/index.html) · [Overview](../../notes/aperiodic-connected-separable-packings/index.html)

For each $d\ge 4$, the construction partitions the integer grid into two sets of centers. Balls of radius $1/2$ on either set form a totally separable packing with connected $(2d-4)$-regular contact graph. Every finite patch recurs with bounded gaps. Connectedness, regularity and the absence of nonzero translation periods hold throughout each translation hull.

The initial coloring has separate monochromatic layers. Reversing colors on selected fibers of integer linear maps joins the layers without changing the degrees. The coloring determines which fibers were selected, allowing us to rule out periods. The figure illustrates the local effect of a switch in dimension four.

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

[PDF](../../preprints/aperiodic-connected-separable-packings.pdf) · [HTML](../../reading/aperiodic-connected-separable-packings/index.html) · [Notes](../../notes/aperiodic-connected-separable-packings/index.html)
