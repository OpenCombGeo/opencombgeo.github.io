# Gromov–Hausdorff gaps for finite homogeneous approximations of spheres

Alexander Tolmachev, 26 December 2026.

The general lower estimate for finite homogeneous approximation of unit round spheres improves to order 1/log(n+2), using Vestfrid's earlier near-isometry stability theorem in Benjamini's argument. A distinct quantitative obstruction to nearly constant-displacement transitive actions gives a positive uniform gap for finite groups with bi-invariant metrics. The unrestricted dimension-independent gap problem is not claimed to be solved.

## Reproduction

The proofs are analytic. From this directory:

1. `python3 make_figure.py` (Matplotlib) creates the schematic in PDF and PNG format.
2. `pdflatex paper.tex` twice, using the supplied project style, builds the paper and resolves references.
3. `python3 build_reader.py` (Pandoc and lxml) builds the MathML HTML reader and article BibTeX entry.

The schematic illustrates the proof; no computational certificate or private data is used.
