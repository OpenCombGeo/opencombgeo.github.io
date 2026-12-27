# Sharp small-radius Kneser–Poulsen inequalities and volume determination in space forms

Alexander Tolmachev, 27 December 2026.

The manuscript proves the exact uniform radius for volume determination in all complete real space forms and the sharp three-ball union and intersection contraction inequalities. It gives the same sharp intersection cap for arbitrary disk families on quotient surfaces. Known model-space inequalities and qualitative rigidity theorems are cited explicitly; arbitrary-family union monotonicity on quotients is not asserted.

- `paper.tex`, `opencombgeo-journal.sty`: self-contained LaTeX source (compile twice with `pdflatex paper.tex`).
- `figure.py`, `figure-1.png`: illustrative unit-square torus example; regenerate with Python 3, NumPy and Matplotlib. The proofs are analytical and do not depend on computational verification.
- `build_reader.py`, `reader.css`: native MathML reading edition generated with Pandoc and lxml from the same LaTeX source.
- `card.json`, `citation.bib`: publication metadata and standalone citation.
