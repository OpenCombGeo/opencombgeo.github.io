# A sharp density threshold for homothetic covers of a simplex

Alexander Tolmachev, 25 December 2026.

The article determines the exact covering ratio and the unique optimal anchor configuration for all N ≥ 3r, and proves that balanced blocks are strictly suboptimal for r ≥ 3 and r ≤ N ≤ 3r−3. Novelty concerns the full linear range with at least three extra copies and the threshold counterexamples, not the known one-/two-extra-copy results, barycentric normalization, or the classical triangle seed on its own. The two boundary layers remain outside the stated result.

The proof is analytic; no finite search or computational certificate is required.

- `paper.tex`: LaTeX source.
- `opencombgeo-journal.sty`: shared 11pt publication style.
- `figure-1.pdf`, `figure-1.png`: original support diagrams.
- `make_figure.py`: redraws the diagram (Python 3 and matplotlib).
- `card.json`: result and references.
- `citation.bib`: citation.
- `build_reader.py`, `reader.css`: native MathML reader generator (Python 3, lxml, Pandoc).

Build: run `python3 make_figure.py` if drawings need regenerating, then `pdflatex -interaction=nonstopmode -halt-on-error paper.tex` twice, and `python3 build_reader.py` for the HTML edition. The PDF version uses the vector figure; the reader uses the corresponding PNG.

The exact r=1 formula is due to Yu–Gao–He–Wu (2023, Theorem 10); Fischetti's 9 December 2026 Zenodo abstract reports exact r=2 values and rigidity for n≥3. No reliance is placed on Fischetti's unverified proofs. The new article supplies an independent derivation for its stated range. The documented triangle covering ratio 8/15 is credited to Lassak (1987), recorded by Wu–Xu (2018), Table 1.
