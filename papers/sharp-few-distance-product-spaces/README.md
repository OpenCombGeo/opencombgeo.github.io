# Sharp growth of few-distance sets in sub-Euclidean products

Alexander Tolmachev, 27 December 2026.

For every fixed 1 <= p < 2 and s >= 2, the largest s-distance sets in ordinary lp^n, l_p products of uniformly bounded-dimensional nonzero Euclidean blocks, and product circles have sharp order (n log n)^s. A more general upper bound holds for products of uniformly doubling factors with distance-to-power-p kernels of negative type. The new upper bound uses a Schur-factorization/nuclear-norm polynomial argument; the lower construction follows by Cartesian products from Lepsveridze's published equilateral construction. The circle extension uses an explicit signed factorization. The work does not claim a new equilateral result, optimal leading constants, arbitrary Lp subspaces, or arbitrary flat tori.

- `paper.tex`, `opencombgeo-journal.sty`: self-contained LaTeX source (compile twice with `pdflatex paper.tex`).
- `figure.py`, `figure-1.png`: illustrative scalar correction, reproduced with Python 3, NumPy and Matplotlib. The proofs are analytical and do not rely on computation.
- `build_reader.py`, `reader.css`: reading edition with native MathML, generated with Pandoc and lxml from the same LaTeX source.
- `card.json`, `citation.bib`: publication metadata and standalone citation.
