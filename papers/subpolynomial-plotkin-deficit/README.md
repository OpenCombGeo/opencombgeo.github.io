# Small codes with subpolynomial Plotkin deficit

Alexander Tolmachev, 26 December 2026.

The paper proves a sharp leading constant for q-ary codes with subpolynomial Plotkin deficit, together with a stability statement, through a more general theorem about spherical codes. The prime-power lower bound is a limsup along affine lengths; the paper does not settle the polynomial part of the window below the cube-root threshold.

## Files and reproduction

The proof is analytic. It has no search, proof-certificate or numerical-data dependencies. The figure plots the exact function in Theorem 2.

From this directory, run:

```sh
python3 make_figure.py
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
python3 build_reader.py
```

The figure generator uses Matplotlib. The PDF uses a standard TeX Live installation with the supplied OpenCombGeo style. The native MathML reader uses Pandoc and lxml; run it after the second LaTeX pass so its internal references use the numbers from the PDF. The reader and article-level card, BibTeX citation, and project stylesheet accompany the two editions.
