# Sorting-network addressings of Johnson graphs and the Boolean lattice

## Public checkout and reproduction

- [Compiled PDF](../../preprints/johnson-addressing-sorting-networks.pdf) and [native MathML reader](../../reading/johnson-addressing-sorting-networks/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `python3 make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- To rebuild the manuscript locally, run the LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


Alexander Tolmachev, 28 December 2026.

The paper proves a uniform improved upper bound for ordinary Johnson graph addressings, an exact comparator trace identity and the asymptotically sharp order for a simultaneous nonmetric ternary conflict representation on all subsets. The old comparator contraction, sorting and sparse-selection architecture and maximal-independent-set biclique-cover lower bound are credited. No sharp lower bound for a single general Johnson layer, exact general Johnson addressing number, new sorting-network complexity theorem, or novel generic biclique lower bound is claimed.

- `paper.tex`, `opencombgeo-journal.sty`, `paper.pdf`: the manuscript and standard publication style.
- `make_figure.py`, `figure-1.pdf`, `figure-1.png`: illustrative comparison trace figure and generation script.
- `build_reader.py`, `reader.css`, `index.html`, `citation.bib`: source-derived native MathML reader and citation data.
- `card.json`, `build_integration.py`, `integration/`: catalogue metadata, exact source-derived result-overview excerpts and literal formula spans.
- `checks/paper.aux`, `release-manifest.json`, `SHA256SUMS.txt`: numbering and release integrity.

Run `python3 make_figure.py` with Matplotlib and compile `paper.tex` twice with pdfLaTeX. Set SOURCE_DATE_EPOCH=1798416000 and FORCE_SOURCE_DATE=1 for the frozen PDF timestamps, including the figure. The mathematical proof is analytical and includes an explicit Batcher comparator schedule; the figure is illustrative, and no computational certificate or solver is required. Run `python3 build_reader.py` with Pandoc and lxml; run `python3 build_integration.py PATH/TO/OpenCombGeo/tools` with the catalogue tools to reproduce the Notes sidecars.

## AI Usage

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
