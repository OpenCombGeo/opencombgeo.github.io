# The logarithmic order of triangulation-free saturation in convex geometric graphs

## Public checkout and reproduction

- [Compiled PDF](../../preprints/triangulation-free-saturation-logarithmic-order.pdf) and [native MathML reader](../../reading/triangulation-free-saturation-logarithmic-order/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `python3 make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- To rebuild the manuscript locally, run the LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


Alexander Tolmachev, 28 December 2026.

The paper proves a matching asymptotic-order lower bound on the minimum number of edges of a saturated triangulation-free graph on a strictly convex polygon, and an exact inequality in each cyclic interval of shorter boundary-spans. A partial orientation describes the complementary triangulability witnesses for missing chords. The classical two-hop line-spanner, Catalan occupation rule, and older cyclic charging method are credited, as is the upper construction of Garber, Keller, Nissenbaum and Aviram. No sharp coefficient, exact finite minimum, new saturation spectrum, or novel general spanner method is claimed.

- `paper.tex`, `opencombgeo-journal.sty`, `paper.pdf`: manuscript and standard publication style.
- `make_figure.py`, `figure-1.pdf`, `figure-1.png`: illustrative figure and reproducible generation script.
- `build_reader.py`, `reader.css`, `index.html`, `citation.bib`: source-derived native MathML reader and citation data.
- `card.json`, `build_integration.py`, `integration/`: catalogue metadata, exact source-derived result-overview excerpts and literal formula spans.
- `checks/paper.aux`, `release-manifest.json`, `SHA256SUMS.txt`: numbering and release integrity.

Run `python3 make_figure.py` with NumPy and Matplotlib, and compile `paper.tex` twice with pdfLaTeX. Set SOURCE_DATE_EPOCH=1798416000 and FORCE_SOURCE_DATE=1 for the frozen PDF timestamps, including the figure. The proof is analytical; the figure is illustrative and no computational certificate is required. Run `python3 build_reader.py` with Pandoc and lxml; run `python3 build_integration.py PATH/TO/OpenCombGeo/tools` with the catalogue tools to reproduce the Notes sidecars.

## AI Usage

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
