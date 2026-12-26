# Forbidden minors for cross-exponent graph embeddability

Alexander Tolmachev, 26 December 2026.

This note characterizes the edge-length preserving graphs in the two strict exponent ranges stated in Theorem 1, for every source and target dimension at least two. The theorem uses the classical Hanner inequalities and the known K4-minor-free sufficiency; the new application is the exact forbidden-minor characterization across exponents. The corresponding bare infinite-dimensional nonembedding and the roundness comparison are prior, and no new graph classification at p=1 is asserted.

## Reproduction
- Run `python3 make_figure.py` (Matplotlib and NumPy) to reproduce the schematic vector PDF and preview PNG.
- Run `pdflatex paper.tex` twice, or until references stabilize, on a LaTeX installation with the supplied style.
- Run `python3 build_reader.py` (Pandoc and lxml) after compilation to regenerate the native MathML reader `index.html` and canonical `citation.bib`.
- `card.json` contains collection metadata.

The figure illustrates the four-point configuration and the theorem's parameter ranges; no search or external data is required. All literature references are to public scholarly works.
