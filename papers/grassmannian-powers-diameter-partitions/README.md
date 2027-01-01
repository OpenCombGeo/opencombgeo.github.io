# Stars and balls in diameter partitions of finite Grassmannians and their powers

Alexander Tolmachev, 1 January 2027.  
[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

Under a field-dependent gap between the complementary dimensions, the logarithms of maximum size and minimum partition number are determined up to logarithmic errors in weighted products. In powers of a full finite Grassmannian, stars of every core dimension contribute to the exponential rate. In a chart, balls on selected coordinates with the other coordinates unrestricted suffice.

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

[PDF](../../preprints/grassmannian-powers-diameter-partitions.pdf) · [HTML](../../reading/grassmannian-powers-diameter-partitions/index.html) · [Notes](../../notes/grassmannian-powers-diameter-partitions/index.html)
