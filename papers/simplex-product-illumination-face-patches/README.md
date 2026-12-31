# Illumination of products of simplices with targets near face barycentres

Alexander Tolmachev, 31 December 2026.
[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

The article proves a target-dependent volume bound for illumination in products of simplices of dimension at least two. All but one factor may be constrained to vertices and central patches of faces of a chosen dimension. The scale of the patches is independent of dimension.

## Reading and checking the argument

- Section 1 states the assignment theorem and its product corollary. Figure 1 uses the four triangular faces of a tetrahedron, with the central patches drawn to scale.
- Section 2 interprets increments of the auxiliary functional as threshold avoidance probabilities.
- Section 3 compares the deletion recurrence with the expected number of labels, then treats vertices and repeated supports.
- Section 4 gives a separate comparison for separated targets of mixed ranks.
- Section 5 applies Goel’s product argument, characterizes equality for the central-patch setting and explains why the assignment does not work without restrictions.

## Reproduction

The proofs are analytic. With Python, NumPy, Matplotlib, and a populated Tectonic bundle and cache, run:

    export SOURCE_DATE_EPOCH=1798675200 FORCE_SOURCE_DATE=1 MPLCONFIGDIR="$PWD/mpl-cache"
    python3 -B make_figure.py
    sh compile.sh
    sh compile.sh
    python3 -B build_reader.py

Set TECTONIC_BUNDLE to an absolute path of the populated bundle and XDG_CACHE_HOME to a populated local cache if necessary. The native MathML reader requires Pandoc, Python and lxml; keep paper.aux from compilation for the cross-references. Byte identity depends on matching tools, fonts and cache.

## Online edition

[PDF](../../preprints/simplex-product-illumination-face-patches.pdf) · [HTML](../../reading/simplex-product-illumination-face-patches/index.html) · [Notes](../../notes/simplex-product-illumination-face-patches/index.html)
