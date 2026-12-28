# Fixed-norm diameter density and graph universality via antipodal segments

Alexander Tolmachev, 28 December 2026. OpenCombGeo.

For every d≥3, let σ_d denote the maximum number of pairwise nonparallel nondegenerate whole-set strictly antipodal segments in R^d. This finite invariant equals the largest fixed strictly convex norm equilateral-family parameter, and also the greatest number of colors for universal induced diameter-graph realizations on a single compact countable carrier in one fixed positively curved smooth norm. The optimal limiting unit-distance and diameter density is (1−1/σ_d)/2 in fixed strict norms. The invariant is decidable by a finite polynomial system with rational witnesses for feasible instances. Uniformly for families of strictly convex norms with modulus at separation 1/2 bounded below, the excess over the leading density is O(n^(2−2^(−σ_d))). Both the four-corner argument and the convex interpolation/graph bump construction are prior project arguments, and the graph estimates and fixed-norm limit formula are classical. The result does not determine new higher-dimensional numerical values, settle the arbitrary varying-norm or weak antipodal simplex conjectures, or assert exponent optimality.

The figure is a reproducible schematic of opposite nonparallel segments and curved local jets, not a certificate of a new numerical example.

- `paper.tex`, `opencombgeo-journal.sty`, `figure-1.pdf`: complete LaTeX source.
- `paper.pdf`: compiled paper.
- `make_figure.py`, `figure-1.png`: reproducible illustration.
- `index.html`, `reader.css`, `build_reader.py`: native MathML reading edition and generator.
- `card.json`, `citation.bib`, `history-labels.json`: card metadata, references and citation.
- `integration/`, `build_integration.py`: reviewed literal card math spans and exact reader-derived Notes excerpts.

Rebuild: run `python3 make_figure.py` (Matplotlib and NumPy), then `pdflatex -interaction=nonstopmode -halt-on-error paper.tex` twice (TeX Live), followed by `python3 build_reader.py` and `python3 build_integration.py` (Pandoc and lxml). For deterministic PDF metadata use `SOURCE_DATE_EPOCH=1798416000 FORCE_SOURCE_DATE=1` (28 December 2026 00:00 UTC). The reading edition uses shared site assets; this package does not deploy the site. Verify distributed files using `sha256sum -c SHA256SUMS.txt`.

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
