# Universal convex geometric graphs for plane caterpillars with vertex slack

## Public checkout and reproduction

- [Compiled PDF](../../preprints/convex-universal-plane-caterpillars-vertex-slack-v2.pdf) and [native MathML reader](../../reading/convex-universal-plane-caterpillars-vertex-slack-v2/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `python3 make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- To rebuild the manuscript locally, run the LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the author archive layout. Its assembly script, integration sidecars, checksum list and release manifest are archive-only files; the sidecars are at the archive root. The published reader is served from the public reader path above. No verification archive is required for this analytic proof.


Alexander Tolmachev, 31 December 2026 · v2 (first published 29 December 2026). Part of [OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/).

This note determines the optimal asymptotic edge order for a convex geometric host containing every n-vertex plane caterpillar with the prescribed rotations and no restriction on the number of host vertices. A host on 2n convex vertices already attains the order n log n. The note also proves a lower bound of order n²/J¹⁵ for hosts with n+h vertices, J = ceil(log₂ n), h ≤ n/(200000J⁶), giving exponent two rather than the previous 3/2 at zero slack and a uniform lower bound parameterized by the number of extra vertices. The exact fixed-n and intermediate vertex-slack orders remain open. The old abstract lower bound and earlier dyadic and cyclic-length counting ideas are credited explicitly.

## Files and reproduction

- `paper.tex`, `opencombgeo-journal.sty`, and `figure-1.pdf` form the complete LaTeX source. Run `pdflatex paper.tex` twice (TeX Live with standard AMS, Latin Modern, graphics, microtype and hyperref packages). For deterministic dates, set `SOURCE_DATE_EPOCH=1798675200` and `FORCE_SOURCE_DATE=1`.
- `make_figure.py` generates the two schematic illustrations in PDF and PNG formats using Python 3, Matplotlib and NumPy. Set `SOURCE_DATE_EPOCH=1798502400`. The figure is illustrative; the proof uses no numerical measurement or computational certificate.
- `build_reader.py` regenerates the native MathML reader and citation metadata from the TeX, aux file, card and reader style, using Python 3, Pandoc and lxml. `build_integration.py PATH_TO_SITE_TOOLS` generates literal card math spans and manuscript-derived Notes excerpts using public OpenCombGeo tooling.
- `card.json`, `index.html`, `reader.css`, `figure-1.png` and `citation.bib` contain the site metadata, reader and visual preview. The reviewed integration sidecars are at the author archive root; compilation produces `paper.aux` for reference checks. The author archive checksum list records the release payload hashes.

All arguments are analytic. The randomized choice in the lower-bound proof is a finite probabilistic argument; no simulation or empirical estimate is used.

## AI Usage

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.

For HTML regeneration in a disposable copy of the version-specific source folder (with the original project folder beside it), copy the active card before running the reader generator:

    cp ../convex-universal-plane-caterpillars-vertex-slack/card.json .
    python3 -B build_reader.py

## Online edition

[PDF (v2)](../../preprints/convex-universal-plane-caterpillars-vertex-slack-v2.pdf) · [HTML (v2)](../../reading/convex-universal-plane-caterpillars-vertex-slack-v2/index.html) · [Notes (v2)](../../notes/convex-universal-plane-caterpillars-vertex-slack/index.html)
