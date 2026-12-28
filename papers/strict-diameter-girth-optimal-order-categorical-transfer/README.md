# Joint vertex-order bounds for high-girth diameter graphs and categorical-power transfer

## Public checkout and reproduction

- [Compiled PDF](../../preprints/strict-diameter-girth-optimal-order-categorical-transfer.pdf) and [native MathML reader](../../reading/strict-diameter-girth-optimal-order-categorical-transfer/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](code/make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `MPLCONFIGDIR=/tmp/ocg-mpl python3 code/make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- To rebuild the manuscript locally, run the two LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


Alexander Tolmachev, 28 December 2026. OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry.

This note constructs strict diameter graphs of girth at least g and inverse independence ratio at least Q, for all sufficiently large real Q and integers g≥3, on a Euclidean sphere of radius 1/√2, of diameter one, with ambient dimension O(g(log Q)^2) and at most Q^(Cg) vertices. The logarithmic order is optimal by the elementary Moore lower bound. It also proves induced categorical-power transfer for any fixed connected finite simple vertex- and arc-transitive graph with an edge, preserving ordinary chromatic number and approximating the original fractional chromatic number from below at a power linear in girth. Every diametral pair is retained. The earlier public OpenCombGeo result on spherical orthogonality graphs already implies strict full-girth diameter witnesses with fixed dimension and unbounded vertex order. This note claims neither the first such existence result nor an optimal dimension, a new unrestricted Borsuk lower coefficient, or a new general graph container method. The simultaneous cardinality estimate and prescribed-base categorical transfer are the contributions. Classical diagonal-copy, conditional fingerprint, modular intersection, square lift and Moore methods are credited.

## Files and reproduction

- `paper.tex`, `opencombgeo-journal.sty`, and `figures/categorical-transfer.pdf`: complete LaTeX source and illustration used in the PDF.
- `paper.pdf`: manuscript compiled from the source with pdflatex.
- `code/make_figure.py`: deterministic drawing of the categorical square of a triangle and an induced subgraph. It illustrates the edge and deletion convention, not a proof certificate or a high-girth witness. Requires Python and Matplotlib. From this directory use `MPLCONFIGDIR=/tmp/ocg-mpl python3 code/make_figure.py` to regenerate the illustration and `figure-1.png`.
- Compile from the archive directory with `pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode paper.tex` until cross-references stabilize (three passes from a fresh extraction), using the included journal style and standard packages (geometry, fontenc, lmodern, amsmath, amssymb, amsthm, microtype, graphicx, xcolor, hyperref). For a reproducible PDF timestamp, set `SOURCE_DATE_EPOCH=1798416000` and `FORCE_SOURCE_DATE=1`. The archive does not bundle a TeX distribution.
- `card.json`, `index.html`, `reader.css`, `figure-1.png`, and `citation.bib`: site card, native MathML reader, stylesheet, illustration preview and bibliography record. The generator `build_reader.py` uses the exact TeX source, card, stylesheet and `paper.aux` from the final compile; requires Pandoc and Python lxml. Run `python3 build_reader.py`.
- `integration/note_public_excerpts.json` contains exact reader-derived mathematical excerpts and history labels. `integration/card_math_spans.json` contains literal reviewed card span offsets and hashes. The generator `build_integration.py` takes the public OpenCombGeo repository's `tools` directory (containing `math_markup.py` and `collect_note_public_excerpts.py`): `python3 build_integration.py /path/to/public/site/tools`. Merge entries for the exact slug into the existing canonical registries, rather than replacing those registries wholesale. Shared math assets already exist in the public site.
- `SHA256SUMS.txt` hashes the payload; `release-manifest.json` records exact payload checksums and paths. Verify with `sha256sum -c SHA256SUMS.txt` after extraction.

All mathematics is proved in the manuscript. The random sampling is existential, not a numerical search or finite certificate.

## AI Usage

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
