# Radial cores and the exact fifteen-piece diameter of a disk

Alexander Tolmachev · 2026-12-17

The publication sources and figures are here. Compile using pdfLaTeX with a standard TeX Live installation (including AMS packages, Latin Modern, geometry, hyperref, microtype, graphicx, TikZ, booktabs, fvextra and needspace). Run `pdflatex -no-shell-escape -halt-on-error paper.tex` three times. The ready publication PDF is in `../../preprints/disk-radial-core.pdf`.

The manuscript retains its 17 December 2026 version 4 date. From this source directory, run `python3 -B disk15-shifted-center.py`, `python3 -B disk15-algebraic.py`, and `python3 -B disk15-supporting-plane.py`. Python 3.9 or later and the standard library are sufficient (replayed with Python 3.12.16; assertions must remain enabled). These check exact rational distance inequalities, algebraic contact identities, and rational interval derivative/Hessian signs; they do not formalize the geometric arguments. The original drawing scripts and vector figures are included; optional figure regeneration is not required for compilation or verification.
