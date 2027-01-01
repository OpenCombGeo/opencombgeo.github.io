# Perimeter and width of small polygons: simultaneous optimization

Alexander Tolmachev, 1 January 2027.

[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

[PDF](../../preprints/small-polygons-simultaneous-perimeter-width.pdf) · [Read online](../../reading/small-polygons-simultaneous-perimeter-width/index.html) · [Overview](../../notes/small-polygons-simultaneous-perimeter-width/index.html)

Among convex polygons of diameter one with a fixed number of vertices, a single polygon can maximize both perimeter and minimum width unless the vertex count is a power of two greater than four. For these exceptional orders the paper compares both deficits simultaneously using the same angular perturbation.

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

[PDF](../../preprints/small-polygons-simultaneous-perimeter-width.pdf) · [HTML](../../reading/small-polygons-simultaneous-perimeter-width/index.html) · [Notes](../../notes/small-polygons-simultaneous-perimeter-width/index.html)
