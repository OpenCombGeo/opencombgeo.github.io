# Unit-distance connectivity in normed domains

Author: Alexander Tolmachev. 27 December 2026.

The unit-ball facetlessness criterion is sharp for connected open sets and for full-dimensional closed convex sets. The paper resolves the nonclosed Euclidean critical-radius question and extends connectivity to arbitrary convex sets in facetless norms, as well as regular closed domains of sufficient circumradius. The diameter conclusion is for strictly convex norms; no quantitative diameter bound or general subcritical nonconvex classification is claimed.

## Files
- `paper.tex`, `opencombgeo-journal.sty`: full LaTeX source.
- `figure-1.pdf`, `figure-1.png`, `make_figure.py`: explanatory figure and source.
- `build_reader.py`, `reader.css`: native MathML reader generator and typography.
- `card.json`, `citation.bib`: collection metadata and citation.

The proof is analytical; no computational certificate is required. The figure is illustrative only. Run `python3 make_figure.py` with NumPy and Matplotlib to regenerate it. Run pdfLaTeX three times with shell escape disabled to build the manuscript. Generate the native MathML reader with `python3 build_reader.py` using Pandoc and lxml; `math-typography.css` and `math-reading.js` are shared site assets.

