# The single-radius threshold for VC-dimension of finite-field distance graphs

Alexander Tolmachev, 26 December 2026.

The paper establishes the sharp exponent d−1 for guaranteeing graph VC-dimension at least d at even one nonzero distance parameter in finite-field distance graphs, answering the question of Bakas, Diallo and McDonald (2026). It uses the elementary rank loss on an isotropic hyperplane and the known all-parameter upper bound. The simultaneous obstruction concerns open-neighborhood and disjoint-parts shattering; no closed-neighborhood or d+1 threshold, or optimal coefficient, is asserted.

## Reproduction

- Run `python3 make_figure.py` (Matplotlib) to reproduce the schematic vector PDF and preview PNG.
- Run `pdflatex paper.tex` twice, or until references stabilize, on a LaTeX installation with the supplied style.
- Run `python3 build_reader.py` (Pandoc and lxml) after compilation to regenerate the native MathML reader `index.html` and canonical `citation.bib`.
- `card.json` contains collection metadata.

The figure depicts the exact example q=5, d=3, t=1, with all 25 vertices and 125 edges on the left. It needs no numerical search or external data. All literature references are public links.
