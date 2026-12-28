# Local fractional rounding for bipartizing deletion and diameter graphs

## Public checkout and reproduction

- [Compiled PDF](../../preprints/local-fractional-bipartization-diameter-graphs.pdf) and [native MathML reader](../../reading/local-fractional-bipartization-diameter-graphs/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `python3 make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- To rebuild the manuscript locally, run the two LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


Alexander Tolmachev, 28 December 2026. OpenCombGeo.

For a finite simple graph excluding K_h as a minor (h ≥ 4), every feasible fractional vertex vector hitting all nonnull cycles of an arbitrary group labeling admits a single random transversal with simultaneous deletion marginals bounded by an absolute constant times log(h) times those coordinates. The logarithmic dependence is optimal in order on the full minor-exclusion class. The proof uses subdivision and the padded-decomposition theorem of Conroy and Filtser, adapting earlier low-diameter edge-rounding arguments to simultaneous vertexwise bounds. It also gives local cycle-length profiles and a weighted inequality in terms of vertex-disjoint nonnull cycles. The fixed-minor cardinality and fractional convergence order follows also from earlier edge-rounding and weighted-transversal methods, as explained and credited in the text. In three-dimensional Euclidean diameter graphs (always the induced subgraph at the original diameter), the worst-case deletion threshold for fractional chromatic number at most 2+ε is of order 1/ε, with an explicit lower bound ceil(1/(2ε)+1/2) for 0<ε<1. The lower bound applies to arbitrary vertex deletion using old projective quadrangulations and their established geometric realization. No optimal upper coefficient, new metric separator theorem, unrestricted Borsuk-number assertion, general Unique Games result, or sharp joint packing bound is claimed.

The article is analytic; the figure is an illustration of the subdivided metric and the exact parabola in the lower-bound calculation, not a computational certificate or an assertion of a Euclidean embedding of the graph drawn there.

- `paper.tex`, `opencombgeo-journal.sty`, `figure-1.pdf`: complete LaTeX source.
- `paper.pdf`: compiled paper.
- `figure-1.png`, `make_figure.py`: reproducible schematic and lower-bound graph.
- `index.html`, `reader.css`, `build_reader.py`: native MathML reader and source-based generator.
- `card.json`, `citation.bib`: metadata and citation.
- `integration/`, `build_integration.py`: reviewed literal card math spans and exact reader-derived Notes excerpts.

Rebuild the figure with `python3 make_figure.py` (Matplotlib and NumPy). Compile the source twice with `pdflatex -interaction=nonstopmode -halt-on-error paper.tex`. For deterministic metadata use `SOURCE_DATE_EPOCH=1798416000 FORCE_SOURCE_DATE=1` (28 December 2026 UTC). Run `python3 build_reader.py` (Pandoc and lxml; uses the LaTeX auxiliary file), then `python3 build_integration.py PATH_TO_SITE_TOOLS` with the canonical OpenCombGeo tools for the reviewed MathML and Notes. Verify distributed payload contents using `SHA256SUMS.txt`. No site deployment is performed by these commands.

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
