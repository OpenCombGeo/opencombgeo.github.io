# A uniform bound for spherical codes just above the orthoplex

Alexander Tolmachev · 27 December 2026

The new result is a uniform one-sided lower bound on the largest inner product of a real spherical code with 2d + k points. It matches the prior antipodal construction for growing k = o(d^{1/14}); the exponent is not asserted optimal. The proof is analytic and uses no computer search or external numerical certificate.

## Reproduction

1. With Python 3, NumPy and Matplotlib, run `python3 make_figure.py` to generate the schematic in PDF and PNG.
2. Install a standard TeX Live distribution including the packages in `opencombgeo-journal.sty`. Run `pdflatex -halt-on-error paper.tex` twice (or until references stabilize). The figure and style must be beside the source.
3. With Pandoc and Python lxml installed, run `python3 build_reader.py`. It converts the manuscript to native MathML, uses `paper.aux` to match equation, theorem and figure numbers to the PDF, and generates `index.html` and `citation.bib`.
4. Open `index.html` with `figure-1.png` next to it. Its site navigation uses the canonical collection paths; it is not intended to reconstruct the entire site locally. `card.json` gives the collection metadata and links to the primary sources.

