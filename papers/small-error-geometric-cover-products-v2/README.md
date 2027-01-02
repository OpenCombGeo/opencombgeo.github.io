# Small-error diameter bounds for products of geometric covers

Alexander Tolmachev, 1 January 2027, v2. [First edition](../../preprints/small-error-geometric-cover-products.pdf).

[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

[PDF](../../preprints/small-error-geometric-cover-products-v2.pdf) · [Read online](../../reading/small-error-geometric-cover-products-v2/index.html) · [Overview](../../notes/small-error-geometric-cover-products/index.html)

On a regular pentagon inscribed in the unit circle, take disks of radius at least $\cos(\pi/10)$ and less than one. Suppose that for any three words of length $n$, at most $3r$ columns fail to fit in one disk per column. For integral $r\ge 0$ and $n\ge 220r$, the exact maximum number of words is

$$
\sum_{j=0}^r \binom{n}{j}3^{n-j}2^j.
$$

Every maximizer fixes three consecutive vertices in each coordinate and takes all words missing these blocks at most $r$ times. Theorem 17 gives explicit ranges for other regular odd polygons. For general finite hereditary covers where no minimal uncovered set is larger than a tested tuple, Theorem 4 gives a necessary and sufficient condition for exact optimality at small integral radii with repetitions. The first edition gave bounds within a constant factor.

## Reproduction

Use Python 3 with ReportLab, PyMuPDF and lxml, Pandoc, and Tectonic. For an offline build, set and export TECTONIC_BUNDLE to the absolute path of a populated local bundle and XDG_CACHE_HOME to the matching populated cache root. Run these commands in the source directory:

    : "${TECTONIC_BUNDLE:?Set the local bundle path}" "${XDG_CACHE_HOME:?Set the local cache root}"
    export TECTONIC_BUNDLE XDG_CACHE_HOME
    export SOURCE_DATE_EPOCH=1798761600 FORCE_SOURCE_DATE=1
    python3 -B make_figure.py
    sh compile.sh
    python3 -B build_reader.py

Compilation uses --only-cached and --untrusted. Retain paper.aux for the native MathML reader and check its formulas and cross-references against the PDF. Byte identity depends on matching tools, fonts, bundle and cache.
