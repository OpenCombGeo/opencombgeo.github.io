# Strictly antipodal pairs near the cross-polytope

Alexander Tolmachev, 28 December 2026. OpenCombGeo.

For a full-dimensional d-polytope with d+1 ≤ n ≤ 2d−1 vertices, the strict antipodal graph has maximum degree at least d/34. For every integer L ≥ 1 and d ≥ 2048L the exact minimum number of strict antipodal pairs among polytopes with 2d−L vertices is (2L+1)d−3L(L+1)/2. This determines a linear-size range adjacent to the cross-polytope vertex count. The proof uses a crossing matching forced by a closed vertex-neighborhood union, a large concurrent family, the geometry of cube sections and the projection bounds of Makai, Martini, Nguyên, Soltan and Talata.

The iterated cross-polytope pyramid construction and the L=1 exact count are prior (the latter credited to Nguyên 1990 as reported by Makai and Martini 1993, who also report their independent rediscovery). The matching-case characterization, old lower and projection bounds, and earlier OpenCombGeo near-simplex component argument are credited. No all-intermediate exact formula, least threshold or optimal numerical constant is asserted.

The figure is a schematic of segment intersections and concurrency, not a planar realization of the strict antipodal graph or a computational certificate. The proofs are mathematical.

- `paper.tex`, `opencombgeo-journal.sty`, `figure-1.pdf`: complete LaTeX source.
- `paper.pdf`: compiled manuscript.
- `make_figure.py`, `figure-1.png`: reproducible vector and PNG illustration.
- `index.html`, `reader.css`, `build_reader.py`: native MathML reading edition and generator.
- `card.json`, `citation.bib`, `history-labels.json`: card metadata, references and citation.
- `integration/`, `build_integration.py`: exact reviewed math spans and reader-derived Notes excerpts.

Rebuild: run `python3 make_figure.py` (Matplotlib), then `pdflatex -interaction=nonstopmode -halt-on-error paper.tex` twice (TeX Live), followed by `python3 build_reader.py` and `python3 build_integration.py` (Pandoc and lxml). For deterministic PDF metadata use `SOURCE_DATE_EPOCH=1798416000 FORCE_SOURCE_DATE=1` (28 December 2026 00:00 UTC). The reading edition uses shared site assets; this package does not deploy the site. Verify distributed files using `sha256sum -c SHA256SUMS.txt`.

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
