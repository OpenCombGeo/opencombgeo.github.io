# Exact diameter partitions and illumination of odd-frequency moment orbitopes

## Public checkout and reproduction

- [Compiled PDF](../../preprints/odd-frequency-orbitope-exact-profiles.pdf) and [native MathML reader](../../reading/odd-frequency-orbitope-exact-profiles/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `python3 make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- To rebuild the manuscript locally, run the two LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


OpenCombGeo research note, dated 28 December 2026.

The paper proves a local two-point norm identity in the gauge of an odd-frequency moment circle's convex hull, exact strict multiple and fractional covers and illumination under the saturated-chain condition, and the full diameter/radius cost profile for the generating circle. The noncritical cost profile is not claimed for its convex hull or for general bounded sets. The hypotheses, old frequency construction, edge theorem, classical approximation inequality and compact-cover transfer are credited in the text.

## Files and reproduction

- `paper.tex` and `opencombgeo-journal.sty`: complete LaTeX source.
- `paper.pdf`: compiled manuscript.
- `make_figure.py`: reproducible mathematical illustration; `figure-1.pdf` is the included PDF and `figure-1.png` is the web version.
- `index.html`, `reader.css`, `build_reader.py`, `citation.bib`: standalone native-MathML reader, its build program, style and citation.
- `card.json` and `integration/`: exact metadata and source-derived public Notes excerpts/card math spans.
- `release-manifest.json` and `SHA256SUMS.txt`: integrity and integration inventory.

A standard Python 3 environment with NumPy and Matplotlib recreates the illustration using `python make_figure.py`. With a normal LaTeX installation containing the packages loaded by the style, compile twice with `pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode paper.tex`. For deterministic metadata use `SOURCE_DATE_EPOCH=1798416000 FORCE_SOURCE_DATE=1`. Rebuild the reader after compilation by running `python build_reader.py`; this requires Pandoc, Python and lxml. To recreate the Notes excerpts and literal card math spans, run `python build_integration.py /path/to/OpenCombGeo/tools` with the current public renderer's tool directory. The supplied checksums cover the frozen payload, not subsequent locally generated auxiliary files. All arguments are explicit in the paper, and the illustration is not a computational certificate.

## AI Usage

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
