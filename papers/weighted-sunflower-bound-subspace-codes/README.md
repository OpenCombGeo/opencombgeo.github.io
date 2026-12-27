# A weighted sunflower bound for equidistant subspace codes

Alexander Tolmachev, 27 December 2026.

The result applies to vector dimension K >= 4 over every finite field, with arbitrary finite ambient dimension and pairwise intersection dimension exactly one. A non-sunflower family has size less than 1 + 4[K]_q^2/q, with a stronger explicit root bound. The geometric incidence count is credited to Blokhuis–De Boeck–D'haeseleer (2022); the new weighted Jensen lower bound yields the exponent improvement. No optimum or vector-dimension-three claim is made.

- `paper.tex`, `opencombgeo-journal.sty`: self-contained LaTeX source; compile twice using `pdflatex paper.tex`.
- `figure.py`, `figure-1.png`: plot reproduced with Python 3, NumPy and Matplotlib using the analytic formulae. No computation is needed for the proof.
- `build_reader.py`, `reader.css`: native-MathML reading edition generated from the same source with Pandoc and lxml.
- `card.json`, `citation.bib`: publication metadata and standalone citation.
