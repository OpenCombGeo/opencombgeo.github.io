# Exact four-color packing density of the triangular grid and its maximizing structures

## Public checkout and reproduction

- [Compiled PDF](../../preprints/triangular-grid-four-packing-density.pdf) and [native MathML reader](../../reading/triangular-grid-four-packing-density/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `python3 make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- [Verification archive](../../verification/triangular-grid-four-packing-density.zip). Download and extract it into a clean directory, then follow its included README.
- To rebuild the manuscript locally, run the LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


Alexander Tolmachev, 28 December 2026.

Part of [OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/).

The paper determines the partial packing density of the triangular graph for colors 1 through 4, describes all maximizing translation-invariant laws and their local empirical limits, proves a strict upper bound for five colors, and improves the upper bound for the supremum over fixed finite palettes. It does not determine the five-color or full finite-palette density, nor claim rigidity of arbitrary colorings with zero-density defects.

## Contents and reproducibility

- `paper.tex`, `opencombgeo-journal.sty`, `figure-1.pdf`: standalone LaTeX source.
- `paper.pdf`: compiled manuscript.
- `index.html`, `reader.css`, `figure-1.png`: native MathML reader.
- `make_figure.py`: reproducible lattice contact schematic (Matplotlib).
- `verify.py`, `verification-output.txt`, `VERIFICATION-README.md`: exact integer certificate and expected output; `verification.zip` contains the same standalone materials.
- `card.json`, `citation.bib`, `build_reader.py`, `build_integration.py`, `integration/`: metadata and reader integration.

With a standard TeX Live installation run `pdflatex -halt-on-error paper.tex` twice. Reproduce the figure using `python3 make_figure.py`. The reader is produced with `python3 build_reader.py` (Pandoc and lxml; a fresh paper.aux from compilation is required). Run the exact verifier as described in VERIFICATION-README.md. The website integration helper takes the public collection's tools directory as argument and generates the excerpt and literal-span sidecars from the reader. These steps do not modify or publish the collection.

## AI Usage

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
