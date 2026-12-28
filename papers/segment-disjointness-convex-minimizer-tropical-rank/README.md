# Convex position minimizes the chromatic number of segment disjointness graphs

## Public checkout and reproduction

- [Compiled PDF](../../preprints/segment-disjointness-convex-minimizer-tropical-rank.pdf) and [native MathML reader](../../reading/segment-disjointness-convex-minimizer-tropical-rank/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `python3 make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- To rebuild the manuscript locally, run the LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


Alexander Tolmachev, 28 December 2026.

This note proves the convex-minimizer conjecture of Fabila-Monroy, Hidalgo-Toscano, Leaños and Lomelí-Haro for segment disjointness graphs on arbitrary finite planar point sets in general position. The stronger bound on the union of geometric thrackles also gives an exact extremum for geometric antithickness in the previously known convex construction range. It does not assert an extremal formula for all finite parameter pairs or a result about topological thrackles. The standard rank machinery and convex equality are explicitly credited.

- `paper.tex`, `opencombgeo-journal.sty`, `paper.pdf`: manuscript and standard publication style.
- `make_figure.py`, `figure-1.pdf`, `figure-1.png`: explanatory projection schematic and reproducible generation script.
- `build_reader.py`, `reader.css`, `index.html`, `citation.bib`: source-derived native MathML reader and citation data.
- `card.json`, `build_integration.py`, `integration/`: catalogue metadata and exact source-derived result-overview excerpts and literal formula spans.
- `checks/paper.aux`, `release-manifest.json`, `SHA256SUMS.txt`: numbering and release integrity.

Run `python3 make_figure.py` with NumPy and Matplotlib, and compile `paper.tex` twice with pdfLaTeX. The supplied figure is illustrative, not a proof certificate. No computational verification is needed for the argument. Run `python3 build_reader.py` with Pandoc and lxml; run `python3 build_integration.py PATH/TO/OpenCombGeo/tools` with the catalogue tools to reproduce the Notes sidecars. The exact release artifact used SOURCE_DATE_EPOCH=1798416000 and FORCE_SOURCE_DATE=1 for PDF timestamps.

## AI Usage

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
