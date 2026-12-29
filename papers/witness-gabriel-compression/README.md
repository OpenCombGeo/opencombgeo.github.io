# Witness complexity of planar Gabriel drawings and diametral-disk unions

## Public checkout and reproduction

- [Compiled PDF](../../preprints/witness-gabriel-compression.pdf) and [native MathML reader](../../reading/witness-gabriel-compression/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `python3 make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- To rebuild the manuscript locally, run the LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


Alexander Tolmachev, 28 December 2026. Part of [OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/).

This note answers the subquadratic witness-number question for fixed planar witness Gabriel drawings, obtains a superlinear worst-case lower bound even with arbitrary relocation of the witnesses, and reduces the exact worst-case order to the older exposed-diametral-disk extremal parameter. It also treats subset compression at a single integer threshold and the simultaneous preservation of all counts truncated at a prescribed positive integer. The site positions remain fixed; arbitrary redrawing of an abstract graph is not considered. The lower bound with relocated witnesses for higher thresholds concerns the simultaneous truncated counts, not one threshold alone.

## Files and reproduction

- `paper.tex`, `opencombgeo-journal.sty`, and `figure-1.pdf` form the complete LaTeX source. Run `pdflatex paper.tex` twice (TeX Live with standard AMS, Latin Modern, graphics, microtype and hyperref packages). For deterministic dates, set `SOURCE_DATE_EPOCH=1798416000` and `FORCE_SOURCE_DATE=1`.
- `make_figure.py` generates the two schematic illustrations in PDF and PNG formats using Python 3, Matplotlib and NumPy. Set `SOURCE_DATE_EPOCH=1798416000`. The figure is illustrative; no numerical measurement or computational certificate is required for the proof.
- `build_reader.py` regenerates the native MathML reader and citation metadata from the TeX, aux file, card and reader style, using Python 3, Pandoc and lxml. `build_integration.py PATH_TO_SITE_TOOLS` generates literal card math spans and manuscript-derived Notes excerpts using the public OpenCombGeo tooling.
- `card.json`, `index.html`, `reader.css`, `figure-1.png`, `citation.bib`, `integration/` and `checks/paper.aux` contain the site metadata, reader, visual preview and reference checks. `SHA256SUMS.txt` records the release payload hashes.

All arguments are analytic. The earlier exposed-disk bounds and general sampling method are cited explicitly; the unknown exact exponent of the exposed-disk parameter is not resolved.

## AI Usage

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
