# Chromatic numbers of polytopal norms near the Euclidean norm

Alexander Tolmachev, 25 December 2026. Part of OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry.

For every fixed (d≥2), every sequence of centrally symmetric polytopes converging to the Euclidean ball or an ellipsoid has lower-limit ordinary norm-distance chromatic number at least that of the limiting Euclidean norm. The proof uses facet-direction continuity projections and their pairwise orthogonal residuals, plus uniform Fourier convergence of surface measures. A quantitative planar estimate transfers any finite Euclidean non-k-colorable unit-distance obstruction. In particular, all sufficiently large regular even-sided polygon norms require at least six colors using OpenAI's September 2026 Euclidean lower bound. The general finite-polygon question and arbitrary nonpolytopal perturbations are not settled.

## Files and reproduction

- `paper.tex`, `opencombgeo-journal.sty`, `paper.pdf`: manuscript and publication style.
- `figure-1.pdf`, `figure-1.png`, `make_figure.py`: illustration of facet-normal localization and nearly stationary chains, reproducible with Matplotlib.
- `index.html`, `reader.css`, `build_reader.py`: native MathML reading edition, generated with Pandoc and lxml.
- `card.json`: catalogue metadata.
- `SHA256SUMS`: checksums of the supplied article files.

The proof is analytic and uses no computational certificate. Run `python3 make_figure.py`, followed by `pdflatex paper.tex` twice, to create the manuscript; run `python3 build_reader.py` to recreate the reader. Fresh PDF and figure compilations may have different bytes from the delivered files.
