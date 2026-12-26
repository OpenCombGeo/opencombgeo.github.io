# Finite realization of a continuous model for nonseparable triangles

Alexander Tolmachev · 2026-12-21

The publication sources and figures are here. Compile using pdfLaTeX with a standard TeX Live installation (including AMS packages, Latin Modern, geometry, hyperref, microtype, graphicx and TikZ). Run `pdflatex -no-shell-escape -halt-on-error paper.tex` three times. The ready publication PDF is in `../../preprints/nonseparable-triangle-chains.pdf`.

Reproduce the exact numerical enclosure with `python3 -B certify_boundary.py` (Python standard library; tested 3.12.16). The calculation certifies the illustrated algebraic boundary point, not the general analytic proof. The result is not a new numerical record. `make_figures.py` is the original illustration generator; the supplied SVGs are included.
