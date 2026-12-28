# Coordinate rigidity and extremal distance counts in generic ℓₚ spaces

Alexander Tolmachev, 27 December 2026. OpenCombGeo.

For each fixed dimension d≥2, this note establishes the exact quadratic leading coefficient for both the maximum unit-distance count and maximum diameter-pair count in the ℓₚ norm for all but finitely many real exponents p>1, including every rational noninteger. Outside a finite rigidity exception set, large equilateral families contain subfamilies with pairwise disjoint sets of varying coordinates. In even dimensions d=2k≥6, for all sufficiently large n, uniformly in non-Euclidean exponents outside the rigidity set, the exact finite counts are t_k(n)+n−k and t_k(n)+k, respectively, and extremizers lie on coordinate Lenz circles. Here t_k(n) is the edge count of the balanced complete k-partite graph.

The argument uses the established definable grid extraction theorems of Bukh–Matoušek and Chernikov–Galvin–Starchenko, the elementary character decomposition of a finite radical extension of a complex function field, and a simple divisor obstruction. The coordinate rigidity theorem, finite-exception argument, and non-Euclidean finite extrema are the contributions. The earlier even-integer leading coefficient, Euclidean exact diameter count and residue-dependent Euclidean unit-distance count, graph stability and planar homothet intersection results are credited. No all-exponent theorem, determination of the exceptional sets, finite exact result for odd dimensions or dimension four, or least finite threshold is asserted. The mixed gauge corollary has an exceptional set of dimension at most d−1, not necessarily finite.

The figure illustrates the unique axis cycle and a finite non-axis unit-chord path at p=3/2. All upper proofs are analytic; the figure is not a computational certificate.

- `paper.tex`, `opencombgeo-journal.sty`, `figure-1.pdf`: complete LaTeX source.
- `paper.pdf`: compiled nine-page manuscript.
- `make_figure.py`, `figure-1.png`: reproducible vector/PNG illustration (NumPy numerical bisection only for drawing).
- `index.html`, `reader.css`, `build_reader.py`: native MathML reading edition and generator.
- `card.json`, `citation.bib`, `history-labels.json`: card metadata, references and citation.
- `integration/`, `build_integration.py`: reviewed literal math spans and exact reader-derived Notes excerpts.

Rebuild: run `python3 make_figure.py` (NumPy and Matplotlib), then `pdflatex -interaction=nonstopmode -halt-on-error paper.tex` twice (TeX Live), followed by `python3 build_reader.py` and `python3 build_integration.py` (Pandoc and lxml). The reading edition uses shared site assets; this package does not deploy the site. Verify distributed files using `sha256sum -c SHA256SUMS.txt`.

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
