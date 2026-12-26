# One-distance maps of space forms: a counterexample and covering rigidity

Alexander Tolmachev, 26 December 2026.

The conjecture of Mainkar and Schmidt (2019) as stated fails for a noncompact hyperbolic surface with positive uniform convexity radius. A covering classification holds for arbitrary one-way distance-preserving self-maps of real space forms at the stated injectivity-radius thresholds. The compact real space form case in dimensions at least three is resolved in the entire conjectured radius range. This does not assert rigidity in the remaining two-dimensional radius range or for general manifolds of variable curvature.

## Reproduction

The proofs are analytic. From this directory:

1. `python3 make_figure.py` (Matplotlib) creates the schematic subgroup and covering diagram in PDF and PNG format.
2. `pdflatex paper.tex` twice, using the supplied project style, builds the paper and resolves references.
3. `python3 build_reader.py` (Pandoc and lxml) builds the MathML HTML reader and article BibTeX entry.

The figure is explanatory only; no computational certificate or private data is used.
