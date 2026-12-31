# Generic Sphere Packings with Two Separated Poles

Alexander Tolmachev, 1 January 2027.
[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

Two disjoint balls in a finite three-dimensional packing touch every remaining ball. Exactly when the graph on the remaining balls has at most one simple cycle in total, the packing can be approximated arbitrarily closely by packings with algebraically independent radii and exactly the same contacts. All such generic packings are stress-free.

## Reading and checking the argument

- Ordinary packability is assumed. The spherical representation gives an equivalent condition, not an algorithm for recognizing all admissible abstract graphs.
- The poles are not tangent. The adjacent case is Dewar’s theorem, and the spherical-code correspondence is related to Musin’s results. Neither the general genericity conjecture nor the planar existence questions are claimed.
- Check the strict positivity condition in the coordinate chart and the factor multiplying the normalized contact equation.
- In the dimension counts each component has its own axial rotation, but there is only one common angular threshold. A great-circle cycle is ruled out separately.
- The perturbation of a cycle removes a bend and restores it by the implicit function theorem. In Figure 1 the selected edge replaces a missing azimuth constraint by one on the distance between the poles.
- Density uses a nonvanishing minor analytically continued after clearing the reconstruction denominators. Only parameters with positive reconstructed radii are used as actual packings.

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

[PDF](../../preprints/generic-sphere-packings-two-separated-poles.pdf) · [HTML](../../reading/generic-sphere-packings-two-separated-poles/index.html) · [Notes](../../notes/generic-sphere-packings-two-separated-poles/index.html)
