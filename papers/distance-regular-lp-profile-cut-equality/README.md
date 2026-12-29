# Cut equality and Lp distortion of distance-regular graphs

## Public checkout and reproduction

- [Compiled PDF](../../preprints/distance-regular-lp-profile-cut-equality.pdf) and [native MathML reader](../../reading/distance-regular-lp-profile-cut-equality/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `python3 make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- To rebuild the manuscript locally, run the LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


Alexander Tolmachev, 29 December 2026. Part of [OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/).

The manuscript proves a sharp equality criterion for arbitrary finite scalar pair-energy comparisons, an exact Boolean cut criterion for contact with faces of the Euclidean spectral simplex of distance-regular graphs below exponent two, and an equivalent cut criterion for attainment of the spectral lower bound for distance-transitive graphs at interior exponents. The general Fourier characterization combines explicitly credited earlier subgroup-equidistribution and cyclic constructions; its projector consequence gives further metric transfer. The ordinary and twisted Grassmann, rank-metric and related incidence geometry is prior. The classical formulas and Euclidean spectral result are credited, not rediscovered. The explicit distortion formulas apply only for 1 <= p <= 2 and the specified families. No solution of Conjecture 1.6 of Cioaba et al. on the final two relations, arbitrary distance-regular graph distortion, or p > 2 distortion is asserted. The general scalar comparison result does apply to all positive exponents.

## Files and reproduction

- `paper.tex`, `opencombgeo-journal.sty`, `paper.pdf`: complete mathematical text and local style. No external data or computer search is needed for the proof.
- `make_figure.py`, `figure-1.pdf`, `figure-1.png`: reproducible illustration of the cycle of length six. The script enumerates all nontrivial cuts exactly using rational arithmetic; the figure is illustrative, not a proof dependency.
- `build_reader.py`, `reader.css`, `index.html`, `citation.bib`: native MathML reader generated from the same LaTeX source, with exact cross references and bibliography.
- `card.json`, `build_integration.py`, `integration/`: result card, exact manuscript-derived Notes excerpts and literal card math spans for the public project's canonical renderer.
- `SHA256SUMS.txt`, `release-manifest.json`: exact payload checksums and metadata.

Use a TeX Live installation with the usual `article`, `amsmath`, `amssymb`, `amsthm`, Latin Modern, geometry, microtype, graphics and hyperref packages, Python 3 with matplotlib/lxml, and Pandoc. Recreate the figure using `MPLCONFIGDIR=./mpl SOURCE_DATE_EPOCH=1798502400 python3 make_figure.py`. Compile `paper.tex` with `pdflatex -halt-on-error -interaction=nonstopmode` four times (the checked compiler used `SOURCE_DATE_EPOCH=1798502400` and `FORCE_SOURCE_DATE=1`). Then run `python3 build_reader.py`. To regenerate the Notes/card sidecars, run `python3 -B build_integration.py /path/to/canonical/site/tools`. The checked integration used the immutable 628-card public-core fixture (add-only to 629), not a public-site update. Verify archive payloads with `sha256sum -c SHA256SUMS.txt`.

## AI Usage

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
