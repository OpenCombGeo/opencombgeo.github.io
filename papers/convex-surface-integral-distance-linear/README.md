# A linear diameter bound for integer-distance sets on convex surfaces

Alexander Tolmachev, 26 December 2026.

The article improves Eppstein's O(D^(4/3)) bound on integer-distance sets on convex surfaces to the optimal linear order. Its proof combines his three-site estimate with a reciprocal-scale greedy packing argument. The constant 240 works uniformly over the convex-surface class.

## Reproduction

- Run `python3 make_figure.py` (Matplotlib and NumPy) to regenerate the vector PDF and preview PNG.
- Run `pdflatex paper.tex` twice, or until references stabilize, on a standard LaTeX installation with the supplied style.
- Run `python3 build_reader.py` (Pandoc and lxml) after compilation to regenerate the native MathML reader `index.html` and canonical `citation.bib`.
- `card.json` contains collection metadata.

The figure is explanatory; all conclusions follow from the analytical proofs and no numerical search or external data is required. All literature references are public links.
