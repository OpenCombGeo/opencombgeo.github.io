# Diameter realizations of bounded-rank incidence graphs

## Public checkout and reproduction

- [Compiled PDF](../../preprints/bounded-rank-incidence-diameter-dimensions.pdf) and [native MathML reader](../../reading/bounded-rank-incidence-diameter-dimensions/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](code/make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `MPLCONFIGDIR=/tmp/ocg-mpl python3 code/make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- To rebuild the manuscript locally, run the two LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


Alexander Tolmachev, 28 December 2026. OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry.

This note proves the exact universal dimension 2k for bipartite incidence graphs of right rank at most k≥2 with an exceptional universal right hub, and the exact universal ambient dimension 2k+1 for the unanchored class on a prescribed sphere of radius 1/√2. The same 2k+1 upper bound holds at every prescribed containing-sphere radius R>1/2, but the lower bound is only 2k at other radii. Without a hub or prescribed sphere, the universal dimension is between 2k−1 and 2k. Both constructions permit arbitrarily small clusters. The threshold-one convention handles edgeless graphs; with an edge every realization is a diameter graph. This is not a general Borsuk-number assertion, a result for general degeneracy, or an exact dimension claim in the remaining cases. Classical polynomial representations, interpolation, normalization, parabola lifting and neighborly-polytope methods are credited.

## Files and reproduction

- `paper.tex`, `opencombgeo-journal.sty`, and `figures/interpolation-incidence.pdf`: complete TeX source and illustration used in the PDF.
- `paper.pdf`: manuscript compiled from the source with pdflatex.
- `code/make_figure.py`: deterministic drawing illustrating the anchored incidence relation and the sign of a Hermite error for two nodes. It is schematic, not an actual Euclidean realization or proof certificate. Requires Python, NumPy and Matplotlib. From this directory use `MPLCONFIGDIR=/tmp/ocg-mpl python3 code/make_figure.py` to regenerate the PDF illustration and `figure-1.png`.
- Compile from the archive directory with `pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode paper.tex` until cross-references stabilize (three passes from a fresh extraction), using the included journal style and standard packages (geometry, fontenc, lmodern, amsmath, amssymb, amsthm, microtype, graphicx, xcolor, hyperref). For a reproducible PDF timestamp, set `SOURCE_DATE_EPOCH=1798416000` and `FORCE_SOURCE_DATE=1`. Missing TeX installation components must be installed locally; the included files do not bundle a TeX distribution.
- `card.json`, `index.html`, `reader.css`, `figure-1.png`, and `citation.bib`: site card, native MathML reader, stylesheet, illustration preview and bibliography record. The generator `build_reader.py` uses the exact TeX source, card, stylesheet and the `paper.aux` from the final compile; requires Pandoc and Python lxml. Run `python3 build_reader.py`.
- `integration/note_public_excerpts.json` contains exact reader-derived mathematical excerpts and history labels. `integration/card_math_spans.json` has literal reviewed card span offsets and hashes. The generator `build_integration.py` takes the public OpenCombGeo site repository's `tools` directory (containing `math_markup.py` and `collect_note_public_excerpts.py`): `python3 build_integration.py /path/to/public/site/tools`. Merge entries for the exact slug into the existing canonical registries, rather than replacing those registries wholesale. The reader's two shared math assets already exist in the public site.
- `SHA256SUMS.txt` hashes the payload; `release-manifest.json` records exact payload checksums and paths. Verify with `sha256sum -c SHA256SUMS.txt` after extraction.

All mathematics is proved in the manuscript. No computation is needed for the result, and no verification claim about humans or Lean is made.

## AI Usage

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
