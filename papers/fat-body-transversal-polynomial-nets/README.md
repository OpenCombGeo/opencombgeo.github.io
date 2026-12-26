# Polynomial weak nets for flat transversals of fat convex bodies

Alexander Tolmachev, 26 December 2026.

This note proves a polynomial integrality bound of degree k+1 for affine k-flat transversals of variable-scale fat convex bodies. The earlier existence proof of Jin, its grouping and rounding mechanisms, and the classical point-piercing case are expressly credited. All proofs are analytic; no computational certificate is required.

Build the illustrative figure, PDF and MathML reading edition:

```sh
python3 make_figure.py
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
python3 build_reader.py
```

The figure generator uses Matplotlib; the reader generator uses Pandoc and lxml. The figure illustrates the parallel translation and central projection steps in two-dimensional sections. The article citation is in citation.bib.
