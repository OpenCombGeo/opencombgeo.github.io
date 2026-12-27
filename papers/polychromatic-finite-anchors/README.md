# Finite anchors and polychromatic colorings of infinite isometric copies

Alexander Tolmachev, 27 December 2026.

This paper establishes countable polychromatic coloring for every infinite metric configuration in all finite-dimensional spaces with a norm real analytic away from zero, and in every finite-dimensional lp space with exponent strictly between one and infinity. It gives a hereditary criterion for countable fixed configurations and finite distance measurements. Odd integral exponents use bounded configurations for the hereditary result; the unbounded full-copy result is prior. The results are about arbitrary metric copies and ordinary colorings, not Borel or measurable ones. The strictly convex planar and polynomial-power cases are explicitly credited to earlier work.

## Files
- `paper.tex`, `opencombgeo-journal.sty`: complete LaTeX source.
- `make_figure.py`, `figure-1.pdf`, `figure-1.png`: schematic of the finite anchors and tangent argument.
- `build_reader.py`, `reader.css`: native MathML reader and typography.
- `card.json`, `citation.bib`: collection card and citation.

The arguments are analytical and set-theoretic; no computational certificate or experiment is required. The illustration is schematic, not experimental data. Regenerate it with Python 3 and Matplotlib using `python3 make_figure.py`. Compile the manuscript three times with pdfLaTeX, with shell escape disabled. Generate the native MathML reader using `python3 build_reader.py` with Pandoc and lxml; `math-typography.css` and `math-reading.js` are shared public site assets.
