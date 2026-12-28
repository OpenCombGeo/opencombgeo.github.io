# Star-forest extensions of prescribed geometric matchings

## Public checkout and reproduction

- [Compiled PDF](../../preprints/sf-extendability-dominance-ideals.pdf) and [native MathML reader](../../reading/sf-extendability-dominance-ideals/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `python3 make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- To rebuild the manuscript locally, run the LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


Alexander Tolmachev, 28 December 2026.

This note answers the prescribed-matching SF-extendability question of Antić, Glišić and Milivojčević. For at least six planar points in general position it gives an exact dominance-ideal and implication-graph criterion, a constructive near-quadratic real-RAM algorithm with explicit negative certificates, and restrictions on allocations at the maximal hull size. The four-point case is separately equivalent to matching planarity. The maximal-hull matrix characterization describes and bounds candidate allocations, then filters them by the exact geometric criterion; it does not assert that every candidate is realizable. No result concerns recognition without a specified matching or solves the general convex-hull conjectures.

The proof credits the earlier broken-double-star structure, pairwise-stabbing and staircase conditions, the published enumeration of six- and eight-point examples, the classical strongly-connected-component algorithm for two-literal satisfiability, and earlier coordinate-median dominance compression. No algorithmic lower bound or novelty for those ingredients is claimed.

## Contents and reproduction

- `paper.tex`, `opencombgeo-journal.sty`, `figure-1.pdf`: the complete LaTeX source.
- `paper.pdf`: the compiled PDF.
- `make_figure.py`: reproduces the schematic figure in the paper and the reader (`figure-1.png`), using Python 3, NumPy and Matplotlib. The figure illustrates the crossing criterion and the two boundary arcs; no statement depends on numerically verified data.
- `build_reader.py`, `reader.css`, `index.html`: generate and contain the native MathML manuscript reader. The script requires Pandoc and lxml; run it after a two-pass LaTeX build, keeping `paper.aux` available.
- `card.json`, `citation.bib`, `integration/`: the result card, citation, and source-exact public Notes excerpts/card formula spans. `build_integration.py` reproduces the sidecars when supplied the public site's tools directory.
- `SHA256SUMS.txt` and `release-manifest.json`: exact payload integrity records.

Run `python make_figure.py`, then `pdflatex -halt-on-error paper.tex` twice, then `python build_reader.py`. For deterministic timestamps use `SOURCE_DATE_EPOCH=1798416000 FORCE_SOURCE_DATE=1` with the same TeX installation. For site integration, run `python build_integration.py /path/to/public/site/tools` with the actual current public renderer. A computational certificate program is not required: the proof is analytic and combinatorial, including the complete prefix-chain construction, the certificate-extraction procedure, and the monotone-matrix count. For a given rational point set, the manuscript specifies how to test the criterion using exact determinant and dot-product comparisons; its real-RAM bound counts arithmetic operations rather than bit operations.

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
