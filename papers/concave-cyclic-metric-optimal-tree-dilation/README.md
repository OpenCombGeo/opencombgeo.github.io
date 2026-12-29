# Tree dilation of concave cyclic metrics and an opposite-fork threshold

## Public checkout and reproduction

- [Compiled PDF](../../preprints/concave-cyclic-metric-optimal-tree-dilation.pdf) and [native MathML reader](../../reading/concave-cyclic-metric-optimal-tree-dilation/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `python3 make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- To rebuild the manuscript locally, run the LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


Alexander Tolmachev, 29 December 2026. Part of [OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/).

For every nondecreasing concave transform of cyclic step distance, the exact minimum spanning-tree dilation and the exact minimum adjacent-pair dilation are equal and attained by every star. Excluding opposite forks has a sharp explicit additional penalty, attained by double-stars. Here an opposite fork consists of edges from a center to both farthest labels in an odd cycle, or to its antipode and one cyclic neighbor of that antipode in an even cycle. The proof covers all valid concave profiles, including equality and plateau increments, and all small cases are addressed. The Euclidean regular polygon has exact minimum dilation csc(π/(2n)) for odd n and cot(π/(2n)) for even n, also among noncrossing Hamiltonian paths.

The lower bounds are direct consequences of the old adjacent obstruction of Chen, Tan and Xu (ITCS 2026, Section 2, k=1) and elementary concavity; Gupta's exact ordinary-cycle case (SODA 2001) is also credited. The article explicitly presents the prior-derived lower calculation, sharp restricted attaining construction, exact parity evaluation and an alternative elementary proof. The geometric sawtooth path and odd upper bound are from Buchin, Rehs and Scheele, and the earlier exact nonagon computation in TheoremDB is credited. No first lower-obstruction, all-point-set worst-case, Steiner-tree, continuous edge-interior, generic concavity, or optimizer-classification claim is made.

## Files and reproduction

- `paper.tex`, `opencombgeo-journal.sty`, and `figure-1.pdf` form the complete LaTeX source. Run `pdflatex paper.tex` until cross-references stabilize (four passes suffice with TeX Live, Latin Modern and standard AMS, microtype, graphics and hyperref packages). Set `SOURCE_DATE_EPOCH=1798502400` and `FORCE_SOURCE_DATE=1` for deterministic dates.
- `make_figure.py` draws the exact star, double-star and sawtooth constructions in PDF and PNG formats with Python 3 and Matplotlib. Set `SOURCE_DATE_EPOCH=1798502400` before reproducing them. No measured feature of the figure enters the proof.
- `build_reader.py` regenerates the native MathML reader and citation metadata from the TeX, aux file, card and reader style, using Python 3, Pandoc and lxml. `build_integration.py PATH_TO_SITE_TOOLS` generates literal card math spans and manuscript-derived Notes excerpts using public OpenCombGeo tooling.
- `card.json`, `index.html`, `reader.css`, `figure-1.png`, `citation.bib`, `integration/` and `checks/paper.aux` contain the site metadata, reader, visual preview and reference checks. `SHA256SUMS.txt` records the release payload hashes.

The proof is analytical and uses no numerical certificate or software search.

## AI Usage

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
