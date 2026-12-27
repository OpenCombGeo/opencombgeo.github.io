# Circumradii of spherical two-distance representations

Author: Alexander Tolmachev. 27 December 2026.

This article answers Musin’s monotonicity and convexity conjecture for the simplex parameter interval and proves that all rational squared radii at least 1/2 occur in connected graphs with finite minimal spherical two-distance circumradii. It also shows unboundedness and the closure of the finite radius set. The basic Euclidean distance matrix radius formula, spherical criterion and boundary spectral expression are earlier results; the irrational part of the range is not classified.

## Files
- `paper.tex`, `opencombgeo-journal.sty`: full LaTeX source.
- `figure-1.pdf`, `figure-1.png`, `make_figure.py`: a schematic illustration and source.
- `build_reader.py`, `reader.css`: MathML reader generator and typography.
- `card.json`, `citation.bib`: collection metadata and citation.

The proof is analytical; there is no computational certificate. The figure is illustrative only. Run `python3 make_figure.py` with Matplotlib to regenerate it. Run pdfLaTeX three times with shell escape disabled to build the manuscript. The native MathML reader can then be generated with `python3 build_reader.py`, using Pandoc and lxml; `math-typography.css` and `math-reading.js` are shared site assets.
