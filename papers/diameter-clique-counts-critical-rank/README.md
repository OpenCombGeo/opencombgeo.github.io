# Critical clique counts in Euclidean diameter graphs

## Public checkout and reproduction

- [Compiled PDF](../../preprints/diameter-clique-counts-critical-rank.pdf) and [native MathML reader](../../reading/diameter-clique-counts-critical-rank/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `python3 make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- To rebuild the manuscript locally, run the LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


Alexander Tolmachev, 28 December 2026.

This note proves the critical-rank upper bound in Frankl and Kupavskii's Conjecture 2 in all dimensions, extending the known low-dimensional cases. It also proves a uniform common-sphere estimate away from the exceptional radius. The argument uses a strict slack in their existing cutting and replacement-class linear programming framework. It does not claim the higher-rank conjecture, arbitrary unrestricted unit-simplex bounds, the exceptional radius improvement, or matching lower bounds in every dimension.

- `paper.tex`, `opencombgeo-journal.sty`, `paper.pdf`: manuscript source, journal style and rendered PDF.
- `make_figure.py`, `figure-1.pdf`, `figure-1.png`: explanatory graph schematic and reproducible generation script.
- `index.html`, `reader.css`, `build_reader.py`, `citation.bib`: native MathML reader, source-derived generation script and citation metadata.
- `card.json`, `build_integration.py`, `integration/`: catalogue metadata, source-derived exact public Notes excerpts and literal math-span sidecars.
- `SHA256SUMS.txt`: archive payload hashes.

Use Python 3 and Matplotlib to regenerate the figure (`python3 make_figure.py`). Compile `paper.tex` twice with pdfLaTeX; then regenerate the reader with `python3 build_reader.py` (Pandoc and lxml required). The catalogue sidecars can be rebuilt with `python3 build_integration.py PATH/TO/OpenCombGeo/tools` using the corresponding public catalogue tools. The proof is entirely analytic; the figure is not a computational certificate.

## AI Usage

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
