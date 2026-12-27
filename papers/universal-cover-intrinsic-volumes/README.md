# Subexponential savings in high-dimensional universal covering

Alexander Tolmachev, 27 December 2026.

The paper proves a simultaneous upper bound for all intrinsic volumes of a single origin-symmetric convex universal cover contained in Jung's ball, with a volume ratio at most exp(−c√n). It does not settle the exact logarithmic savings order or estimate partition/Borsuk numbers.

Reproduction:
- Run `pdflatex paper.tex` until cross-references stabilize, using the supplied style.
- Run `python3 build_reader.py` (Pandoc and lxml) after compilation to regenerate the native MathML reader `index.html` and citation.
- Run `python3 make_figure.py` (NumPy, SciPy, Matplotlib) for the explanatory schematic in PDF and PNG format.
- `card.json` contains collection metadata.

The mathematical proof is analytic; no numerical search or code certificate is required. The chosen absolute constants are intentionally not optimized, and the conclusion holds for sufficiently large n. The illustration is a two-coordinate schematic, not a dimension-two mathematical claim.
