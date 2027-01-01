# Opposite Supports in Colorful Quantitative Helly Theorems

Alexander Tolmachev, 1 January 2027.  
[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

Choose one closed convex set from each of 2d finite families. Suppose that the full intersection within each family is a convex body that is either centrally symmetric or smooth. Symmetry of individual members and a common center are not required.

Compared to the largest monochromatic volume, the optimal order of the dth root of the volume loss is the square root of the dimension. The proof uses complementary minors and a Gaussian vector in a kernel. The diameter estimate is polynomial and may require another selection. The unrestricted problems are not settled.

The figure shows opposite supporting lines of a translated rectangle. The two orientations of the same normalized functional can be witnessed by different members of one family.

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

[PDF](../../preprints/opposite-supports-colorful-helly.pdf) · [HTML](../../reading/opposite-supports-colorful-helly/index.html) · [Notes](../../notes/opposite-supports-colorful-helly/index.html)
