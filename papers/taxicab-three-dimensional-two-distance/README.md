# The exact two-distance set in three-dimensional taxicab space

Alexander Tolmachev, 28 December 2026. OpenCombGeo technical manuscript.

This note proves the unrestricted maximum of 19 points for at most two
positive distances in three-dimensional taxicab space, and the unique
checkerboard extremizer up to similarity. It resolves that specific
instance of the formula and uniqueness proposed by Balaji et al.
The 19-point construction and the axis-parallel restricted theorem
were known; the unrestricted bound and equality classification are
proved here. It does not settle more distances, other norms, higher
dimensions or the sphere-restricted assertion.

The proof is entirely analytic. No solver, numerical experiment or
certificate is required. The illustration is explanatory, not a proof.

## Files and reproduction

- `paper.tex`, `opencombgeo-journal.sty`, `figure-1.pdf`, `paper.pdf`: complete
  manuscript source and compiled four-page PDF.
- `make_figure.py`: reproducible illustration of the known configuration,
  using Python 3, Matplotlib and NumPy.
- `index.html`, `reader.css`, `citation.bib`, `card.json`,
  `history-labels.json`, `build_reader.py`, `build_integration.py`: native
  MathML reader, card, and exact regeneration of the Notes integration.
- `integration/`: reviewed literal math spans and exact reader-derived
  Notes excerpts for the usual OpenCombGeo integration.
- `release-manifest.json`, `SHA256SUMS.txt`: checksums and scope.

In a standard LaTeX environment:

    python3 make_figure.py
    pdflatex -interaction=nonstopmode -halt-on-error paper.tex
    pdflatex -interaction=nonstopmode -halt-on-error paper.tex

The native reader and integration additionally require Pandoc and Python lxml:

    python3 build_reader.py
    python3 build_integration.py

Two independent cold mathematical and bounded primary/AI literature
reviews of the exact analytic proof passed. The cited older equilateral
bound, checkerboard construction, axis-parallel restricted theorem,
ternary signature technique and recent general normed-space and scalar
asymptotic results are distinguished explicitly. No absolute historical
priority or external journal review is claimed.

## AI Usage

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
