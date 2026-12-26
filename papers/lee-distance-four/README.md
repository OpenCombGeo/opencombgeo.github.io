# Eight colors for certain Lee-distance graphs on Z³

Alexander Tolmachev · 2026-12-20

The publication sources and figures are here. Compile using pdfLaTeX with a standard TeX Live installation (including AMS packages, Latin Modern, geometry, hyperref, microtype, graphicx and TikZ). Run `pdflatex -no-shell-escape -halt-on-error paper.tex` three times. The ready publication PDF is in `../../preprints/lee-distance-four.pdf`.

Reproduce the exact certificates with Python 3 (tested 3.12.16) and Node.js (tested v24.24.0), without third-party dependencies:

- `python3 -B verify-lower.py`: 85 vertices, maximum weighted independence 210, fractional lower bound 52/7.
- `python3 -B verify-upper.py`: all 3168 state/step pairs proper.
- `node lee-distance-odd-half-stable-witness.js`: 643 vertices, 30,810 edges, seven-color obstruction.
