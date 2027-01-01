# Blocking points with disjoint pairs of crossing segments

Alexander Tolmachev, 1 January 2027.  
[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

For segments in two directions with a triangle-free crossing graph, how small can the largest blocked set be at a fixed vertex cover number? The minimum has square-root order in the cover number. Even a matching can realize this order. A polynomial lower bound also holds without restricting directions. The earlier construction of Hurtado, Serra and Urrutia already gives a counterexample for unrestricted directions by adding crossing partners. The distinction from Li and Lin’s comparison of maxima remains essential.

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

[PDF](../../preprints/crossing-pairs-blocking-points.pdf) · [HTML](../../reading/crossing-pairs-blocking-points/index.html) · [Notes](../../notes/crossing-pairs-blocking-points/index.html)
