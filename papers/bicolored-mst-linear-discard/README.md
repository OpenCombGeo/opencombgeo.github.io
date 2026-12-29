# Linear bicolored minimum-spanning-tree crossings after discarding points

## Public checkout and reproduction

- [Compiled PDF](../../preprints/bicolored-mst-linear-discard.pdf) and [native MathML reader](../../reading/bicolored-mst-linear-discard/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `python3 make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- To rebuild the manuscript locally, run the LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


Alexander Tolmachev, 28 December 2026. Part of [OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/).

This note proves an absolute linear lower bound on the number of crossings between two monochromatic Euclidean minimum spanning trees after selecting a subset of a generic planar point set of at least six points. It resolves the relaxed discard question of Antić, Saghafian, Saumell, Schröder, Tkadlec and Valtr, not their conjecture about coloring the complete original point set. Their linear upper bound gives optimal asymptotic order. The exact constant is not optimized.

## Files and reproduction

- `paper.tex`, `opencombgeo-journal.sty`, and `figure-1.pdf` form the complete LaTeX source. Run `pdflatex paper.tex` twice (TeX Live with LaTeX, Latin Modern and standard AMS, microtype, graphics and hyperref packages). For deterministic dates, set `SOURCE_DATE_EPOCH=1798416000` and `FORCE_SOURCE_DATE=1`.
- `make_figure.py` generates the illustrative group-forest and sector-selection figure in PDF and PNG formats using Python 3, Matplotlib and NumPy. Its geometry is schematic; no computational result or measured diagram feature is used in the proof. Set `SOURCE_DATE_EPOCH=1798416000` before reproducing it.
- `build_reader.py` regenerates the native MathML reader and citation metadata from the TeX, aux file, card and reader style, using Python 3, Pandoc and lxml. `build_integration.py PATH_TO_SITE_TOOLS` generates literal card math spans and manuscript-derived Notes excerpts using the public OpenCombGeo tooling.
- `card.json`, `index.html`, `reader.css`, `figure-1.png`, `citation.bib`, `integration/` and `checks/paper.aux` contain the site metadata, reader, visual preview and reference checks. `SHA256SUMS.txt` records the release payload hashes.

The forest construction and all estimates are proved analytically in the manuscript. No experiment or computational certificate is required.

## AI Usage

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
