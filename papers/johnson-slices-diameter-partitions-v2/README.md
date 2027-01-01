# Sharp Laplace Bounds on Johnson Graphs and Diameter Partitions of Their Products

Alexander Tolmachev, 1 January 2027 · v2.  
[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

Each word selects a prescribed number of elements from each of several disjoint blocks. Bounding its exchange distance to another word from above amounts to bounding their total intersection from below. This paper compares the size of one bounded-diameter family, the number of parts in a partition, and the geometric mean for two cross-constrained families.

## Guide to the proof

- Theorems 2, 6 and 8 give the exact symmetrized exponential-moment comparison and its two-law transport consequence. Theorem 9 bounds separated families. The sorting and unsorting arguments are due to [Meng](https://hexagonmath.org/pdf/2612.02719v1).
- On middle layers, Theorems 12 and 13 use complementation. Half the diameter means half the budget in the sum of exchange distances, not the ambient Euclidean distance. Figure 1 illustrates the four distance layers of triples of a six-element set.
- The second edition adds Sections 7–11. Theorem 15 identifies an extremal pair of functions on sparse layers and on layers of rank at most four below half density. Theorems 17 and 18 transfer this comparison to products, with explicit control of the finite loss for integer thresholds and unit weights.
- Theorem 21 gives a large-diameter interval without the sparsity condition, using an analytic matrix whose entries vanish to orders prescribed by intersections. Theorem 25 and Corollary 26 give a small-diameter interval via distance polynomials.
- Section 11 compares the two-function optimum to one marked set. Theorems 27 and 28 give a uniform approximation for all ranks and equality at every parameter for sufficiently small fixed densities. No explicit density threshold is asserted. Theorem 29 gives equality at all parameters for sufficiently large N when N − 2k ≥ N^(99/100). It uses the entropy chain rule and a coupling of disjoint defect patterns. Theorem 32 gives finite-product estimates and uniform vanishing error in the exponential rate for identical blocks, first letting the number of blocks tend to infinity and then increasing the ground size.
- The general intermediate regime for all fixed nonmiddle layers is not settled. For large N the remaining ranks below half density are confined to 0 < N − 2k < N^(99/100). Nor do the rate statements give an exact finite complete intersection theorem.

## Finite verification

Download the [verification archive](../../verification/johnson-slices-diameter-partitions-v2.zip) and extract it in a separate directory. Run the following in that directory with Python 3.10 or later; the verifier uses only the standard library and integer arithmetic.

    python3 -B verify.py

Compare the output with expected.txt. The last line confirms 4,242,448 profile and parameter checks. The accompanying README explains how the finite enumeration fits into the proof. Only the small-rank cases outside the analytic counting range depend on this calculation.

## Reproduction

Use Python 3 with NumPy, Matplotlib and lxml, Pandoc, and Tectonic. For an offline build, export paths to a populated local bundle and the corresponding cache. Run these commands in the source directory:

    : "${TECTONIC_BUNDLE:?Set the local bundle path}" "${XDG_CACHE_HOME:?Set the local cache root}"
    export TECTONIC_BUNDLE XDG_CACHE_HOME
    export SOURCE_DATE_EPOCH=1798761600 FORCE_SOURCE_DATE=1 MPLCONFIGDIR="$PWD/mpl-cache"
    python3 -B make_figure.py
    sh compile.sh
    sh compile.sh
    python3 -B build_reader.py

Compilation uses --only-cached and --untrusted. Retain paper.aux for cross-references in the MathML reader. Byte identity depends on matching tools, fonts, bundle and cache.

## Online edition

[PDF](../../preprints/johnson-slices-diameter-partitions-v2.pdf) · [HTML](../../reading/johnson-slices-diameter-partitions-v2/index.html) · [Notes and history](../../notes/johnson-slices-diameter-partitions/index.html) · [First edition](../../preprints/johnson-slices-diameter-partitions.pdf)
