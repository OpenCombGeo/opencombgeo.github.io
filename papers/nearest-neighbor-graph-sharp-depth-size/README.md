# The sharp depth-size exponent for nearest-neighbor graphs

## Public checkout and reproduction

- [Compiled PDF](../../preprints/nearest-neighbor-graph-sharp-depth-size.pdf) and [native MathML reader](../../reading/nearest-neighbor-graph-sharp-depth-size/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `python3 make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- To rebuild the manuscript locally, run the LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


Alexander Tolmachev, 28 December 2026.

The ordinary nearest-neighbor graph is taken with the maximum-fixed-index tie convention of Eppstein, Paterson and Yao (1997). For each fixed dimension d≥2, every depth-D component has at most C_d(D+1)^{2d+1} vertices. The old matching construction gives the sharp asymptotic order and closes their Section 9 exponent gap for d≥3; the planar order was already known. The corollary gives the least connected n-vertex graph diameter up to dimension-dependent multiplicative constants. Neither a finite exact extremum, a strict-nearest lower construction, independent arbitrary ties nor a higher-neighbor graph theorem is claimed.

The paper credits the older radial scale, lexicographic state, near-right-angle, planar special-annulus and geometric-series arguments, as well as Rankin's nonpositive-vector bound and Kuperberg's orthogonal-block and polar structure. Its proof combines cluster processing at arbitrary separation with a quantitative polar tube and two-scale packing. All mathematical arguments are analytic; the schematic is not an example of a realized graph or a computational certificate.

## Contents and reproduction

- `paper.tex`, `opencombgeo-journal.sty`, `figure-1.pdf`: complete LaTeX source.
- `paper.pdf`: compiled manuscript.
- `make_figure.py`: reproduces the schematic PDF and PNG in Python 3 with NumPy and Matplotlib.
- `build_reader.py`, `reader.css`, `index.html`: generate and contain the native MathML reader.
- `card.json`, `citation.bib`, `integration/`: public result card, citation, and source-exact card and Notes sidecars. `build_integration.py` reproduces the sidecars with the public site's actual tools directory.
- `SHA256SUMS.txt` and `release-manifest.json`: exact payload integrity records.

Run `python make_figure.py`, then `pdflatex -halt-on-error paper.tex` twice, then `python build_reader.py` (requires Pandoc and lxml; keep the generated `paper.aux`). For deterministic timestamps, set `SOURCE_DATE_EPOCH=1798416000 FORCE_SOURCE_DATE=1` and use the same TeX and Python/font installations. For the site sidecars, run `python build_integration.py /path/to/public/site/tools` against the actual public renderer. No computational proof program is required.

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
