# A better lower bound for six-part diameter partitions in the plane

Alexander Tolmachev · 2026-12-25

The publication sources and figures are here. Compile using pdfLaTeX with a standard TeX Live installation (including AMS packages, Latin Modern, geometry, hyperref, microtype, graphicx, TikZ, booktabs, fvextra and needspace). Run `pdflatex -no-shell-escape -halt-on-error paper.tex` three times. The ready publication PDF is in `../../preprints/reuleaux-heptagon-six-partitions.pdf`.

The argument is analytic. The schematic is original TikZ in the manuscript. The supplied PNG is a faithful crop of the compiled illustration for the reading edition.

Run `python3 -B verify.py` using Python 3.10+ and the standard library only (replayed with Python 3.12.16). The script checks rational interval bounds for the radial estimates and the three distinct squared chords. Reflection gives the remaining two chord inequalities. No search over coverings is performed.
