# A lower bound for four-dimensional packing-coverings

Alexander Tolmachev, 27 December 2026.

The paper proves a lower bound sqrt(42)/5 for the packing-covering ratio over all Delone sets in four-dimensional Euclidean space. The proof combines dihedral-angle inequalities, convex charges, Euler incidence identities and the classical sphere-covering density bound. The exact unrestricted optimum remains open.

Reproduction:
- Run `python3 make_figure.py` (Matplotlib and NumPy) to reproduce the explanatory PDF and PNG.
- Run `pdflatex paper.tex` until cross-references stabilize, using the supplied style.
- Run `python3 build_reader.py` (Pandoc and lxml) after compilation to regenerate the native MathML reader `index.html` and citation.
- `card.json` contains collection metadata.

The proof is analytic; no numerical search or code certificate is required.
