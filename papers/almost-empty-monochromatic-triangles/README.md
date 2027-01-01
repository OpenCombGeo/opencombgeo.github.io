# A Linear Saving for Almost Empty Monochromatic Triangles

Alexander Tolmachev, 1 January 2027.  
[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

How few points must lie inside some monochromatic triangle in a sufficiently large planar set colored with c colors?

In general position one can guarantee at most floor(4(c − 1)/5) interior points. This lowers the asymptotic upper coefficient from one to four fifths. The conjectured coefficient is one half.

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

[PDF](../../preprints/almost-empty-monochromatic-triangles.pdf) · [HTML](../../reading/almost-empty-monochromatic-triangles/index.html) · [Notes](../../notes/almost-empty-monochromatic-triangles/index.html)
