# Recognition and exact graph metrics of quadratic unit graphs over number fields

## Public checkout and reproduction

- [Compiled PDF](../../preprints/number-field-unit-graph-recognition.pdf) and [native MathML reader](../../reading/number-field-unit-graph-recognition/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `python3 make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- To rebuild the manuscript locally, run the LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


Alexander Tolmachev, 28 December 2026.

This archive proves two related results for quadratic unit graphs over number fields. In rank at least two, if a unit vector has anisotropic orthogonal complement, a nontrivial component determines the field and the form up to semilinear isometry. The condition itself is graph-intrinsic. In rank at least five, with at least one positive-definite real place and no negative-definite real place, the full graph is connected and its shortest-path metric is exact in terms of all definite real embeddings, with an additional two-step obstruction at signature (1,n−1) real places.

The rational positive-definite component theorem and rational rank-five metric are established prior results. The same-field split-binary semilinearity theorems, the unique integer-ray method, and the single-real-place indefinite interval obstruction and negative-remainder construction are also prior. See the precise references in the manuscript. This note does not claim an arbitrary one-way Beckman–Quarles theorem, a classification of arbitrary indefinite forms, or the rank-four mixed-place metric.

## Contents and reproduction

- `paper.tex`, `opencombgeo-journal.sty`, and `paper.pdf`: the manuscript source, style, and rendered article.
- `make_figure.py`, `figure-1.pdf`, and `figure-1.png`: reproducible explanatory diagram (no numerical experiments are needed for the proofs).
- `index.html`, `reader.css`, `citation.bib`, and `build_reader.py`: the native-MathML reading page and bibliographic record.
- `card.json`, `build_integration.py`, and the two `integration/` JSON files: the metadata and exact source-derived excerpt/card spans, prepared for the OpenCombGeo site renderer.
- `release-manifest.json` and `SHA256SUMS.txt`: payload inventory and integrity checks.

With Python 3 and Matplotlib installed, run `python3 make_figure.py`. Compile the manuscript with a standard LaTeX installation by running `pdflatex -halt-on-error -interaction=nonstopmode paper.tex` twice, from the archive directory. Set `SOURCE_DATE_EPOCH=1798416000` and `FORCE_SOURCE_DATE=1` for timestamp-controlled builds. To regenerate the reader and BibTeX metadata, install Pandoc and lxml, then run `python3 build_reader.py`. With the public OpenCombGeo renderer's tools directory available, run `python3 build_integration.py /path/to/tools` to regenerate the two integration files. The checksum manifest can be checked with `sha256sum -c SHA256SUMS.txt` before rebuilding. PDF binary equality across different TeX distributions or font versions is not guaranteed.

## AI Usage

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
