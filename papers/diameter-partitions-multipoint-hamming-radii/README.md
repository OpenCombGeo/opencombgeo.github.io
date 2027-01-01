# Diameter partitions for multipoint Hamming radii

Alexander Tolmachev, 1 January 2027.

[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

[PDF](../../preprints/diameter-partitions-multipoint-hamming-radii.pdf) · [Read online](../../reading/diameter-partitions-multipoint-hamming-radii/index.html) · [Overview](../../notes/diameter-partitions-multipoint-hamming-radii/index.html)

In a Hamming cube over an alphabet of size q, suppose every k centers lie in a ball of a prescribed radius. The maximum number of centers has the exponential rate of one ball at every radius precisely when k is at least q. For the average distance to a best center the corresponding criterion is that q divides k.

A common rate formula covers both radii and the sum of column disagreement counts clipped at an integer cutoff. It applies to the geometric mean of family sizes under a test on every transversal and gives the minimum partition number and minimum Rényi color entropy on the logarithmic scale. The main estimates allow repeated words. The weighted extension concerns the clipped counts only.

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

[PDF](../../preprints/diameter-partitions-multipoint-hamming-radii.pdf) · [HTML](../../reading/diameter-partitions-multipoint-hamming-radii/index.html) · [Notes](../../notes/diameter-partitions-multipoint-hamming-radii/index.html)
