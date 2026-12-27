# Diameter and unit-distance asymptotics in even-integer ℓₚ spaces

Alexander Tolmachev, 27 December 2026. OpenCombGeo.

For every fixed integer dimension d≥2 and positive even exponent p≥2, this note determines the exact quadratic leading coefficient of both the maximum unit-distance count and maximum diameter-pair count. The finite obstruction is stronger: if every part of a complete multipartite unit-distance configuration contains more than p^d points, there are at most floor(d/2) parts. The proof extends the cross-distance polynomial to complex affine algebraic sets, applies degree-filtered linear functionals and obtains two mutually orthogonal real directions from each part. The known geometric lower construction gives the matching coefficient. The Euclidean case, the planar subquadratic unit-distance estimate, the Lenz lower construction, and the extremal graph theorem are classical; these are not claimed as new. The result concerns fixed even integer exponents and does not settle the suggested coefficient for other real exponents or assert a finite-n exact extremum.

All mathematical proofs are analytic. The illustration gives the classical lower construction for p=4 in two disjoint coordinate planes; it is not computational evidence for the upper bound.

- `paper.tex`, `opencombgeo-journal.sty`, `figure-1.pdf`: complete LaTeX source.
- `paper.pdf`: compiled four-page manuscript.
- `make_figure.py`, `figure-1.png`: reproducible vector/PNG illustration of the classical lower construction.
- `index.html`, `reader.css`, `build_reader.py`: native MathML reading edition and generator.
- `card.json`, `citation.bib`, `history-labels.json`: card metadata, references and citation.
- `integration/`, `build_integration.py`: reviewed literal math spans and exact reader-derived Notes excerpts for the public adapter.

Rebuild: run `python3 make_figure.py` (NumPy and Matplotlib), then `pdflatex -interaction=nonstopmode -halt-on-error paper.tex` twice (TeX Live), followed by `python3 build_reader.py` and `python3 build_integration.py` (Pandoc and lxml). The reading edition uses shared site assets; this package does not deploy the site. Verify distributed files using `sha256sum -c SHA256SUMS.txt`.

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
