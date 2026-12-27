# Ball-packing dimensions of complete multipartite graphs

Author: Alexander Tolmachev. 27 December 2026.

This manuscript proves an analytic characterization of finite contact graphs of ordinary positive-radius balls, with variable radii, for complete multipartite graphs and a general graph-join normal form. It reduces the remaining decision in each dimension to a strict spherical-code question; it does not claim numerical solutions to all such problems. Congruent-ball contact dimensions are earlier work of Maehara; clique joins are earlier work of Chen.

## Files
- `paper.tex` and `opencombgeo-journal.sty`: complete LaTeX source.
- `figure-1.pdf`, `figure-1.png`, `make_figure.py`: illustration and its reproducible source.
- `build_reader.py`, `reader.css`: native MathML reader generator and typography.
- `card.json`, `citation.bib`: collection metadata and citation.

The proof is analytical and has no numerical or computational certificate. The illustration has no role in the proof. To regenerate it, run `python3 make_figure.py` with NumPy and Matplotlib. Build the manuscript using standard LaTeX (pdfLaTeX, Latin Modern, amsmath, amssymb, amsthm, microtype, geometry, graphicx, xcolor, hyperref); run pdfLaTeX three times with shell escape disabled. To regenerate the HTML reader, run `python3 build_reader.py` after compilation, with Pandoc and lxml; `math-typography.css` and `math-reading.js` are site-wide resources. 
