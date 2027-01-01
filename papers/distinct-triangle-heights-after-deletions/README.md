# Distinct heights of planar triangles after arbitrary deletions

Alexander Tolmachev, 1 January 2027.

[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

[PDF](../../preprints/distinct-triangle-heights-after-deletions.pdf) · [Read online](../../reading/distinct-triangle-heights-after-deletions/index.html) · [Overview](../../notes/distinct-triangle-heights-after-deletions/index.html)

A triangle height is the distance from a vertex to the line through the other two vertices. The lower bound on the number of distinct heights improves the exponent from the combined baseline of 7/5 to 10/7. It holds even when only a fixed positive fraction of the nondegenerate triangles and two heights per retained triangle are kept.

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

[PDF](../../preprints/distinct-triangle-heights-after-deletions.pdf) · [HTML](../../reading/distinct-triangle-heights-after-deletions/index.html) · [Notes](../../notes/distinct-triangle-heights-after-deletions/index.html)
