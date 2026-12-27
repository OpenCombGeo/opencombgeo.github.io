# Sharp degree-to-clique bounds for stratified measures

Author: Alexander Tolmachev. 27 December 2026.

This article establishes the sharp factor 2^d for stratified measures in normed spaces with centered homothetic unit-ball sections. In two dimensions it gives the exact clique mass of strictly positive continuous periodic stripe densities using an opposite-quantile construction. The general ratio theorem also covers periodic and finite transverse measures with atoms. No claim is made for arbitrary finite unit-disk graphs or arbitrary densities.

## Files
- `paper.tex`, `opencombgeo-journal.sty`: complete LaTeX source.
- `figure-1.pdf`, `figure-1.png`, `make_figure.py`: illustrative quantile-section figure and its generation code.
- `build_reader.py`, `reader.css`: native MathML reader generator and typography.
- `card.json`, `citation.bib`: collection card and citation.

The proof is analytical; there is no computational certificate. The numerical figure is schematic only and does not certify an optimal body. Run `python3 make_figure.py` with NumPy, SciPy and Matplotlib to regenerate it. Run pdfLaTeX three times with shell escape disabled to build the manuscript. Generate the native MathML reader using `python3 build_reader.py` with Pandoc and lxml; `math-typography.css` and `math-reading.js` are shared site assets.

