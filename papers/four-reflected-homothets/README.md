# A seven-eighths bound for four reflected homothets in the plane

Alexander Tolmachev · 2026-12-21

The publication sources and figures are here. Compile using pdfLaTeX with a standard TeX Live installation (including AMS packages, Latin Modern, geometry, hyperref, microtype, graphicx and TikZ). Run `pdflatex -no-shell-escape -halt-on-error paper.tex` three times. The ready publication PDF is in `../../preprints/four-reflected-homothets.pdf`.

Reproduce the covering certificates with Python 3.9 or later and SymPy (tested Python 3.12.16 and SymPy 1.14.0). Run the following in the directory containing the source and witnesses:

- `python3 -B verify-universal.py universal-witness.json`
- `python3 -B verify-four-arcs.py four-arcs-witness.json`
- `python3 -B verify-middle.py middle-witness.json`
- `python3 -B verify-asymmetry.py`
- `python3 -B verify-packing.py`
- `python3 -B verify-full-side-algebra.py`
- `python3 -B verify-two-cap-algebra.py`

The supplied scripts verify the rational and algebraic certificates, not a formalization of the entire manuscript. All seven completed successfully in the tested environment. The seven standalone TikZ source files generate the included wide PDF figures.
