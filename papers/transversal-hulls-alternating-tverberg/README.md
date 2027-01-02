# Transversal hulls on convex curves and alternating Tverberg partitions

Alexander Tolmachev, 1 January 2027.

[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

[PDF](../../preprints/transversal-hulls-alternating-tverberg.pdf) · [Read online](../../reading/transversal-hulls-alternating-tverberg/index.html) · [Overview](../../notes/transversal-hulls-alternating-tverberg/index.html)

For a sequence on which every affine function changes sign at most $q$ times after zeros are omitted, take $3q$ successive nonempty blocks. The convex hulls of all choices of one point per block have a common point. This halves the previous sufficient count of $6q$.

On a convex curve in dimension $d$, the interleaving lemma therefore needs at most $3d+1$ marks. For an order-type homogeneous sequence colored cyclically with $r$ colors, $rt+3d(r-1)+1$ points suffice for the color hulls to intersect after any $t$ deletions. The sharp infimum $1/3$ concerns the expected number of projected sign changes in Lemma 4, not the optimal number of marks or blocks.

The proof does not depend on a computation. To redraw Figure 1, use Python 3.12.16 with ReportLab 4.4.10 and PyMuPDF 1.26.6. No bundle or cache variables are needed for the figure. From this directory run:

    unset SOURCE_DATE_EPOCH FORCE_SOURCE_DATE
    python3 -B make_figure.py

## Reproduction

Use Python 3 with ReportLab, PyMuPDF and lxml, Pandoc, and Tectonic. For an offline build, set and export TECTONIC_BUNDLE to the absolute path of a populated local bundle and XDG_CACHE_HOME to the matching populated cache root. Run these commands in the source directory:

    : "${TECTONIC_BUNDLE:?Set the local bundle path}" "${XDG_CACHE_HOME:?Set the local cache root}"
    export TECTONIC_BUNDLE XDG_CACHE_HOME
    unset SOURCE_DATE_EPOCH FORCE_SOURCE_DATE
    python3 -B make_figure.py
    sh compile.sh
    python3 -B build_reader.py

Compilation uses --only-cached and --untrusted. Retain paper.aux for the native MathML reader and check its formulas and cross-references against the PDF. Byte identity depends on matching tools, fonts, bundle and cache.

## Online edition

[PDF](../../preprints/transversal-hulls-alternating-tverberg.pdf) · [HTML](../../reading/transversal-hulls-alternating-tverberg/index.html) · [Notes](../../notes/transversal-hulls-alternating-tverberg/index.html)
