# Sharp bounds for congruent edge-to-edge triangle tilings of closed hyperbolic surfaces

Alexander Tolmachev · 2026-12-20

The publication sources and figures are here. Compile using pdfLaTeX with a standard TeX Live installation (including AMS packages, Latin Modern, geometry, hyperref, microtype, graphicx and TikZ). Run `pdflatex -no-shell-escape -halt-on-error paper.tex` three times. The ready publication PDF is in `../../preprints/hyperbolic-triangle-extrema.pdf`.

Reproduce the exact arithmetic checks with Python 3.9 or later (tested 3.12.16), without third-party packages or data files:

- `python3 -B verify-area.py`: area candidates and vertex-type arithmetic.
- `python3 -B verify-diameter.py`: diameter candidates and rational trigonometric comparisons.
- `python3 -B verify-collars.py`: exact collar-depth and tube-area constants.

The scripts verify the finite arithmetic components, not a formalization of the entire geometric proof. The included figure TeX and PDFs are the authentic original illustrations.
