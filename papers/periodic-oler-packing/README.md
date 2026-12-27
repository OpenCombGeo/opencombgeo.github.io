# A periodic refinement of Oler's packing inequality

Alexander Tolmachev, 26 December 2026.

The paper proves a universally valid nonlinear perimeter correction to the classical finite unit-separated planar packing inequality, including a stronger hull-edge estimate. The correction is optimal in the class of nondecreasing functions fixing integers with unit-periodic increments. The exterior Delaunay propagation and linear edge cancellation are credited to Davis; the nonlinear edge potential is the new ingredient. The six-point perimeter value and uniqueness are credited to Cantarella, Kusner and Sullivan, and only an alternative proof is given.

## Reproduction

- Run `python3 make_figure.py` (Matplotlib and NumPy) to reproduce the explanatory PDF and PNG.
- Run `pdflatex paper.tex` until cross-references stabilize, using the supplied style.
- Run `python3 build_reader.py` (Pandoc and lxml) after compilation to regenerate the native MathML reader `index.html` and citation.
- `card.json` contains collection metadata.

The mathematical proof is analytic. The figure illustrates the explicit correction and its sharpness family; no numerical search or code certificate is required.
