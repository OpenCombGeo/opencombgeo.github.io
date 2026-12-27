# The quadratic threshold for unit equilateral triangles in normed planes

Alexander Tolmachev, 27 December 2026.

The manuscript gives a uniform sharp quadratic threshold for unit equilateral triangles among arbitrary planar point sets, with absolute O(n^{3/2}) bounds for all regular triangles and for the nonquadratic remainder in the long-facet case. Every polygonal norm without long facets attains the n^{3/2} order. Brass's three-short-segment construction and the classical crossing-number and incidence theorems are fully credited.

- `paper.tex`, `opencombgeo-journal.sty`: self-contained LaTeX source (compile twice with `pdflatex paper.tex`).
- `figure.py`, `figure-1.png`: illustrative lower constructions; regenerate using Python 3, NumPy and Matplotlib. The script checks all 12 and 27 indicated triangle triples using the corresponding norms. The proofs are analytical and do not rely on computation.
- `build_reader.py`, `reader.css`: native MathML reading edition generated with Pandoc and lxml from the same LaTeX source.
- `card.json`, `citation.bib`: publication metadata and standalone citation.
