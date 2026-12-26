# Coplanar odd cycles at prescribed lattice distances

Alexander Tolmachev, 26 December 2026.

This paper considers odd coplanar vector cycles at prescribed squared lengths in the three-dimensional integer lattice. It gives an exact parity-triple test for existence, a bound on the shortest odd length when finite, the complete case of twice an odd prime, and explicit upper and lower bounds for square multipliers. Maehara’s earlier variable-side theorem and vector identity, and recent work on variable-side planar equilateral polygons, are credited. The unrestricted integer 5-cycle conjecture is not covered.

## Reproduction

The proofs are analytic. Run `python3 make_figure.py` (NumPy and Matplotlib) to verify and render the exact illustrative triple at squared length 110; compile `paper.tex` twice with pdfLaTeX, and run `python3 build_reader.py` (Pandoc and lxml) to reproduce the native MathML reading edition. The package contains the common publication style, figure PDF/PNG, article PDF, reader, card, and source files. Verify the delivered files with `sha256sum -c SHA256SUMS`. PDF rebuilds may contain differing generation metadata.
