# Conic Weights and Quantitative Colorful Selection

Alexander Tolmachev, 1 January 2027.  
[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

In dimension d, each of 2d sets has a convex hull containing the unit ball at the origin. How large an origin-centered ball must survive a selection of one point per set?

The proof uses determinant weights on cones, convex functions from their coordinate sums, a tilted product estimate for Gaussian integrals over orthants, and Gaussian boundary estimates. It also applies to the colorful diameter form of Helly's theorem. The general exponential guarantee is not polynomial. The polynomial regime imposes additional quantitative assumptions, not symmetry of the individual colors.

The volume theorem gives a bound exponential in the square of the dimension. The same estimate applies to selection with centered input ellipsoids of different shapes. It does not settle the optimal volume loss.

The figure shows two opposite regular triangles. The six nondegenerate transversal pairs span sectors of angle one sixth of a full turn.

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

[PDF](../../preprints/conic-weights-colorful-selection.pdf) · [HTML](../../reading/conic-weights-colorful-selection/index.html) · [Notes](../../notes/conic-weights-colorful-selection/index.html)
