# A finite center criterion for equifacetal simplices

Alexander Tolmachev, 26 December 2026.

The paper gives an explicit finite family of continuous similarity-equivariant positive-weight centers characterizing equifacetal simplices in every dimension (Edmonds's Version 2), and an exact rational 7-simplex disproving the proposed perimeter-points-and-incenter criterion (Version 3) in the first possible dimension. Continuous prescribed fixed-point existence and finite-group orbit polynomial separation are prior; the new contribution is their explicit geometric application and the counterexample. No claim is made for all higher dimensions, arbitrary geometric object spaces, or minimum list size.

## Reproduction

- Run `python3 make_figure.py` (Matplotlib and NumPy) to reproduce the exact integer squared-distance matrix in PDF and PNG.
- Run `pdflatex paper.tex` twice, or until references stabilize, with the supplied style.
- Run `python3 build_reader.py` (Pandoc and lxml) after compilation to regenerate the native MathML reader `index.html` and canonical `citation.bib`.
- `card.json` contains collection metadata.

The proofs are analytic. The figure is calculated directly from the displayed rational coordinates; no numerical search is involved. References are published or openly accessible research literature.
