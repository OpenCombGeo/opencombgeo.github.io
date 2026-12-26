# Robust reconstruction of Busemann spaces from infinite random graphs

Alexander Tolmachev, 26 December 2026.

The paper extends one-threshold dense-subset metric reconstruction to the proper geodesically complete Busemann nonpositively curved class with path-connected complements of closed balls, and proves robustness of the corresponding infinite random geometric graph model under arbitrary locally finite edge modifications. Infinite common-neighbor sets recover the normalized metric, and finite resolving sets for bounded balls reduce the probabilistic rigidity proof to countably many local restrictions of candidate isometries. Established whole-space rigidity, clean geometric random graph recovery, normed-space extension methods and prior distance-coordinate ideas are explicitly credited. No theorem about arbitrary Busemann spaces, infinite-dimensional nonproper Banach spaces or an unknown absolute unit is claimed.

## Reproduction

The proofs are analytic. Run `python3 make_figure.py` (Matplotlib) to render the schematic illustration, compile `paper.tex` twice with pdfLaTeX, and run `python3 build_reader.py` (Pandoc and lxml) to reproduce the native MathML reading edition. The package contains the common publication style, figure PDF/PNG, article PDF, reader, card, and source files. Verify the delivered files with `sha256sum -c SHA256SUMS`. PDF rebuilds may contain differing generation metadata.
