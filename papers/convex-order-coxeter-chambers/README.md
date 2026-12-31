# Convex Order and Diameter Bounds for Coxeter Chambers

Alexander Tolmachev, 1 January 2027.
[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

For a uniform chamber of a finite Coxeter arrangement, the centered distance from a chamber dominates every centered 1-Lipschitz observable in convex order. We identify all equality cases for strictly convex loss, compute the spread and optimal subgaussian variance proxy, and bound anticodes of every diameter within a universal factor of balls or double balls.

## Reading and checking the argument

- In Figure 1, use the normal pair β, tβ with positive first component for β. Same-side reflection sorts both sign pairs. The reflected chamber across the vertical mirror also changes the mirror's own sign.
- The sorting step uses arbitrary reflections acting from the left. The averaging operations in the mixed correlation lemma use simple generators acting from the right. Only one function needs strong monotonicity.
- For cross families evaluate the two positive-part losses on the first family and the antipodes of the second. Interpolate the ball counts logarithmically, not linearly.
- For odd budgets the single-family estimate uses parity. In the sparse regime compare consecutive length shells in the exponent box. The paper does not claim exact finite optimality for all diameters.
- The covering argument treats dihedral labels without a size restriction. The final section specializes the estimates to Kendall distance, not to permutation Hamming distance.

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

[PDF](../../preprints/convex-order-coxeter-chambers.pdf) · [HTML](../../reading/convex-order-coxeter-chambers/index.html) · [Notes](../../notes/convex-order-coxeter-chambers/index.html)
