# Borsuk numbers of finite-metric injective hulls

## Public checkout and reproduction

- [Compiled PDF](../../preprints/tight-span-borsuk-maximal-independent-sets.pdf) and [native MathML reader](../../reading/tight-span-borsuk-maximal-independent-sets/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `python3 make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- To rebuild the manuscript locally, run the two LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


OpenCombGeo research note, dated 28 December 2026.

The paper gives an exact formula for the ambient ordinary, finite and fractional Borsuk numbers and equilateral number of the tight span of every finite metric space with at least two points. The formula maximizes a maximal-independent-set count of its active graphs on the nonzero coordinates. A compact local orthant cover and matching sign witnesses yield the sharp Moon–Moser terminal-count bound. Classical injective-hull theory, the active-graph encoding, the maximal-independent-set extremum, the graph metric constructions and the public half-diameter center predecessor are explicitly credited. No claim concerns arbitrary infinite-input hulls or the carrier's own diameter in place of its ambient invariant.

## Files and reproduction

- `paper.tex` and `opencombgeo-journal.sty`: full LaTeX source.
- `paper.pdf`: compiled manuscript.
- `make_figure.py`: mathematical illustration of a triangle and an edge, and their six maximal-independent-set sign vectors; `figure-1.pdf` and `figure-1.png` are its paper and web renderings.
- `index.html`, `reader.css`, `build_reader.py`, `citation.bib`: native-MathML reader, style, build script and citation.
- `card.json` and `integration/`: card metadata, exact reader-derived Notes excerpts and literal card math spans.
- `release-manifest.json` and `SHA256SUMS.txt`: payload inventory and integrity checks.

Run `python make_figure.py` with Python 3 and Matplotlib to recreate the illustration. It is not a computational certificate; the full proof is in the text. With a normal LaTeX installation containing the packages loaded by the style, compile twice with `pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode paper.tex`. For deterministic metadata use `SOURCE_DATE_EPOCH=1798416000 FORCE_SOURCE_DATE=1`. Rebuild the reader after compilation by running `python build_reader.py`, which requires Pandoc, Python and lxml. To regenerate the exact Notes excerpts and card math spans run `python build_integration.py /path/to/OpenCombGeo/tools` against the current public renderer's tool directory. The supplied checksums cover the frozen payload, not subsequent local auxiliary files.

## AI Usage

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
