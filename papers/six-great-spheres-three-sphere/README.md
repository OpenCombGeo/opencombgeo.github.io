# Circumradii for six great spheres in the three-sphere

Alexander Tolmachev · 2026-12-20

The publication sources and figures are here. Compile using pdfLaTeX with a standard TeX Live installation (including AMS packages, Latin Modern, geometry, hyperref, microtype, graphicx and TikZ). Run `pdflatex -no-shell-escape -halt-on-error paper.tex` three times. The ready publication PDF is in `../../preprints/six-great-spheres-three-sphere.pdf`.

Reproduce the exact finite sign, Gram and harmonic checks with `python3 -B check-six-cuts.py` (tested Python 3.12.16 and SymPy 1.14.0). Run `node check-local-rank.js` (tested Node.js 24.24.0) for the modular rank certificate; it prints determinant 824 modulo 1009. These verify the finite arithmetic components, not a formalization of the entire geometric proof. Rebuild the figure with `pdflatex -no-shell-escape -halt-on-error six-cut-geometry.tex`.
