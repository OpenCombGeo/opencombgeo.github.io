# Diameter dimensions and positive support ranks of degenerate graphs

## Public checkout and reproduction

- [Compiled PDF](../../preprints/degenerate-graphs-exact-diameter-dimensions.pdf) and [native MathML reader](../../reading/degenerate-graphs-exact-diameter-dimensions/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](code/make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `MPLCONFIGDIR=/tmp/ocg-mpl python3 code/make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- To rebuild the manuscript locally, run the two LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


Alexander Tolmachev, 28 December 2026. OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry.

A finite graph of degeneracy at most k admits a symmetric completion of arbitrary real edge prescriptions, positive at every other entry, with rank at most 4k+2 and both inertia indices at most 2k+1. If q-colorable and with an edge, it admits an injective Euclidean diameter realization on the sphere of radius 1/√2 in dimension q(2k+1). For a bipartite ordering with positive predecessor budgets a and b on the two sides, ordinary nonnegative support rank and spherical diameter dimension are at most 2(a+b)+2, and rational coordinates suffice in dimension 2(a+b)+6. The explicit worst-case lower examples force rank and spherical dimension at least 2max(a,b)+min(a,b)+1 and ordinary dimension at least two less. All four worst-case dimensions/rank have the sharp leading order 2max(a,b) when the smaller budget is asymptotically negligible. The rank is ordinary real rank of a +/0 pattern, not nonnegative factorization rank; both parts can have unbounded total degrees. No balanced exact leading coefficient, general Borsuk-number assertion or novelty for generic rank parameters, signed orthogonality or the basic polynomial/convexity techniques is claimed.

## Files and reproduction

- `paper.tex`, `opencombgeo-journal.sty`, and `figures/ordered-interpolation.pdf`: complete LaTeX source, journal style and illustration.
- `paper.pdf`: final compiled manuscript.
- `code/make_figure.py`: deterministic drawing illustrating the positive polynomial interpolation term and part of the hub/witness/tester construction. It is schematic, not an actual Euclidean realization or proof certificate. Requires Python, NumPy and Matplotlib. From this directory use `MPLCONFIGDIR=/tmp/ocg-mpl python3 code/make_figure.py` to regenerate the PDF illustration and `figure-1.png`.
- Compile from the archive directory with `pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode paper.tex` until cross-references stabilize (three passes from a fresh extraction). The journal style uses standard packages (geometry, fontenc, lmodern, amsmath, amssymb, amsthm, microtype, graphicx, xcolor, hyperref). For a reproducible PDF timestamp, set `SOURCE_DATE_EPOCH=1798416000` and `FORCE_SOURCE_DATE=1`. The archive does not bundle a TeX distribution.
- `card.json`, `index.html`, `reader.css`, `figure-1.png`, and `citation.bib`: site card, native MathML reader, stylesheet, illustration preview and bibliography record. The generator `build_reader.py` uses the exact TeX source, card, stylesheet and `paper.aux` from the final compile; requires Pandoc and Python lxml. Run `python3 build_reader.py`.
- `integration/note_public_excerpts.json` contains exact reader-derived mathematical excerpts and history labels. `integration/card_math_spans.json` records the literal reviewed card span offsets and hashes. The generator `build_integration.py` takes the public OpenCombGeo site repository's `tools` directory (containing `math_markup.py` and `collect_note_public_excerpts.py`): `python3 build_integration.py /path/to/public/site/tools`. Merge entries for the exact slug into the existing canonical registries, rather than replacing those registries wholesale. The reader's two shared math assets already exist in the public site.
- `SHA256SUMS.txt` hashes the payload; `release-manifest.json` gives exact payload checksums and installation paths. Verify with `sha256sum -c SHA256SUMS.txt` after extraction.

All mathematical results are proved analytically in the manuscript. No computation is required for the theorem.

## AI Usage

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
