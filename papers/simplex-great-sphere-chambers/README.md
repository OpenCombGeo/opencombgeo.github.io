# Optimal arrangements of d+1 great spheres in Sᵈ⁻¹

Alexander Tolmachev, 26 December 2026.

The least possible largest chamber circumradius for d+1 great spheres in the unit sphere Sᵈ⁻¹ is arccos sqrt((d+1)/(2 floor((d+1)^2/4))). Equality characterizes the normals of a regular simplex up to signs and congruence. This resolves the n=d+1 case of Bezdek–Lángi Problem 4 for d≥4, not the general n case. The d=3 solution is credited to earlier work.

## Reproduction

The proofs are analytic. From this directory:

1. `python3 make_figure.py` (Matplotlib and NumPy) produces the explanatory diagram in PDF and PNG format.
2. Run `pdflatex paper.tex` twice, using the supplied project style, to build the paper and resolve references.
3. `python3 build_reader.py` (Pandoc and lxml) builds the MathML HTML reader and article BibTeX entry.

The diagram is explanatory, not a computational certificate. No private data or external computations are required.
