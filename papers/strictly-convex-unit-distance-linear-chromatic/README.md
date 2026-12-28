# A linear chromatic lower bound for strictly convex normed spaces

## Public checkout and reproduction

- [Compiled PDF](../../preprints/strictly-convex-unit-distance-linear-chromatic.pdf) and [native MathML reader](../../reading/strictly-convex-unit-distance-linear-chromatic/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `python3 make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- To rebuild the manuscript locally, run the LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


Alexander Tolmachev, 28 December 2026.

Part of [OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/).

The note proves a local-normal-rank lower bound for the ordinary unit-distance chromatic number and, in dimensions at least five, a linear lower bound of dimension plus one for every strictly convex norm, including nonsmooth norms. Arbitrary colorings are allowed. The general arbitrary-norm problem and exact typical chromatic number are not settled. The earlier palette and common-neighbor methods of Cherkashin–Voronov and Didin–Voronov and the earlier local Brouwer argument are explicitly credited. The new proof is analytic; no numerical certificate or external solver is needed.

## Contents and reproduction

- `paper.tex`, `opencombgeo-journal.sty`, `figure-1.pdf`: standalone LaTeX source.
- `paper.pdf`: compiled paper.
- `index.html`, `reader.css`, `figure-1.png`: native MathML reader.
- `make_figure.py`: reproducible schematic (Python, NumPy, Matplotlib), not a computational proof.
- `card.json`, `citation.bib`, `build_reader.py`, `build_integration.py`, `integration/`: card and reader integration, including exact source excerpts and math spans.
- `SHA256SUMS.txt`: SHA-256 integrity manifest.

Run `python3 make_figure.py` to regenerate the schematic. With a standard TeX Live installation, compile `pdflatex -halt-on-error -interaction=nonstopmode paper.tex` twice. PDF creation metadata can be fixed reproducibly by setting `SOURCE_DATE_EPOCH=1798416000` and `FORCE_SOURCE_DATE=1`. Run `python3 build_reader.py` after compilation (requires Pandoc and lxml; a fresh `paper.aux` is required). The reader uses native MathML. For website integration, run `python3 build_integration.py /path/to/collection/tools` using the matching public collection renderer; this generates the reviewed exact-source excerpt and card-span sidecars only in the article folder. No commands in this archive publish or modify the public collection. Verify archive members with `sha256sum -c SHA256SUMS.txt`.

## AI Usage

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
