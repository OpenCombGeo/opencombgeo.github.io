# Half-radius balls and common coordinate projections in diameter graphs of finite metric products

## Public checkout and reproduction

- [Compiled PDF](../../preprints/finite-metric-product-diameter-coordinate-projections.pdf) and [native MathML reader](../../reading/finite-metric-product-diameter-coordinate-projections/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `python3 make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- To rebuild the manuscript locally, run the two LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


Alexander Tolmachev, 28 December 2026. OpenCombGeo.

For a finite subset of positive diameter D in an additive finite metric product, assume every nonzero coordinate distance is at least δ>0 and each factor has at most q elements. Put r=floor(D/δ), s=floor(D/(2δ)). If there is no ambient closed radius-D/2 ball containing the subset, then a single common set of at most r+min(s²,max(0,2s−1)) coordinate indices separates all diameter edges. A fixed diameter pair's disagreement coordinates are included. The centerless chromatic number is at most q^r(1+s(q−1)), or q^r(1+s) for factors with strict triangle inequalities on three distinct points. The proof uses the maximal outside-tail contribution and two witnesses to force a linear-size hitting set. The centered weighted Hamming and ordinary/fractional Hamming corollaries are stated with explicit sufficient cutoffs.

Alon–Jin–Sudakov's earlier Helly and piercing results already imply bounded common projections, exponential sufficient cutoffs and eventual ordinary/fractional Hamming formulas, using the elementary cap and Kneser colorings; Bukh–Saatashvili's word-sunflower/stem and diameter-pair fiber arguments are also directly credited. The new scope is the linear common projection and consequent palettes for arbitrary separated additive finite metric factors, not first Hamming eventual formulas, first bounded Hamming projection, a universally improved numerical cutoff, or a new sunflower/Helly theorem. No general Borsuk-number assertion or exact arbitrary weighted maximum is made.

The article is analytic. The figure illustrates the two residual supports and logical implications of the proof, not an actual prescribed metric configuration or computational certificate.

- `paper.tex`, `opencombgeo-journal.sty`, `figure-1.pdf`: complete LaTeX source.
- `paper.pdf`: compiled paper.
- `figure-1.png`, `make_figure.py`: reproducible schematic.
- `index.html`, `reader.css`, `build_reader.py`: native MathML reader and source-based generator.
- `card.json`, `citation.bib`: metadata and citation.
- `integration/`, `build_integration.py`: reviewed literal card math spans and exact reader-derived Notes excerpts.

Rebuild the figure with `python3 make_figure.py` (Matplotlib). Compile the source twice with `pdflatex -interaction=nonstopmode -halt-on-error paper.tex`. For deterministic metadata use `SOURCE_DATE_EPOCH=1798416000 FORCE_SOURCE_DATE=1` (28 December 2026 UTC). Run `python3 build_reader.py` (Pandoc and lxml; uses the LaTeX auxiliary file), then `python3 build_integration.py PATH_TO_SITE_TOOLS` with the canonical OpenCombGeo tools for the reviewed MathML and Notes. Verify distributed payload contents using `SHA256SUMS.txt`. No site deployment is performed by these commands.

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
