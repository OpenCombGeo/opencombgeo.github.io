# The worst-case diameter of faithful integer-distance representations

Alexander Tolmachev, 27 December 2026.

This paper determines the logarithmic order of the worst-case minimum diameter of faithful integer-distance representations of finite graphs in the plane, even allowing collinear triples in the lower bound. The upper construction on a circle groups Gaussian prime obstructions by nonedge stars. The lower bound uses the explicit degree-dependent rational-point estimates and radical-surface framework of Greenfeld, Iliopoulou and Peluse, with a different lower-degree projection argument to count common neighbors. Earlier work by Maehara, Ota and Tokushige, Solymosi, and the number-theoretic antecedents is credited. The theorem does not determine graph-specific optimal diameters or solve the rational-distance representation problem.

## Files
- `paper.tex`, `opencombgeo-journal.sty`: complete LaTeX proof.
- `make_figure.py`, `figure-1.pdf`, `figure-1.png`: illustration of the five-cycle's ternary prime assignments.
- `build_reader.py`, `reader.css`: native MathML reader and typography.
- `card.json`, `citation.bib`: collection card and citation.

The result is analytical, not dependent on numerical calculations. Regenerate the illustration using `python3 make_figure.py` (Python 3, NumPy and Matplotlib). Compile `paper.tex` with pdfLaTeX three times with shell escape disabled. Generate the native MathML reader using `python3 build_reader.py` (Pandoc and lxml); the public shared site assets provide the math typography and reader scripts.
