# Diameter-Ramsey regular polygons of prime-power order

Alexander Tolmachev, 1 January 2027.  
[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

The paper establishes exact diameter-Ramseyness for every regular polygon of prime-power order. The polynomial Hales–Jewett theorem produces monochromatic progressions; the diameter bound uses a quadratic character matrix on projective lines for odd orders and Boolean sign modulation for powers of two. It characterizes diametral pairs in the odd construction and proves a limitation of the bounded-degree, additive phase-word method for orders with distinct prime factors, not a negative result for such polygons. No computational certificate is required.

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

[PDF](../../preprints/diameter-ramsey-prime-power-polygons.pdf) · [HTML](../../reading/diameter-ramsey-prime-power-polygons/index.html) · [Notes](../../notes/diameter-ramsey-prime-power-polygons/index.html)
