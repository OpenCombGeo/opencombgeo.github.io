# Sharp facet-depth bounds for rainbow pushability

Alexander Tolmachev, 1 January 2027.  
[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

For a polytope centered at the origin we characterize equality to the untruncated facet-depth sum, prove existence of an asymptotic leading constant and characterize asymptotic equality. Products of crosspolytopes and barycentric simplices are evaluated exactly; for simplices a tolerant occupancy version follows from the sharp Gurvits–Leake coefficient inequality. This does not resolve the three-color orthogonal-star problem. No computational certificate is required.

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

[PDF](../../preprints/rainbow-pushability-facet-depth.pdf) · [HTML](../../reading/rainbow-pushability-facet-depth/index.html) · [Notes](../../notes/rainbow-pushability-facet-depth/index.html)
