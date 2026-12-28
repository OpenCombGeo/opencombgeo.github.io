# Sharp unit-distance density in fixed strictly convex three-space

Alexander Tolmachev, 28 December 2026. OpenCombGeo.

For every fixed strictly convex three-dimensional norm the unit-distance and diameter-pair counts are at most n²/3 + Cδ n^(15/8), uniformly when the modulus of convexity at separation 1/2 is bounded below by δ>0. The limits belong to {0, 1/4, 1/3}; the largest value is attained by the prior fixed smooth OpenCombGeo construction. The all-dimensional geometric reduction averages four norming functionals to annihilate two short-pair directions and obtains strictly antipodal whole-set segments with positive support gaps. The three-dimensional bound follows from the classical maximum of three such segments and local clique counts. The result does not settle the pointwise strict-antipodal-family conjecture for norms allowed to vary arbitrarily, the linear remainder in Makai et al., or the optimal remainder exponent.

The existing fixed-norm limit formula, antipodal-segment theorem, hypergraph estimate and clique recurrence are credited. The figure is illustrative, not a numerical certificate.

- `paper.tex`, `opencombgeo-journal.sty`, `figure-1.pdf`: complete LaTeX source.
- `paper.pdf`: compiled paper.
- `make_figure.py`, `figure-1.png`: reproducible illustration.
- `index.html`, `reader.css`, `build_reader.py`: native MathML reading edition and generator.
- `card.json`, `citation.bib`, `history-labels.json`: card metadata, references and citation.
- `integration/`, `build_integration.py`: reviewed literal card math spans and exact reader-derived Notes excerpts.

Rebuild: run `python3 make_figure.py` (Matplotlib and NumPy), then `pdflatex -interaction=nonstopmode -halt-on-error paper.tex` twice (TeX Live), followed by `python3 build_reader.py` and `python3 build_integration.py` (Pandoc and lxml). For deterministic PDF metadata use `SOURCE_DATE_EPOCH=1798416000 FORCE_SOURCE_DATE=1` (28 December 2026 00:00 UTC). The reading edition uses shared site assets; this package does not deploy the site. Verify distributed files using `sha256sum -c SHA256SUMS.txt`.

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
