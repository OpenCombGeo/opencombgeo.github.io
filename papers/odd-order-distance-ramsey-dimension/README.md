# Unit-distance representations of odd-order graphs or their complements

## Public checkout and reproduction

- [Compiled PDF](../../preprints/odd-order-distance-ramsey-dimension.pdf) and [native MathML reader](../../reading/odd-order-distance-ramsey-dimension/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `python3 make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- [Verification archive](../../verification/odd-order-distance-ramsey-dimension.zip). Download and extract it into a clean directory, then follow its included README.
- To rebuild the manuscript locally, run the LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


Alexander Tolmachev, 28 December 2026.

For every integer d ≥ 5, every simple graph on 2d+1 vertices or its complement has an injective Euclidean unit-distance representation in dimension d, with nonedges unconstrained. Thus the ordinary distance Ramsey dimension is exactly d at these odd orders. The lower bound, even-order equality, and spherical low-degree extension are prior results. The main new ingredient is a reduction to a regular matching problem, with a shifted orthoplex completion for the selected color. No assertion about faithful embeddings, whole-graph spherical representations, or dimensions below five is made.

- `paper.tex`, `opencombgeo-journal.sty`, `paper.pdf`: manuscript, local journal style, and rendered PDF.
- `make_figure.py`, `figure-1.pdf`, `figure-1.png`: explanatory figure and its generation script.
- `index.html`, `reader.css`, `build_reader.py`, `citation.bib`: source-derived native MathML reader and citation metadata. The reader is generated from the manuscript and its LaTeX cross-reference state using Pandoc.
- `card.json`, `build_integration.py`, `integration/`: exact catalogue metadata and source-derived public excerpts, literal math-span sidecars.
- `verification.zip`: standalone reproducible finite integer-partition check used in Section 6, including a detailed README, script, and recorded output. The same script and output are also included directly in this archive.
- `SHA256SUMS.txt`: hashes of the payloads.

To regenerate the figure, use Python 3 and Matplotlib (`python3 make_figure.py`); compile the manuscript twice using pdfLaTeX; then run `python3 build_reader.py` with Pandoc and lxml installed. The catalogue sidecars can be regenerated with `python3 build_integration.py PATH/TO/OpenCombGeo/tools`, using the corresponding public catalogue tools. The standalone finite verification requires only Python 3: `python3 verify.py`. See VERIFICATION-README.md for its mathematical scope.

## AI Usage

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
