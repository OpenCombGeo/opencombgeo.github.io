# Undecidability of exact chromatic thresholds on the real line

Alexander Tolmachev, 27 December 2026.

The article transfers recent translational monotiling theorems to ordinary and fractional chromatic thresholds for finite sets of algebraic distances in a fixed cubic ring. It also gives an explicit computable approximation for the fractional value, a rational-basis Euclidean lattice realization, and a connected rank-three example with no fully periodic optimal coloring. The results are for ordinary coloring and the supremum-of-finite-subgraphs fractional parameter, not Borel or measurable coloring.

## Files
- `paper.tex`, `opencombgeo-journal.sty`: complete LaTeX source.
- `figure-1.pdf`, `figure-1.png`, `make_figure.py`: illustrative three-point lattice tiling.
- `build_reader.py`, `reader.css`: native MathML reader and typography.
- `card.json`, `citation.bib`: collection card and citation.

The arguments are analytical; no computational certificate or experiment is required. The figure illustrates the tiling-to-coloring correspondence, not the aperiodic or undecidable tile construction. Regenerate it with Python 3 and Matplotlib using `python3 make_figure.py`. Compile the manuscript three times with pdfLaTeX, with shell escape disabled. Generate the native MathML reader using `python3 build_reader.py` with Pandoc and lxml; `math-typography.css` and `math-reading.js` are shared public site assets.
