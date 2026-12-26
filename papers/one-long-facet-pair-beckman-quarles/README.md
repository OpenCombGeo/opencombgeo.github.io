# Unit-distance rigidity of normed planes with one pair of long facets

Alexander Tolmachev, 26 December 2026.

The paper proves that every one-way unit-distance-preserving map from any real normed plane into a normed plane with at most one antipodal pair of long facets is an affine isometry. The central advance is the target class with exactly one long pair, a branch of the non-URTC case left open by Gehér in 2015. The result does not cover targets with multiple long facet pairs. Tyszka's and Gehér's known probe and rigidity results, together with the previously known strictly convex target and URTC cases, are explicitly credited.

## Reproduction

The proof is analytical. The figure script draws a triangular-lattice propagation step using three elementary triangles; its Euclidean coordinates serve only to illustrate the affine structure of the lattice, not to impose a Euclidean norm on the theorem.

1. `python3 make_figure.py` (Matplotlib).
2. `pdflatex -halt-on-error paper.tex` twice, using the supplied style file.
3. `python3 build_reader.py` (Pandoc and lxml), to produce the native MathML reading edition using the compiled equation labels from `paper.aux`.

Verify the delivered files with `sha256sum -c SHA256SUMS`. PDF rebuilds may contain differing generation metadata.
