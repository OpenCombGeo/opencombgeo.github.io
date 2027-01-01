# Reflected Brunn–Minkowski Inequalities and Diameter Partitions of Unitary Groups

Alexander Tolmachev, 1 January 2027.  
[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

Which sets of small diameter have largest Haar measure on a compact Lie group?

A ball of half the diameter is optimal up to half the injectivity radius for bi-invariant Riemannian distances. On unitary groups with the operator-angle metric the result gives the leading partition rate and the logarithmic correction to the minimum label entropy.

## Reproduction

Use Python 3 with NumPy, Matplotlib and lxml, Pandoc, and Tectonic. For an offline build, set and export TECTONIC_BUNDLE to the absolute path of a populated local bundle and XDG_CACHE_HOME to the matching populated cache root. Run these commands in the source directory:

    : "${TECTONIC_BUNDLE:?Set the local bundle path}" "${XDG_CACHE_HOME:?Set the local cache root}"
    export TECTONIC_BUNDLE XDG_CACHE_HOME
    export SOURCE_DATE_EPOCH=1798761600 FORCE_SOURCE_DATE=1 MPLCONFIGDIR="$PWD/mpl-cache"
    python3 -B make_figure.py
    sh compile.sh
    sh compile.sh
    python3 -B build_reader.py

Compilation uses --only-cached and --untrusted. Retain paper.aux for the native MathML reader and check its formulas and cross-references against the PDF. Byte identity depends on matching tools, fonts, bundle and cache.

## Online edition

[PDF](../../preprints/reflected-unitary-diameter-partitions.pdf) · [HTML](../../reading/reflected-unitary-diameter-partitions/index.html) · [Notes](../../notes/reflected-unitary-diameter-partitions/index.html)
