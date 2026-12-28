# Circle intersections and branching in terminal-free planar Steiner disks

## Public checkout and reproduction

- [Compiled PDF](../../preprints/steiner-terminal-free-disk-staircase.pdf) and [native MathML reader](../../reading/steiner-terminal-free-disk-staircase/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `python3 make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- To rebuild the manuscript locally, run the LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


Alexander Tolmachev, 28 December 2026.

This note determines the exact eventual circle-intersection staircase and sharp double-logarithmic order of the number of branching points in terminal-free planar disks for connected Euclidean Steiner trees of finite total length with compact terminal sets. The lower witnesses use finite terminal sets on the unit circle. It does not determine the numerical half-radius maxima, the full finite-radius phase diagram, the best branching coefficient, other dimensions or other norms. Teplitskaya's updated problem list of 21 December 2026 reports computer-assisted proposed half-radius maxima of six circle intersections and two branching points in the open disk, with draft proofs awaiting independent verification; this note does not verify those proposals. The regular-polygon path, earlier qualitative infinite-tree construction, four-arm geometry and classical topology and exchange tools are explicitly credited.

- `paper.tex`, `opencombgeo-journal.sty`, `paper.pdf`: manuscript and standard publication style.
- `make_figure.py`, `figure-1.pdf`, `figure-1.png`: explanatory figure and reproducible generation script.
- `build_reader.py`, `reader.css`, `index.html`, `citation.bib`: source-derived native MathML reader and citation data.
- `card.json`, `build_integration.py`, `integration/`: catalogue metadata and exact source-derived result-overview excerpts and literal formula spans.
- `checks/paper.aux`, `release-manifest.json`, `SHA256SUMS.txt`: numbering and release integrity.

Run `python3 make_figure.py` with NumPy and Matplotlib, and compile `paper.tex` twice with pdfLaTeX. The figure is illustrative; the proof uses no computational certificate. Run `python3 build_reader.py` with Pandoc and lxml; run `python3 build_integration.py PATH/TO/OpenCombGeo/tools` with the catalogue tools to reproduce the Notes sidecars. The exact release artifact used SOURCE_DATE_EPOCH=1798416000 and FORCE_SOURCE_DATE=1 for PDF timestamps.

## AI Usage

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
