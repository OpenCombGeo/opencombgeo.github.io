# Exact realizations of finite metrics by disjoint convex obstacles

Alexander Tolmachev, 26 December 2026.

The article proves exact universality of finite convex obstacle families in three-dimensional Euclidean space with selectively assigned boundaries. The free space is polygonally connected; obstacles may all have triangular closures or all have tetrahedral closures. A four-point obstruction rules out exact universality in open free spaces. The construction uses a full simplicial graph subcomplex and a rooted forest in the dual graph of the tetrahedra.

## Reproduction

- Run `python3 make_figure.py` (Matplotlib) to regenerate the explanatory vector PDF and preview PNG.
- Run `pdflatex paper.tex` twice, or until references stabilize, on a standard LaTeX installation with the supplied style.
- Run `python3 build_reader.py` (Pandoc and lxml) after compilation to regenerate the native MathML reader `index.html` and canonical `citation.bib`.
- `card.json` contains collection metadata.

The figure is schematic; all conclusions follow from the analytical proofs and no numerical search or external data is required. All literature references are public links.
