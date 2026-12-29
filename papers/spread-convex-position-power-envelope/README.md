# Power-envelope bounds for convex position in spread-constrained point sets

## Public checkout and reproduction

- [Compiled PDF](../../preprints/spread-convex-position-power-envelope.pdf) and [native MathML reader](../../reading/spread-convex-position-power-envelope/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `python3 make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- To rebuild the manuscript locally, run the LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


Alexander Tolmachev, 29 December 2026. Part of [OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/).

For arbitrary finite point sets in every dimension at least two, the proof bootstraps a uniform power bound on local point counts and gives an explicit lower-bound exponent for convex-position subsets of spread-constrained sets. Near the critical spread, the exponent is asymptotic to the spread exponent deficit divided by its binary logarithm (with the logarithm taken of the reciprocal deficit). This improves the earlier displayed exponent dependence, but does not determine the optimal exponent in Antić et al.'s Problem 13. The uniform finite bound and fixed-parameter Las Vegas algorithm follow from the same argument. The spherical cap, reciprocal-distance collision estimate, earlier dense and regular-subclass estimates, and implicit grid algorithm are credited as prior work.

## Files and reproduction

- `paper.tex`, `opencombgeo-journal.sty`, and `figure-1.pdf` are the complete LaTeX source. Run `pdflatex paper.tex` until cross-references stabilize (four passes suffice with TeX Live, Latin Modern and standard AMS, microtype, graphics and hyperref packages). Set `SOURCE_DATE_EPOCH=1798502400` and `FORCE_SOURCE_DATE=1` for deterministic dates.
- `make_figure.py` reproduces the exponent comparison in PDF and PNG formats from the explicit formulas using Python 3, Matplotlib, NumPy and Python's decimal module. Set `SOURCE_DATE_EPOCH=1798502400` before generating the figure. The plot is illustrative; no numeric calculation is used to establish the proof.
- `build_reader.py` regenerates the native MathML reader and citation metadata from the TeX, aux file, card and reader style, using Python 3, Pandoc and lxml. `build_integration.py PATH_TO_SITE_TOOLS` generates literal card math spans and manuscript-derived Notes excerpts using public OpenCombGeo tooling.
- `card.json`, `index.html`, `reader.css`, `figure-1.png`, `citation.bib`, `integration/` and `checks/paper.aux` contain the site metadata, reader, preview and reference checks. `SHA256SUMS.txt` records the release payload hashes.

The proof is analytical and uses no software search or numerical certificate. The randomized extraction theorem is stated in the real-RAM model with exact ball and Haar-uniform rotation samples, and fixed dimension and iteration index.

## AI Usage

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
