# A packing-covering transition for classical spherical orbit codes

Alexander Tolmachev, 26 December 2026.

The paper studies free single orbits of classical reflection groups on the unit sphere, under a fixed or dimension-dependent separation constraint. The main contribution is an asymptotically exact packing-covering tradeoff for every regime in which the squared residual separation budget times the coordinate count diverges, and an explicit crossover law when that product has a finite limit. The finite prefix-envelope calculation supports these results. The classical maximum-packing arithmetic profile and envelope construction are credited; the recent paper by Shi, Wang, Dutour Sikirić and Solé is cited for their exact covering-radius algorithm on the basis of its available abstract, without claiming priority for overlapping finite formulas.

## Reproduction

- Run `python3 make_figure.py` (Matplotlib and NumPy) to reproduce the vector PDF and preview PNG.
- Run `pdflatex paper.tex` twice, or until references stabilize, on a LaTeX installation with the supplied style.
- Run `python3 build_reader.py` (Pandoc and lxml) after compilation to regenerate the native MathML reader `index.html` and canonical `citation.bib`.
- `card.json` contains collection metadata.

The figure comes from the explicit critical-window function in the theorem. No numerical experiment, external data, or computer-assisted case checking is required for the proof. The code only illustrates the analytical result. All bibliography links refer to public literature.
