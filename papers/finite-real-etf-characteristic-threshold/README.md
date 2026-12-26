# A characteristic bound for lifting finite-field equiangular tight frames

Alexander Tolmachev, 26 December 2026.

The paper proves a modular-to-integral rigidity theorem for symmetric sign matrices of order n ≤ 2p+1 in odd characteristic p. It applies the theorem to finite-field orthogonal equiangular tight frames, preserving the dimension even when the real signature eigenvalues collide modulo p. This strengthens the printed sufficient characteristic cutoff of Greaves, Iverson, Jasper and Mixon (2022), including the range where two different triangle counts may have the same residue. Earlier large-characteristic regular two-graph results are credited. No sharp characteristic threshold, lower counterexample, or first two-graph correspondence is asserted.

## Reproduction

- Run `python3 make_figure.py` (Matplotlib) to reproduce the schematic vector PDF and preview PNG.
- Run `pdflatex paper.tex` twice, or until references stabilize, on a LaTeX installation with the supplied style.
- Run `python3 build_reader.py` (Pandoc and lxml) after compilation to regenerate the native MathML reader `index.html` and canonical `citation.bib`.
- `card.json` contains collection metadata.

The figure is an illustration of the pair-count and internal-exception arguments, not a numerically constructed sign matrix. All mathematical results are proved analytically in the manuscript. All literature references are public links.
