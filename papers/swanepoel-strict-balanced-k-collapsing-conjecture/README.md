# Strongly balanced collapsing families in strictly convex spaces: Swanepoel’s conjecture

## Public checkout and reproduction

- [Compiled PDF](../../preprints/swanepoel-strict-balanced-k-collapsing-conjecture.pdf) and [native MathML reader](../../reading/swanepoel-strict-balanced-k-collapsing-conjecture/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `python3 make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- To rebuild the manuscript locally, run the LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


OpenCombGeo research note, dated 28 December 2026.

## Files and reproducibility

- `paper.tex`, `opencombgeo-journal.sty`: complete LaTeX argument and local style. Run pdfLaTeX twice to resolve cross-references.
- `paper.pdf`: typeset note.
- `figure-1.pdf`, `figure-1.png`, `make_figure.py`: schematic of the coefficient exchange and its image at an extreme point. Reproduce the figure with `python3 make_figure.py` (Python and Matplotlib).
- `index.html`, `reader.css`, `build_reader.py`, `citation.bib`: native MathML reader, standalone style, reader builder, and citation. The reader helper uses Python, Pandoc, and lxml; run it after TeX compilation.
- `card.json`, `integration/note_public_excerpts.json`, `integration/card_math_spans.json`, `build_integration.py`: manuscript-derived catalogue and Notes metadata. Run the integration helper with the current OpenCombGeo `tools` directory as its argument.
- `SHA256SUMS.txt`: integrity manifest of all included files except the manifest itself.

The proof is analytical; no solver or computational certificate is required. The theorem proves Swanepoel's Conjecture 21 (author version arXiv:1210.0366v2) for real strictly convex spaces and all integers k≥2 with the original norm-at-least-one and indexed-family conventions. When the family size is at least k+2, it is affinely independent. No new lower construction, weak-balance claim, or Steiner-degree theorem is made. The classical pair and full collapsing bounds and coefficient-polytope antecedents are expressly credited.

## AI Usage

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
