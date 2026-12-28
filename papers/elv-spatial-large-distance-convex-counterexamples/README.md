# Counterexamples to the large-distance conjecture of Erdős, Lovász and Vesztergombi in convex position

## Public checkout and reproduction

- [Compiled PDF](../../preprints/elv-spatial-large-distance-convex-counterexamples.pdf) and [native MathML reader](../../reading/elv-spatial-large-distance-convex-counterexamples/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `python3 make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- To rebuild the manuscript locally, run the LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


Alexander Tolmachev, 28 December 2026.

This note disproves the 1988 conjecture on graphs of the largest distinct distances of sufficiently large convex vertex sets. Two ranked distances already produce five colors in dimension three. An orthogonal spherical extension shows that, in each dimension at least four, eventual chromatic numbers have no bound independent of the distance rank. These are not ordinary diameter-graph counterexamples and do not determine the Borsuk number or the optimal rank-dependent chromatic bounds.

- `paper.tex`, `opencombgeo-journal.sty`, `paper.pdf`: manuscript source, journal style and rendered PDF.
- `make_figure.py`, `figure-1.pdf`, `figure-1.png`: explanatory figure and reproducible generation script. The first two panels illustrate the analytic construction in dimension three; the third is an abstract graph schematic.
- `index.html`, `reader.css`, `build_reader.py`, `citation.bib`: native MathML reader, source-derived generation script and citation metadata.
- `card.json`, `build_integration.py`, `integration/`: catalogue metadata, source-derived exact public Notes excerpts and literal math-span sidecars.
- `SHA256SUMS.txt`: archive payload hashes.

Use Python 3 and Matplotlib to regenerate the figure (`python3 make_figure.py`). Compile `paper.tex` twice with pdfLaTeX; then regenerate the reader with `python3 build_reader.py` (Pandoc and lxml required). The catalogue sidecars can be rebuilt with `python3 build_integration.py PATH/TO/OpenCombGeo/tools` using the corresponding public catalogue tools. The proof is entirely analytic; the figure is not a computational certificate.

## AI Usage

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
