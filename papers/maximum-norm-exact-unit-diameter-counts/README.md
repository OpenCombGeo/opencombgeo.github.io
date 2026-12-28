# Exact numbers of unit distances and diameter pairs in the maximum norm

Alexander Tolmachev, 28 December 2026. OpenCombGeo.

Write N=2^(d−1), and let t_N(n) be the number of edges of the balanced complete N-partite graph. In the fixed maximum norm on R^d the exact maximum number of diameter pairs among n distinct points is min{n(n−1)/2, t_N(n)+N} for every d,n≥1. For fixed d≥3 and sufficiently large n, the exact maximum unit-distance count is t_N(n)+floor(ceil(n/N)/2). Every sufficiently large diameter extremizer in d≥3, normalized to diameter one, lies on a cube-edge perfect matching, has balanced classes, and contains both endpoints of each matched edge. Every sufficiently large unit-distance extremizer in d≥3 lies on parallel coordinate lines of a parallel cube-edge perfect matching. Its graph is complete across the classes, with a maximum matching in only one class.

Brass's exact planar formulas and paired construction, the classical parallel cube-edge construction credited to Grünbaum and Makai–Martini, the exact diameter lower construction explicitly stated by Makai–Martini–Nguyên–Soltan–Talata, the classification of four antipodal segments in three dimensions by Csikós–Kiss–Swanepoel–de Wet, Swanepoel's leading quadratic coefficient and the Erdős–Simonovits stability framework are credited. No all-n unit count, least threshold, small-n structural classification, or maximum over other norms is asserted.

The figure illustrates the two constructions in dimension three; it is not a computational certificate or an assertion of unit-distance optimality at the depicted small cardinality. All proofs are mathematical.

- `paper.tex`, `opencombgeo-journal.sty`, `figure-1.pdf`: complete LaTeX source.
- `paper.pdf`: seven-page compiled manuscript.
- `make_figure.py`, `figure-1.png`: reproducible vector/PNG illustration.
- `index.html`, `reader.css`, `build_reader.py`: native MathML reading edition and generator.
- `card.json`, `citation.bib`, `history-labels.json`: card metadata, references and citation.
- `integration/`, `build_integration.py`: exact reviewed math spans and reader-derived Notes excerpts.

Rebuild: run `python3 make_figure.py` (Matplotlib), then `pdflatex -interaction=nonstopmode -halt-on-error paper.tex` twice (TeX Live), followed by `python3 build_reader.py` and `python3 build_integration.py` (Pandoc and lxml). The reading edition uses shared site assets; this package does not deploy the site. Verify distributed files using `sha256sum -c SHA256SUMS.txt`.

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
