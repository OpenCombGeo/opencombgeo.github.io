# Cross-diameter bounds for Hamming list radii

Alexander Tolmachev, 1 January 2027.

[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

[PDF](../../preprints/cross-diameter-hamming-list-radii.pdf) · [Read online](../../reading/cross-diameter-hamming-list-radii/index.html) · [Overview](../../notes/cross-diameter-hamming-list-radii/index.html)

Choose one word of length $n$ from each of $k$ families over an alphabet of size $q$. In each position keep $\ell$ letters and count how many entries fall outside the list. For a prescribed bound on the total number of misses, the lists may depend on the chosen tuple, but the bound must hold for every tuple.

The paper determines the largest geometric mean of the family sizes up to a polynomial factor in $n$. A pair of capacitated matching problems reduces the rate formula to polynomially many branches. If $k=\ell+1$, just three branches suffice. For example, with three families over ten letters and lists of length two, the optimal geometric mean at zero misses is $10^{n/3}$, whereas identical families give at most $2^n$.

The companion paper *Diameter partitions for multipoint Hamming radii* in [OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/) treats lists of length one. The general positive-budget problem for identical families outside the list-ball regimes remains open.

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

[PDF](../../preprints/cross-diameter-hamming-list-radii.pdf) · [HTML](../../reading/cross-diameter-hamming-list-radii/index.html) · [Notes](../../notes/cross-diameter-hamming-list-radii/index.html)
