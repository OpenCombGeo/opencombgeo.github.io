# The linear–quadratic transition for unit triangles in convex position in normed planes

Alexander Tolmachev, 27 December 2026.

The manuscript gives the exact maximum n−2 for boundary points in any normed plane without a unit-circle segment of norm length greater than one, and the sharp leading coefficient 1/8 for the quadratic maximum in every norm with such a segment. A stability consequence and strictly convex-position bounds are included. The classical Euclidean counts and Brass's completion map are credited.

- `paper.tex`, `opencombgeo-journal.sty`: self-contained LaTeX source (compile twice with `pdflatex paper.tex`).
- `figure.py`, `figure-1.png`: illustrative lower constructions; regenerate using Python 3, NumPy and Matplotlib. The proofs are analytical and do not rely on computation.
- `build_reader.py`, `reader.css`: native MathML reading edition generated with Pandoc and lxml from the same LaTeX source.
- `card.json`, `citation.bib`: publication metadata and standalone citation.
