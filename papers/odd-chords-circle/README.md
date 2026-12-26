# Three colors for odd distances on a circle

Alexander Tolmachev · 2026-12-21

The publication sources and figures are here. Compile using pdfLaTeX with a standard TeX Live installation (including AMS packages, Latin Modern, geometry, hyperref, microtype, graphicx and TikZ). Run `pdflatex -no-shell-escape -halt-on-error paper.tex` three times. The ready publication PDF is in `../../preprints/odd-chords-circle.pdf`.

The two supplied figure generators use Python 3 and ReportLab (tested 3.12.16 and ReportLab 4.4.10). In a copy of the source directory, run `python3 -B draw-figure.py` and `python3 -B draw-character.py`. These include exact arithmetic checks for the illustrated configurations. The original figure PDFs and SVGs are included; the proof itself is analytic. Earlier editions are superseded by this manuscript.
