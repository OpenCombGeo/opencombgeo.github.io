# Diameter-Ramsey simplices

Alexander Tolmachev, 1 January 2027.  
[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

The paper characterizes all nondegenerate simplices that are diameter-Ramsey: the circumradius must be at most the diameter divided by the square root of two. It determines the optimal uniform witness diameter, the sharp exponential rate of convergence to that bound when the simplex is not diameter-Ramsey, the analogous radius bound for enclosing balls, and the sharp maximum normalized squared edge-deficit threshold. The proof uses ordered combinatorial lines, tensor products and signed layers. No computational certificate is required.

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

[PDF](../../preprints/diameter-ramsey-simplices.pdf) · [HTML](../../reading/diameter-ramsey-simplices/index.html) · [Notes](../../notes/diameter-ramsey-simplices/index.html)
