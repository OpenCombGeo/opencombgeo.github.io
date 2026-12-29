# Matched convex sunflowers and the embedding dimension of tangled codes

## Public checkout and reproduction

- [Compiled PDF](../../preprints/tangled-sunflower-exact-dimension.pdf) and [native MathML reader](../../reading/tangled-sunflower-exact-dimension/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `python3 make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- To rebuild the manuscript locally, run the LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


OpenCombGeo research note, dated 28 December 2026.

## Files and reproducibility

- `paper.tex`, `opencombgeo-journal.sty`: complete LaTeX argument and local style. Run pdfLaTeX three times for settled cross-references.
- `paper.pdf`: typeset note.
- `figure-1.pdf`, `figure-1.png`, `make_figure.py`: illustration of the sharp matched-capacity example in the plane. Run `python3 make_figure.py` (Python, NumPy and Matplotlib). The diagram is illustrative, not a computational certificate.
- `index.html`, `reader.css`, `build_reader.py`, `citation.bib`: native MathML reader, standalone style, reader builder and citation. The reader helper uses Python, Pandoc and lxml; run it after TeX compilation.
- `card.json`, `integration/note_public_excerpts.json`, `integration/card_math_spans.json`, `build_integration.py`: manuscript-derived catalogue and Notes metadata. Run the integration helper with the pinned OpenCombGeo `tools` directory as argument.
- `SHA256SUMS.txt`: integrity manifest of all included files except the manifest itself.

The argument is analytical. It determines the open embedding dimension of Jeffs's tangled-sunflower code as 1, 2 and 3 for the first three parameters and n−1 for every n≥4, with new exact cases n≥6. The more general sharp matched-flexible sunflower capacity inequality allows multiple systems, heterogeneous positive capacities and the minimum number of cores with empty intersection. It uses no smoothness assumption. The old single-sunflower support and trimming results, repeated-petal construction, small code dimensions and upper bound are credited explicitly. The extremal examples for the capacity inequality allow repeated petals and do not assert exact arbitrary cross-incidence codes or a new closed embedding dimension theorem.

## AI Usage

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
