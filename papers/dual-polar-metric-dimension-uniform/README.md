# Uniform metric dimension of dual polar graphs and their halves

## Public checkout and reproduction

- [Compiled PDF](../../preprints/dual-polar-metric-dimension-uniform.pdf) and [native MathML reader](../../reading/dual-polar-metric-dimension-uniform/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `python3 make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- To rebuild the manuscript locally, run the LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


OpenCombGeo research note, dated 29 December 2026.

## Files and reproducibility

- paper.tex, opencombgeo-journal.sty: complete LaTeX argument and local style. Run pdfLaTeX three times for settled cross-references.
- paper.pdf: typeset note.
- figure-1.pdf, figure-1.png, make_figure.py: diagram of the two uniform metric-dimension orders before and after halving. Run python3 make_figure.py (Matplotlib). The diagram is illustrative, not a computational certificate.
- index.html, reader.css, build_reader.py, citation.bib: native MathML reader, standalone style, reader builder and citation. The reader helper uses Python, Pandoc and lxml; run it after TeX compilation.
- card.json, integration/note_public_excerpts.json, integration/card_math_spans.json, build_integration.py: manuscript-derived catalogue and Notes metadata. Run the integration helper with the pinned OpenCombGeo tools directory as argument.
- SHA256SUMS.txt: integrity manifest of all included files except the manifest itself.

For deterministic rendering use SOURCE_DATE_EPOCH=1798502400 and FORCE_SOURCE_DATE=1; the figure and three LaTeX passes use that timestamp.

The argument is analytical. It proves absolute order estimates for all prime powers and ranks at least two for split orthogonal dual polar graphs, Hemmeter graphs and their halves, including the parity distinction. It gives the finite Bailey–Spiga conjectural upper bound decreased by one using a centered radial matrix, and quantifies the earlier positive-parameter argument in arbitrary growing rank when the field order is at least 20^4. The old fixed-rank upper consequences and elementary low-rank cases are expressly credited. No general exact metric dimension or leading coefficient, arbitrary scheme, or positive-parameter small-field upper bound is claimed.

## AI Usage

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
