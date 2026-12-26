# Five- and seven-ball coverings of the real projective plane

Alexander Tolmachev · 2026-12-20

The publication sources and figures are here. Compile using pdfLaTeX with a standard TeX Live installation (including AMS packages, Latin Modern, geometry, hyperref, microtype, graphicx and TikZ). Run `pdflatex -no-shell-escape -halt-on-error paper.tex` three times. The ready publication PDF is in `../../preprints/five-and-seven-ball-coverings-projective-plane.pdf`.

Reproduce the finite arithmetic checks with Python 3 (tested 3.12.16), without third-party dependencies:

- `python3 -B verify-five-attainment.py`: exact attainment, 16 vertices with squared norm 31/15.
- `python3 -B verify-seven-arithmetic.py`: exact area comparisons, nonstellar certificate, Walsh counts and sharp radical.

These scripts verify the finite arithmetic parts of the manuscript, not a formalization of the entire geometric proof.
