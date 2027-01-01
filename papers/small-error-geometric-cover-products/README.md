# Small-error diameter bounds for products of geometric covers

Alexander Tolmachev, 1 January 2027.

[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

[PDF](../../preprints/small-error-geometric-cover-products.pdf) · [Read online](../../reading/small-error-geometric-cover-products/index.html) · [Overview](../../notes/small-error-geometric-cover-products/index.html)

Take words on a regular pentagon inscribed in the unit circle. A disk of radius at least $\cos(\pi/10)$ but less than one covers any pair, yet it misses at least one vertex of every triangle containing the center. Suppose each triple of words fits in a common disk in each coordinate, with at most $3nD$ exceptions. For fixed sufficiently small $D>0$, the largest family has size within a constant factor of

$$
\sum_{j=0}^{\lfloor nD\rfloor}\binom{n}{j}3^{n-j}2^j.
$$

Fixing a block of three consecutive vertices in each coordinate and allowing each word at most $nD$ misses gives this sum. The paper proves a product-measure bound for general finite covers by coupling the words adaptively and changing the law of one word. It also gives concentration around a single shell and an exact fractional covering formula for fixed-window balls. The estimate does not identify an exact maximizer for the pentagon.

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

[PDF](../../preprints/small-error-geometric-cover-products.pdf) · [HTML](../../reading/small-error-geometric-cover-products/index.html) · [Notes](../../notes/small-error-geometric-cover-products/index.html)
