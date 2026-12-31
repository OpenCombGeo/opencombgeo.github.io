# Tverberg partitions for disjoint unions of convex sets

Is the Tverberg number for disjoint unions of convex sets jointly polynomial, and what is its fixed-dimensional order? No. Even two components per part force exponential growth as dimension and number of parts increase together. For three parts in three dimensions the threshold grows quadratically in the component budget. For two parts in dimension at least three, its order is the dimension times the square of that budget. Among fixed dimensions and part counts of at least two, only equal values of four or more remain unresolved.

## Second edition (31 December 2026)

Proves the quadratic three-part order in space and uniform two-part bounds in dimensions at least three. Adds a uniform separable-partition count, a bound on triple contacts of convex bodies, and a winding argument for equal dimension and part count of at least four. In this last range the exponent improves strictly and is sharp when all but two families admit successive separating cuts. The joint lower bound and off-diagonal orders are retained from the [first edition](https://opencombgeo.github.io/preprints/disjoint-union-tverberg-partitions.pdf) of 31 December 2026. Its original files remain available as [PDF](../../preprints/disjoint-union-tverberg-partitions.pdf), [HTML](../../reading/disjoint-union-tverberg-partitions/index.html), and [Notes](../../notes/disjoint-union-tverberg-partitions-v1-history/index.html).

## Scope

Disjointness is imposed within each color. With a common component budget s:

* For two parts in dimension d ≥ 3 the order is d s², with absolute constants. The linear planar order follows from Ge, Shu and Xu, version 2, Lemma 3.4, and the translated example of Alon and Smorodinsky.
* With r ≥ 3 parts in dimension d ≥ 2 and r ≠ d, the exponent is min(d,r) for fixed parameters.
* For r = d = 3 the order is s² without ordering assumptions. For fixed r = d ≥ 4, the general exponent lies between d − 1 and d − 1/E₁. Only the ordered restriction considered in the theorem has matching bounds in this range.

The uniform count concerns separable partitions and selected extensions of partial labelings. It does not count arbitrary choices of separators. The three-dimensional contact bound assumes singleton intersections extreme in at least two bodies. No general unrestricted-union bound is asserted.

## Reproducibility

All proofs are analytic. The uniform count uses at most d determining constraints per pair of labels. The three-dimensional test uses at most twelve representatives. In the higher-dimensional recurrence the sizes for dimension five are (1165, 14, 3) in that order; the terminal exponent 3 gives the preceding exponents 31 and 34953.

Compile paper.tex with the supplied opencombgeo-journal.sty using sh compile.sh, setting TECTONIC_BUNDLE to a local Tectonic bundle directory and XDG_CACHE_HOME to a writable populated cache. A compatible LaTeX environment can also be used. The included figure illustrates the exposed product and compatible words. Regenerate it with python3 -B make_figure.py (Inkscape with DejaVu Sans). Use python3 -B build_reader.py with Pandoc and lxml after compilation for the native MathML reader.

For HTML regeneration in a disposable copy of the version-specific source folder (with the original project folder beside it), copy the active card before running the reader generator:

    cp ../disjoint-union-tverberg-partitions/card.json .
    python3 -B build_reader.py

## Online edition

[PDF (v2)](../../preprints/disjoint-union-tverberg-partitions-v2.pdf) · [HTML (v2)](../../reading/disjoint-union-tverberg-partitions-v2/index.html) · [Notes (v2)](../../notes/disjoint-union-tverberg-partitions/index.html)
