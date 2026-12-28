# Diameter graphs on spheres of prescribed radius: density, circle rigidity and the linear term

## Public checkout and reproduction

- [Compiled PDF](../../preprints/spherical-diameter-fixed-radius-density-and-linear-phase.pdf) and [native MathML reader](../../reading/spherical-diameter-fixed-radius-density-and-linear-phase/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `python3 make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- To rebuild the manuscript locally, run the two LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


Alexander Tolmachev, 28 December 2026. OpenCombGeo.

For n distinct points of exact diameter one on a prescribed Euclidean sphere of radius R, the leading maximal diameter-edge count is the balanced Turán count t_m(n) up to o(n²). The exact multipartite feasibility parameter has three dimension budgets according as τ=R²−1/2 is negative, zero or positive. For m≥2 in the corresponding dimension-saturated regimes every sufficiently large extremal set lies on m circles in mutually orthogonal directions, with all cross-circle distances one; the cutoff depends only on m. For m≥2 in the negative-inner-product regime d=3m−1 and (m−1)/(2m)<R²<1/2, the exact linear correction is (L/m)n with bounded remainder for fixed m,R, where L=min(m−1,ceil(1/(1−2R²)−m)−1). Its thresholds are strict. A weighted Gram parameterization of the displaced centers and the concyclic diameter count control the linear term. Exact radius-limited and ancillary nonnegative cases are included.

The classical Lenz construction, graph stability and replacement strategy, simplex/circle geometry and unconstrained counts are explicitly credited, in particular Swanepoel (2009), the Erdős–Stone–Simonovits theorems, Rankin and Kupavskii. The orthogonality-radius even-dimensional count and the nonnegative parity maximization are old combinatorial formulas. The new scope is the fixed-radius budgets, exact saturation with displaced centers, and negative-regime linear staircase. No sharp sparse-regime estimate, unrestricted-radius count, Borsuk-conjecture conclusion, general extra-dimension rigidity or closed form for the bounded negative-regime remainder is claimed.

The article is analytic. The reproducible figure depicts the exact staircase for m=4; it is not a computational certificate.

- `paper.tex`, `opencombgeo-journal.sty`, `figure-1.pdf`: complete LaTeX source.
- `paper.pdf`: compiled paper.
- `figure-1.png`, `make_figure.py`: reproducible figure.
- `index.html`, `reader.css`, `build_reader.py`: native MathML reader and source-based generator.
- `card.json`, `citation.bib`: metadata and citation.
- `integration/`, `build_integration.py`: literal reviewed card math spans and exact reader-derived Notes excerpts.

Rebuild the figure with `python3 make_figure.py` (Matplotlib). Compile the source twice using `pdflatex -interaction=nonstopmode -halt-on-error paper.tex`. For deterministic metadata use `SOURCE_DATE_EPOCH=1798416000 FORCE_SOURCE_DATE=1` (28 December 2026 UTC). Run `python3 build_reader.py` (Pandoc and lxml; uses the LaTeX auxiliary file), then `python3 build_integration.py PATH_TO_SITE_TOOLS` with the canonical OpenCombGeo tools. Verify distributed payload contents using `SHA256SUMS.txt`. No site deployment is performed by these commands.

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
