# Rigidity and the Second Term for Regular Simplices in Odd Dimensions

Alexander Tolmachev, 1 January 2027.
[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

For fixed r ≥ k ≥ 3 and sufficiently large n, every set maximizing the number of regular simplices with k vertices among n points in dimension 2r+1 lies on a strong Lenz system. The side length is not prescribed. The second term is expressed through the extremal count of orthogonal pairs on the unit two-sphere.

## Reading the argument

- Theorem 2 gives the improvement from replacing one point, assuming a positive excess on the specified scale. Section 5 gives examples showing why the replacement scale matters.
- Theorem 4 transfers the second term to spherical pairs or unit distances. For triangles, the circle contribution is within the error. Neither the existence nor the value of a limiting constant for the excess is asserted.
- Equation (6) counts mixed simplices by coefficient extraction. Corollary 8 keeps the additional spherical counts needed for the exact optimization. Theorem 9 trades accuracy for elimination of the circle variables.
- The reader illustration projects the span of two orthogonal unit vectors on the sphere and a third unit vector on a circle along their sum. The ellipse is the image of the great circle in the plane of the first two vectors. The illustration is separate from the typeset manuscript.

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

[PDF](../../preprints/regular-simplices-odd-rigidity.pdf) · [HTML](../../reading/regular-simplices-odd-rigidity/index.html) · [Notes](../../notes/regular-simplices-odd-rigidity/index.html)
