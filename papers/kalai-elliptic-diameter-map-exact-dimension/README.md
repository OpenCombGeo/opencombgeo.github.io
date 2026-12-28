# The exact Euclidean dimension of diameter maps of elliptic spaces

## Public checkout and reproduction

- [Compiled PDF](../../preprints/kalai-elliptic-diameter-map-exact-dimension.pdf) and [native MathML reader](../../reading/kalai-elliptic-diameter-map-exact-dimension/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `python3 make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- To rebuild the manuscript locally, run the LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


Alexander Tolmachev, 28 December 2026. OpenCombGeo.

Theorem 1 determines the least Euclidean target dimension of a continuous map from the projective space E_n (lines in R^n) preserving all diameter pairs of its nonconstant image. The exact value is n(n+1)/2−1, attained by the classical rank-one projector map. This answers Problem 2.7 in Kalai's 2015 survey. Theorem 2 determines the intrinsic spherical radius for a minimum-dimensional spherical image. The result does not assume injectivity or the reverse diameter condition and does not classify minimum-dimensional images. The classical projector map, the Borsuk–Ulam theorem, Schneider's estimate on normal-cone strata, and the older equiangular-line obstruction to monotone distance transforms are credited.

## Reproduction

The proofs are analytic. There is no computational certificate or numerical inference. The figure is an orthographic illustration of the restriction of the classical projector image for n=3 to the three-dimensional linear span of the orthogonal restriction and the distinguished point. The radius and center are the exact values from the classical model.

The source is `paper.tex` with `opencombgeo-journal.sty`. This archive includes the compiled PDF, figure PDF and PNG, native MathML reader (`index.html`, `reader.css`), metadata (`card.json`), citation (`citation.bib`) and integration sidecars. To reproduce using Python 3, NumPy, Matplotlib, lxml, Pandoc and a standard LaTeX installation:

    export SOURCE_DATE_EPOCH=1798416000 FORCE_SOURCE_DATE=1
    python3 make_figure.py
    pdflatex -interaction=nonstopmode -halt-on-error paper.tex
    pdflatex -interaction=nonstopmode -halt-on-error paper.tex
    python3 build_reader.py
    python3 build_integration.py /path/to/current/public/tools

The last step uses the current public renderer's math parser and Notes excerpt helper; it only writes local sidecar files. All formulas in the native reader come directly from the same LaTeX source. `SHA256SUMS.txt` and `release-manifest.json` specify the frozen payload integrity and category metadata. Publication is separate from these local commands.

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
