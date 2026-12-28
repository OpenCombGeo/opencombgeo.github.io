# Forbidden intersections in fixed-rank Grassmannians: a range of the Frankl–Graham conjecture

## Public checkout and reproduction

- [Compiled PDF](../../preprints/frankl-graham-large-ambient-forbidden-intersections.pdf) and [native MathML reader](../../reading/frankl-graham-large-ambient-forbidden-intersections/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `python3 make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- To rebuild the manuscript locally, run the LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


OpenCombGeo research note, dated 28 December 2026.

## Files and reproducibility

- `paper.tex`, `opencombgeo-journal.sty`: complete LaTeX argument and local style. Run pdfLaTeX twice to resolve cross-references.
- `paper.pdf`: typeset note.
- `figure-1.pdf`, `figure-1.png`, `make_figure.py`: schematic of the geometric pattern lemma, including an explicit illustration of the five projective lines of a binary spread and the complementary three-space design. Reproduce the figure with `python3 make_figure.py` (Python and Matplotlib).
- `index.html`, `reader.css`, `build_reader.py`, `citation.bib`: native MathML reader, standalone style, reader builder, and citation. The reader helper uses Python, Pandoc, and lxml; run it after TeX compilation.
- `card.json`, `integration/note_public_excerpts.json`, `integration/card_math_spans.json`, `build_integration.py`: manuscript-derived catalogue and Notes metadata. Run the integration helper with the current OpenCombGeo `tools` directory as its argument.
- `SHA256SUMS.txt`: integrity manifest of all included files except the manifest itself.

The proof is analytical; no computational certificate or solver is required. For each fixed prime power q, integer t≥2 and k>2t (or k=2t for t=2,3), the theorem gives the exact maximum (the size of a full t-star) and classifies equality for subspace families avoiding intersection dimension exactly t−1, for all sufficiently large ambient dimensions n depending on q,k,t. It covers the literal fixed-rank large-ambient-dimension conjecture in these ranges, not the case k=2t with t≥4, arbitrary n, or a q-uniform threshold. The ordinary-set local-degree and reciprocal weighting method, the classical extraction/private-subset/shadow/deficit framework, old vector-space shadow and incidence theorems, and rank-metric design count are expressly credited.

## AI Usage

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
