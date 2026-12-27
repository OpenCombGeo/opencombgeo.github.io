# Mutually touching balls in subspaces of Lebesgue spaces

Alexander Tolmachev, 27 December 2026.

The theorem is analytic: it proves affine independence of center–radius pairs of mutually touching balls in finite-dimensional real Lp subspaces for 2 ≤ p ≤ 3, and the sharp bound d+2 in coordinate spaces for d ≥ 2. Compile `paper.tex` with pdfLaTeX twice alongside the included `opencombgeo-journal.sty`. No computational certificate is required for the theorem. The ready PDF is supplied separately.

The catalogue illustration is a numerical rendering of the proved lower construction at d=2, p=3. `make_figure.py` recreates the PNG and PDF with Python, NumPy and Matplotlib, and checks all six pairwise contact-distance residuals against a 10^−12 rendering tolerance. The illustration is not used as mathematical evidence: existence of the exact parameters is proved in the manuscript.
