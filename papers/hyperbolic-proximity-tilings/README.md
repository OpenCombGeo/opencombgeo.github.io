# Exponential bounds for proximity tilings of the hyperbolic plane

Alexander Tolmachev, 26 December 2026.

The article proves exponential growth of the disk covering number of proximity tilings of the hyperbolic plane and improves the upper exponent via staggered horospherical strips. It gives geodesic polygon tilings with strict separation of nonadjacent tiles, and an improved row-treewidth upper bound via the established planar product-structure theorem.

## Reproduction

- Run `python3 make_figure.py` (Matplotlib) to regenerate the vector PDF and preview PNG.
- Run `pdflatex paper.tex` twice, or until references stabilize, on a standard LaTeX installation with the supplied style.
- Run `python3 build_reader.py` (Pandoc and lxml) after compilation to regenerate the native MathML reader `index.html` and canonical `citation.bib`.
- `card.json` contains collection metadata.

The figure is explanatory; all conclusions follow from the analytical proofs and no numerical search or external data is required. All literature references are public links.
