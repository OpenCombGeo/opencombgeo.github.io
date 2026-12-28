# Linear-size metric rigidity for unit-disk graphs in the plane

## Public checkout and reproduction

- [Compiled PDF](../../preprints/unit-disk-metric-rigidity-linear-tight-pairs.pdf) and [native MathML reader](../../reading/unit-disk-metric-rigidity-linear-tight-pairs/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `python3 make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- To rebuild the manuscript locally, run the LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


OpenCombGeo research note, dated 28 December 2026.

## Files and reproducibility

- `paper.tex`, `opencombgeo-journal.sty`: complete LaTeX argument and local style. Run pdfLaTeX twice to resolve cross-references.
- `paper.pdf`: typeset note.
- `figure-1.pdf`, `figure-1.png`, `make_figure.py`: schematic of the transport and triangular strip; reproduce with `python3 make_figure.py` (Python and Matplotlib).
- `index.html`, `reader.css`, `build_reader.py`, `citation.bib`: native MathML reader, standalone style, reader builder and citation. The reader helper uses Python, Pandoc and lxml; run it after TeX compilation.
- `card.json`, `integration/note_public_excerpts.json`, `integration/card_math_spans.json`, `build_integration.py`: manuscript-derived catalogue and Notes metadata. Run the integration helper with the current OpenCombGeo `tools` directory as its argument.
- `SHA256SUMS.txt`: integrity manifest of all included files except the manifest itself.

The proof is analytical; no solver or computational certificate is required. The schematic exaggerates the very small distances, and is not a numerical realization of the graph. The theorem solves the two planar fixed-pair questions in Esperet's 2023 problem list. The order of the graph is linear and optimal up to an absolute constant; the graph is an ordinary unit-disk graph, without any condition that its graph edges have exactly unit length. The earlier projective sign machinery, triangle gluing, near-rigidity stripes and adaptive tightened subpaths are credited. No theorem about higher dimensions or local certification complexity is claimed.

## AI Usage

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
