# Higher and forbidden intersections in balanced and near-balanced Grassmannians

## Public checkout and reproduction

- [Compiled PDF](../../preprints/balanced-grassmann-higher-forbidden-intersection.pdf) and [native MathML reader](../../reading/balanced-grassmann-higher-forbidden-intersection/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `python3 make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- To rebuild the manuscript locally, run the LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


OpenCombGeo research note, dated 28 December 2026.

## Files and reproducibility

- `paper.tex`, `opencombgeo-journal.sty`: full LaTeX argument and local style. Run pdfLaTeX twice to resolve cross-references.
- `paper.pdf`: typeset note.
- `figure-1.pdf`, `figure-1.png`, `make_figure.py`: a schematic of the two quotient constructions, generated using Python and Matplotlib. The diagrams are illustrative, not a computational certificate. Run `python3 make_figure.py` to reproduce them.
- `index.html`, `reader.css`, `build_reader.py`, `citation.bib`: native MathML reader, standalone CSS, Pandoc-based reader helper and citation. The helper uses Python, Pandoc and lxml; run it after TeX compilation.
- `card.json`, `integration/note_public_excerpts.json`, `integration/card_math_spans.json`, `build_integration.py`: catalogue and manuscript-derived Notes metadata. Run the integration helper with the current OpenCombGeo `tools` directory (MathML and excerpt validators).
- `SHA256SUMS.txt`: integrity manifest of all included files, excluding the manifest itself.

The proof is analytical and depends on the published Ellis–Kindler–Lifshitz matrix-junta theorem. For every fixed prime power q and fixed t≥2, for all sufficiently large k it proves an absolute pencil-concentration theorem and exact maximum and equality for single-rank avoidance uniformly in ambient dimension 2k+Δ with 0≤Δ≤k/(9t). In the balanced dimension 2k only, it also proves sharp eventual ordinary higher-intersection and single-forbidden-rank nontrivial maxima and equality classifications. The binary t=2 tie receives a separate exact comparison. No finite numerical cutoff, growing t, ordinary t=1 novelty, unrestricted unbalanced dimension, or near-balanced nontrivial maximum is claimed. Frankl–Graham's original fixed-rank large-ambient-dimension conjecture is not resolved by the complementary near-balanced regime here. The previously published matrix-junta and rectangular stability methods, the earlier co-complement calculation, and classical ordinary Hilton–Milner construction are credited.

## AI Usage

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
