# Coin-cover obstructions in thin Euclidean tubes

Alexander Tolmachev, 26 December 2026.

The paper proves dimension-uniform bounds of order h^{-2} for the minimum cardinality of a point set in a radius-h/2 tube about a line that cannot be covered by unit balls with disjoint interiors. The lower translation argument adapts Inaba's method; the upper obstruction uses convexity of cross-sectional gaps and excludes any third ball near the gap. It applies also with off-plane ball centers. The exact leading coefficient and the unrestricted coin-covering problem remain open.

Reproduction:
- Run `python3 make_figure.py` (Matplotlib and NumPy) to reproduce the explanatory PDF and PNG.
- Run `pdflatex paper.tex` until cross-references stabilize, using the supplied style.
- Run `python3 build_reader.py` (Pandoc and lxml) after compilation to regenerate the native MathML reader `index.html` and citation.
- `card.json` contains collection metadata.

The mathematical proof is analytic; no numerical search or code certificate is required.
