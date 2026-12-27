# Exact Euclidean contact embeddings of sparse graphs

Author: Alexander Tolmachev. 27 December 2026.

This article proves exact sparse Gram completion with prescribed inner products, rational congruent-ball contact realizations, a simultaneous shortest/longest-distance construction, and a Euclidean contact-dimension bound for trees of growing maximum degree. It does not claim novelty for threshold graph embeddings, classical clique-join lower bounds or the spherical-code estimates used.

## Files
- `paper.tex`, `opencombgeo-journal.sty`: full LaTeX source.
- `figure-1.pdf`, `figure-1.png`, `make_figure.py`: a schematic illustration and source.
- `build_reader.py`, `reader.css`: MathML reader generator and typography.
- `card.json`, `citation.bib`: collection metadata and citation.

The proof is analytical; there is no computational certificate. The figure is illustrative only. Run `python3 make_figure.py` with NumPy and Matplotlib to regenerate it. Run pdfLaTeX three times with shell escape disabled to build the manuscript. The native MathML reader can then be generated with `python3 build_reader.py`, using Pandoc and lxml; `math-typography.css` and `math-reading.js` are shared site assets.
