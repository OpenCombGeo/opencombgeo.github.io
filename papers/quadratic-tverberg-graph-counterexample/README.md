# A counterexample to the quadratic Tverberg graph conjecture

Alexander Tolmachev, 26 December 2026.

This paper disproves the quadratic asymptotics conjectured in Alexander Polyanskii's Open Problem 19 (2025) by showing that the guaranteed maximum edge count of a Tverberg graph in a real Hilbert space is at most (1+o(1))n^(5/3). A finite projective symplectic polarity and a spectral second-moment argument provide the explicit family of Euclidean configurations. The known n−1 lower bound remains separate; neither the optimal exponent nor a fixed-dimensional asymptotic upper bound is claimed. An analytic corollary shows that the maximum spherical depth of a smooth compactly supported probability density can be arbitrarily small in growing dimension; lens depth is not considered.

## Reproduction

The proofs are analytic. Run `python3 make_figure.py` (NumPy and Matplotlib) to render the figure, compile `paper.tex` twice with pdfLaTeX, and run `python3 build_reader.py` (Pandoc and lxml) to reproduce the native MathML reading edition. The figure illustrates the exact polarity matrix for q=3 and explicit bound ratios; its script verifies the finite incidence identities. Verify the delivered files with `sha256sum -c SHA256SUMS`. PDF rebuilds may contain differing generation metadata.
