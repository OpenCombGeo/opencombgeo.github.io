# Minimum bipartite obstructions to faithful unit-distance realizability

Alexander Tolmachev, 27 December 2026.

This paper determines the exact minimum number of edges of bipartite graphs that do not admit faithful unit-distance realizations in Euclidean space, settling the conjecture of Alon and Kupavskii (2014). It also classifies the unique minimum-edge obstruction up to isolated vertices. The sufficient degree-profile condition uses common tangent subspaces, complementary spheres and general-position perturbations. The ordinary (nonfaithful) embedding problem is distinct and was settled earlier.

Reproduction:
- Run `python3 make_figure.py` (Matplotlib and NumPy) to reproduce the staircase adjacency matrix (PDF and PNG).
- Run `pdflatex paper.tex` until cross-references stabilize, using the supplied style.
- Run `python3 build_reader.py` (Pandoc and lxml) after compilation to regenerate the native MathML reader `index.html` and citation.
- `card.json` contains collection metadata.

The mathematical proof is analytic; no numerical search or code certificate is required.
