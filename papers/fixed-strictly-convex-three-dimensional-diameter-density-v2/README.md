# A linear remainder for unit distances in strictly convex three-space

Alexander Tolmachev · 1 January 2027 · v2 (first published 28 December 2026)

Among $n$ points in a strictly convex normed three-space, at most $n^2/3+Cn$ pairs are at distance one. The constant is absolute. The norm may vary with the number of points, and the set need not have diameter one. A known construction in a single smooth norm shows that the remainder has the right order. The optimal linear coefficient is open.

## Guide to the proof

Theorems 1 and 2 state the counting bound and the structural result behind it. Sections 2 and 3 adapt Ziegler’s four-pair argument to unit distances by controlling which points each supporting functional separates. Section 4 proves the bounded degeneracy of the graph induced by the common neighbors of a sufficiently large complete bipartite graph. Sampling and stability then give the counting bound.

Section 5 gives a separate reduction to strictly antipodal segments in arbitrary dimension. Figure 1 illustrates the averaging of four supporting functionals. Section 6 obtains an explicit, weaker estimate for a prescribed modulus of convexity. The proofs require no computational certificate.

## Manuscript and HTML reader

Run the following from the source directory with a populated local Tectonic bundle and cache, Python with lxml, and Pandoc. The reference build used Tectonic 0.17.0 and Pandoc 3.1.11.1.

    : "${TECTONIC_BUNDLE:?Set the local bundle path}" "${XDG_CACHE_HOME:?Set the local cache root}"
    export TECTONIC_BUNDLE XDG_CACHE_HOME
    sh compile.sh
    sh compile.sh
    python3 -B build_reader.py

Keep paper.aux for the MathML reader. To regenerate the illustration before compilation, use `python3 -B make_figure.py` with NumPy 2 or later and Matplotlib. The supplied illustration is sufficient; it is not part of the proof. Byte identity depends on matching tools, fonts, bundle and cache.

## Online edition

[PDF](../../preprints/fixed-strictly-convex-three-dimensional-diameter-density-v2.pdf) · [Reader](../../reading/fixed-strictly-convex-three-dimensional-diameter-density-v2/index.html) · [Notes and history](../../notes/fixed-strictly-convex-three-dimensional-diameter-density/index.html) · [First edition](../../preprints/fixed-strictly-convex-three-dimensional-diameter-density.pdf) · [OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)
