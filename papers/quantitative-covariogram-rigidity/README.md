# Quantitative covariogram rigidity and contour-preserving convolution

Alexander Tolmachev, 27 December 2026.

The paper proves a quantitative Banach–Mazur stability estimate for norm-radial overlap densities of two homothetic symmetric convex bodies, with bound of order delta^(1/(2d)) log(1/delta) for fixed dimension and homothety parameter. A weighted moment recurrence controls the errors, and the same method gives an exact closure characterization for two cone-radial laws with finite moments, as well as an exact self-sum characterization without initial central symmetry. The known zero-defect theorem is explicitly attributed to Meyer, Reisner and Schmuckenschläger (1993); no optimal exponent, quantitative nonsymmetric bound or many-ball Kneser–Poulsen assertion is made.

## Files and reproduction

- The complete LaTeX inputs are paper.tex, opencombgeo-journal.sty and figure-1.pdf. Run pdflatex -halt-on-error paper.tex twice in this directory (standard LaTeX with Latin Modern, AMS and hyperref packages).
- Run python3 make_figure.py to regenerate the illustrative plot using NumPy and Matplotlib. The formulas for the square and Euclidean disk overlap are explicit; no result depends on a numerical certificate.
- Run python3 build_reader.py after the TeX passes (Pandoc and lxml) to regenerate the complete native-MathML reader index.html and citation.bib.
- The card and exact reader-bound result-overview excerpts are in card.json and integration/. Collection paths: preprints/quantitative-covariogram-rigidity.pdf, reading/quantitative-covariogram-rigidity/, papers/quantitative-covariogram-rigidity/.
- Verify file integrity with sha256sum -c SHA256SUMS.txt.
