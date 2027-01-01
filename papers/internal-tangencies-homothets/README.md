# Coloring internal tangencies of homothets

Alexander Tolmachev, 1 January 2027.

[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

[PDF](../../preprints/internal-tangencies-homothets.pdf) · [Read online](../../reading/internal-tangencies-homothets/index.html) · [Overview](../../notes/internal-tangencies-homothets/index.html)

Take translated and positively scaled copies of one convex body. Join two copies when one contains the other and their boundaries meet. When can the number of colors be bounded in terms of the clique number alone? Exactly when the body is a polytope. Raise the clique number to the number of facets to obtain an upper bound. Every simplex with at least three facets attains it. For a simplex with at least five facets the bound remains sharp at clique number two even at arbitrarily large girth. Triangles and tetrahedra instead need at most six and eight colors, respectively, at sufficiently large girth.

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

[PDF](../../preprints/internal-tangencies-homothets.pdf) · [HTML](../../reading/internal-tangencies-homothets/index.html) · [Notes](../../notes/internal-tangencies-homothets/index.html)
