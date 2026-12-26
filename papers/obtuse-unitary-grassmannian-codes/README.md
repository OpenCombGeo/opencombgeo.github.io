# Obtuse unitary codes and spectral Grassmannian packings

Alexander Tolmachev, 26 December 2026.

The paper determines the exact capacity of strictly obtuse square-unitary codes and the optimal spectral packing diameter of half-dimensional complex subspaces through the corresponding cross-polytope ranges. The new upper obstruction uses real nonsingular matrix spaces, without requiring scalar pairwise operators. Earlier Radon–Hurwitz simplex constructions and the Adams–Lax–Phillips theorem are explicitly credited. The simplex values are not new.

## Reproduction

The proofs are analytic. Run `python3 make_figure.py` (Matplotlib) to render the exact k=2 objective values and Rankin bounds, compile `paper.tex` twice with pdfLaTeX, and run `python3 build_reader.py` (Pandoc and lxml) to reproduce the native MathML reading edition. The package contains the common publication style, figure PDF/PNG, article PDF, reader, card, and source files. Verify the delivered files with `sha256sum -c SHA256SUMS`. PDF rebuilds may contain differing generation metadata.
