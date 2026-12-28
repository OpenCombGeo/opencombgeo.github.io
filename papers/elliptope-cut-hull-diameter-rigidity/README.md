# Diameters of elliptopes and cut hulls: rigidity and sharp inflation

## Public checkout and reproduction

- [Compiled PDF](../../preprints/elliptope-cut-hull-diameter-rigidity.pdf) and [native MathML reader](../../reading/elliptope-cut-hull-diameter-rigidity/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](code/make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `MPLCONFIGDIR=/tmp/ocg-mpl python3 code/make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- To rebuild the manuscript locally, run the two LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


Alexander Tolmachev, 28 December 2026. OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry.

For real positive semidefinite matrices with positive diagonal w, the full squared Frobenius diameter is 2(W²−ρ²), where W is the sum and ρ is the minimum signed discrepancy of the diagonal entries. Every diameter pair consists of rank-one cut matrices and a uniform bound controls the distance to a cut pair in terms of the squared diameter deficit. For edge projections, equality of elliptope and cut-hull diameters for every positive edge weighting holds precisely for graphs with no odd simple cycle of length at least five. Equality also holds for complete multipartite graphs with product weights. In these exact cases all projected diameter endpoints are cuts, so ordinary and fractional strict diameter covers reduce to finite Cayley graph colorings. The universal squared diameter ratio is exactly the maximum of π(1−cos θ)²/(4θ) over 0≤θ≤π, approximately 1.05819447, even for unweighted graphs. No finite attainment, unrestricted Borsuk number, universal algorithm or novel linear MAX CUT relaxation is asserted. The classical cut diameter calculation is credited to Poljak and Tuza as recorded by Deza and Laurent; the block classification, odd-cycle LP, hyperplane rounding and Gaussian discretization are established methods.

## Files and reproduction

- `paper.tex`, `opencombgeo-journal.sty`, and `figures/elliptope-gap.pdf`: complete LaTeX source, journal style and illustration.
- `paper.pdf`: final compiled manuscript.
- `code/make_figure.py`: deterministic drawing of the scalar function determining the sharp squared inflation and the five-cycle Gram vectors. Requires Python, NumPy, SciPy and Matplotlib. From this directory use `MPLCONFIGDIR=/tmp/ocg-mpl python3 code/make_figure.py` to regenerate the PDF illustration and `figure-1.png`. The approximate angle and constant are only for visualization; proofs are analytic.
- Compile from the archive directory with `pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode paper.tex` until cross-references stabilize (three passes from a fresh extraction). The journal style uses standard packages (geometry, fontenc, lmodern, amsmath, amssymb, amsthm, microtype, graphicx, xcolor, hyperref). For a reproducible PDF timestamp, set `SOURCE_DATE_EPOCH=1798416000` and `FORCE_SOURCE_DATE=1`. The archive does not bundle a TeX distribution.
- `card.json`, `index.html`, `reader.css`, `figure-1.png`, and `citation.bib`: site card, native MathML reader, stylesheet, figure preview and bibliography record. The generator `build_reader.py` uses the exact TeX source, card, stylesheet and `paper.aux` from final compile; it requires Pandoc and Python lxml. Run `python3 build_reader.py`.
- `integration/note_public_excerpts.json` contains exact reader-derived mathematical excerpts and history labels. `integration/card_math_spans.json` records the literal reviewed card span offsets and hashes. The generator `build_integration.py` takes the public OpenCombGeo site repository's `tools` directory (containing `math_markup.py` and `collect_note_public_excerpts.py`): `python3 build_integration.py /path/to/public/site/tools`. Merge entries for the exact slug into the existing canonical registries, rather than replacing those registries wholesale. Shared math assets already exist in the public site.
- `SHA256SUMS.txt` hashes the payload; `release-manifest.json` gives exact payload checksums and installation paths. Verify with `sha256sum -c SHA256SUMS.txt` after extraction.

All mathematical results are proved analytically in the manuscript. No computation is required for the theorem.

## AI Usage

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
