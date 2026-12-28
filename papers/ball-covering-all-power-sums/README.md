# The radius power sums of ball coverings

## Public checkout and reproduction

- [Compiled PDF](../../preprints/ball-covering-all-power-sums.pdf) and [native MathML reader](../../reading/ball-covering-all-power-sums/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `python3 make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- To rebuild the manuscript locally, run the LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


Alexander Tolmachev, 28 December 2026.

This note proves Glazyrin's conjectured ordinary ball power-sum formula, including the previously missing intermediate exponents in dimensions at least five. It does not claim a new upper construction, a multiple-cover extension, or the conjecture for all convex bodies. The old hyperbolic viewpoint setup and the existing multiple-cover interval are explicitly cited.

## Contents and reproduction

- `paper.tex`, `opencombgeo-journal.sty`, `figure-1.pdf`: the complete LaTeX source.
- `paper.pdf`: the compiled PDF.
- `make_figure.py`: reproduces the schematic figure in the paper and the reader (`figure-1.png`), using Python 3, NumPy and Matplotlib. The figure is illustrative; no statement depends on numerically verified data or computation.
- `build_reader.py`, `reader.css`, `index.html`: generate and contain the native MathML manuscript reader. The script requires Pandoc and lxml; run it after a two-pass LaTeX build, keeping `paper.aux` available.
- `card.json`, `citation.bib`, `integration/`: the result card, citation, and source-exact public Notes excerpts/card formula spans. `build_integration.py` reproduces the sidecars when supplied the public site's tools directory.
- `SHA256SUMS.txt` and `release-manifest.json`: exact payload integrity records.

Run `python make_figure.py`, then `pdflatex -halt-on-error paper.tex` twice, then `python build_reader.py`. For deterministic timestamps use `SOURCE_DATE_EPOCH=1798416000 FORCE_SOURCE_DATE=1` with the same TeX installation. For site integration, run `python build_integration.py /path/to/public/site/tools` with the actual current public renderer. A certificate program is not required: the proof uses the explicit Lorentz change of observer, the second derivative trace on a minimizing face, and an area inequality, all proved in the manuscript.

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
