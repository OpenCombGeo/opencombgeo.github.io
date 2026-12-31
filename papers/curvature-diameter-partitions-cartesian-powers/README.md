# Curvature corrections to diameter partitions and ball coverings in Cartesian powers

Alexander Tolmachev, 31 December 2026.  
[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

The article gives the linear small-budget curvature corrections to maximal measure, partition and ball-covering exponents on compact boundaryless embedded manifolds. The limits in the number of factors are taken first, at each fixed positive budget. The paper does not determine the entire rate functions or treat manifolds with boundary.

## Reading and checking the argument

- Section 3 applies the equality case of Prékopa–Leindler to a weak limit of scaled functions, using a fixed perturbed reference measure.
- Section 4 permits a sixth-power slack in tangent coordinates; the reverse cost differs only at fifth order. The tilt and finite-net arguments are uniform in the fixed endpoints.
- Section 5 compares unrestricted and constrained ball centers by Gaussian moments and a normal displacement. The diagram shows an ellipse and its four first-order coefficients; numerical quadrature is for illustration only.
- Section 6 obtains the rate-distortion comparison from the generalized Shannon lower bound and finite covering codes.

## Reproduction

The proofs are analytic. No solver or external data is required. With a populated Tectonic bundle and cache, run:

    export SOURCE_DATE_EPOCH=1798675200 FORCE_SOURCE_DATE=1 MPLCONFIGDIR="$PWD/mpl-cache"
    python3 -B make_figure.py
    sh compile.sh
    sh compile.sh
    python3 -B build_reader.py

The plot uses Matplotlib and NumPy. The PDF uses the supplied journal style and cached Tectonic bundle. Set TECTONIC_BUNDLE to the absolute path to the populated bundle and XDG_CACHE_HOME to a populated local cache if necessary. The native MathML reader requires Pandoc, Python and lxml; keep paper.aux from compilation for the cross-references. Byte identity depends on matching tools, fonts and cache.

## Online edition

[PDF](../../preprints/curvature-diameter-partitions-cartesian-powers.pdf) · [HTML](../../reading/curvature-diameter-partitions-cartesian-powers/index.html) · [Notes](../../notes/curvature-diameter-partitions-cartesian-powers/index.html)
