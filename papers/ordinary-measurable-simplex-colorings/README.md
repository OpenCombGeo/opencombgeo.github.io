# Ordinary and measurable colorings avoiding Euclidean simplices

Alexander Tolmachev, 1 January 2027.

[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

[PDF](../../preprints/ordinary-measurable-simplex-colorings.pdf) · [Read online](../../reading/ordinary-measurable-simplex-colorings/index.html) · [Overview](../../notes/ordinary-measurable-simplex-colorings/index.html)

For $d\ge 3$, consider families of simplices with at least two and at most $d$ vertices in Euclidean $d$-space and with real algebraic squared edge lengths. A finite palette avoids monochromatic copies exactly when it does so with Lebesgue measurable classes. The infimum of finite independence ratios equals the maximum upper density of a measurable avoiding set.

The finite tests can use real algebraic coordinates. For unit regular simplices, coordinates in the field generated over the rationals by the square root of two suffice. The coloring theorem also allows forbidden words on ordered vertices. Its geometric step moves one vertex through exact completions of the simplex while keeping all other vertices fixed.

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

[PDF](../../preprints/ordinary-measurable-simplex-colorings.pdf) · [HTML](../../reading/ordinary-measurable-simplex-colorings/index.html) · [Notes](../../notes/ordinary-measurable-simplex-colorings/index.html)
