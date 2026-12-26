# Unbounded covering-to-packing ratios in CAT(0) square complexes

Alexander Tolmachev, 26 December 2026.

Question 4.3 of Chepoi, Estellon and Naves (2017) has a negative answer for intrinsic CAT(0) square-complex metrics. Products of metric stars have m-point subsets with packing number one and covering number exactly ceil(m/2); the obstruction also occurs in the fixed product of two infinite trivalent trees at varying radii. The paper does not refute the positive theorem for Busemann surfaces or make a claim about graph shortest-path metrics on square-complex one-skeleta.

## Reproduction

The proofs are analytic. From this directory:

1. `python3 make_figure.py` (Matplotlib and NumPy) produces the diagram in PDF and PNG format.
2. `pdflatex paper.tex` twice, using the supplied project style, builds the paper and resolves references.
3. `python3 build_reader.py` (Pandoc and lxml) builds the MathML HTML reader and article BibTeX entry.

The diagram is explanatory, not a computational certificate. No private data or external computations are required.
