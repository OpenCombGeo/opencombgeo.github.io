# Sharp stability for non-separable spherical cap coverings

## Public checkout and reproduction

- [Compiled PDF](../../preprints/spherical-nonseparable-cap-cover-stability.pdf) and [native MathML reader](../../reading/spherical-nonseparable-cap-cover-stability/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `python3 make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- To rebuild the manuscript locally, run the LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


OpenCombGeo research note, dated 28 December 2026.

## Files and reproducibility

- `paper.tex`, `opencombgeo-journal.sty`: complete LaTeX argument and local style. Run pdfLaTeX twice to resolve cross-references.
- `paper.pdf`: typeset note.
- `figure-1.pdf`, `figure-1.png`, `make_figure.py`: great-circle chain and bending schematic, reproducible by running `python3 make_figure.py` (Python, NumPy and Matplotlib). The drawn radii are illustrative, not parameters required for the theorem.
- `index.html`, `reader.css`, `build_reader.py`, `citation.bib`: native MathML reader, standalone style, reader builder and citation. The reader helper uses Python, Pandoc and lxml; run it after TeX compilation.
- `card.json`, `integration/note_public_excerpts.json`, `integration/card_math_spans.json`, `build_integration.py`: manuscript-derived catalogue and Notes metadata. Run the integration helper with the current OpenCombGeo `tools` directory as its argument.
- `SHA256SUMS.txt`: integrity manifest of all included files except the manifest itself.

The proof is analytical, not based on a numerical certificate. It treats non-separable caps with a fixed list of positive radii whose sum is strictly below a hemisphere radius. The stability constant is independent of dimension but may depend on the radii. The square-root exponent is sharp for at least three caps in sphere dimension at least two. The linear exponent for two caps or a circle is also sharp whenever there are at least two caps. The precise question is Problem 2 in the first version of Bezdek and Lángi's 2025 preprint; the subsequent version omits the spherical section. Earlier merging, farthest cells and zone equality peeling are credited, along with Eriksson’s sharp open-chain stability theorem for recursive zone coverings of a convex target in an open hemisphere, which has a different hypothesis and width functional. The theorem is not a solution of unrestricted zone–inradius stability nor an assertion about convex pieces covering an ambient target cap.

## AI Usage

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
