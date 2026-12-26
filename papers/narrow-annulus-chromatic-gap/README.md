# Exponential chromatic gaps in narrow annulus graphs

Alexander Tolmachev, 26 December 2026.

The paper establishes the uniform exponential growth order of the chromatic-to-clique ratio in finite Euclidean annulus graphs, answering the missing narrow-interval question in Lichev and Mihaylov (2024). An elementary transfer from unit-distance graphs contained in balls of radius below 1/sqrt(2) gives an explicit analytical lower bound via a classical Frankl–Wilson construction. It also transfers stronger previously reported spherical estimates, with explicit attribution. No claim is made about the separate double-cap conjecture or the optimal exponential base.

## Reproduction

- Run `python3 make_figure.py` (Matplotlib and NumPy) to reproduce the schematic vector PDF and preview PNG.
- Run `pdflatex paper.tex` twice, or until references stabilize, on a LaTeX installation with the supplied style.
- Run `python3 build_reader.py` (Pandoc and lxml) after compilation to regenerate the native MathML reader `index.html` and canonical `citation.bib`.
- `card.json` contains collection metadata.

The elementary theorem is fully analytical. The stronger numerical spherical lower bound is cited as reported by its authors; it is not recomputed in this package. All literature references are public links.
