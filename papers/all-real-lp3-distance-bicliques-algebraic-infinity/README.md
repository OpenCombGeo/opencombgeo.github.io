# Uniform distance bounds in three-dimensional ℓₚ spaces and algebraic obstructions at infinity

Alexander Tolmachev, 28 December 2026. OpenCombGeo.

For every real exponent p>1, unit-distance graphs in three-dimensional ℓₚ space exclude a complete bipartite graph of one fixed size, independently of p. Both the maximum unit-distance count and the maximum diameter-pair count are O(n^(17/11)), uniformly in p, and O_p(n^(3/2)) for fixed rational p. The proof combines a nonintegral analytic endpoint obstruction with algebraic obstructions at projective infinity. In particular, the projective infinity of the closure of the sum of two irreducible complex affine curves, when the sum has dimension two, consists of finitely many projective lines. For even degrees q≥d≥4, a Zariski-open dense class of positively curved homogeneous polynomial norms yields the semialgebraic bound O_{d,q}(n^(2d/(d+1))).

The parameter-uniform definable extraction and incidence estimates, classical analytic and algebraic geometry, previous disjoint-infinity join formula, and earlier fixed analytic-norm and even-integer ℓₚ results are credited. We prove neither a new general incidence theorem nor an optimal incidence exponent, and make no all-real ℓₚ assertion in dimensions above three. The generic polynomial statement concerns coefficient-space Zariski genericity within the open class of positively curved norms, not Baire genericity among all norms.

The figure is a schematic of common-pole cancellation and conjugate projective directions. All mathematical proofs are analytic; the figure is not a computational certificate.

- `paper.tex`, `opencombgeo-journal.sty`, `figure-1.pdf`: complete LaTeX source.
- `paper.pdf`: compiled ten-page manuscript.
- `make_figure.py`, `figure-1.png`: reproducible vector/PNG illustration.
- `index.html`, `reader.css`, `build_reader.py`: native MathML reading edition and generator.
- `card.json`, `citation.bib`, `history-labels.json`: card metadata, references and citation.
- `integration/`, `build_integration.py`: reviewed literal math spans and exact reader-derived Notes excerpts.

Rebuild: run `python3 make_figure.py` (Matplotlib), then `pdflatex -interaction=nonstopmode -halt-on-error paper.tex` twice (TeX Live), followed by `python3 build_reader.py` and `python3 build_integration.py` (Pandoc and lxml). The reading edition uses shared site assets; this package does not deploy the site. Verify distributed files using `sha256sum -c SHA256SUMS.txt`.

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
