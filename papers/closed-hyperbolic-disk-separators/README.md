# Sharp clique separators for congruent metric balls on closed hyperbolic surfaces

Alexander Tolmachev, 26 December 2026.

The article establishes the sharp worst-case clique separator order on closed orientable hyperbolic surfaces, even an upper bound on the clique cover of each bag of a path decomposition. It answers the closed-surface size-uniform version of the question from SoCG 2025. The graph is the intersection graph of intrinsic closed metric balls, which need not be embedded copies of hyperbolic disks. All mathematical proofs are analytic. The schematic figure is illustrative, not a computer-assisted proof.

## Reproduction

The figure can be regenerated with `python3 make_figure.py` (Matplotlib and NumPy). Compile `paper.tex` with pdfLaTeX twice to resolve cross-references, then run `python3 build_reader.py` (Pandoc and lxml) to reproduce the native MathML reader. The included style, figure files, manuscript, reading edition and card are part of the article set. Use `sha256sum -c SHA256SUMS` to verify delivered files. PDF rebuilds may contain differing generation metadata.
