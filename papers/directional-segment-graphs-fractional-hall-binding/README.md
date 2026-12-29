# Fractional chromatic numbers and Hall ratios of directional segment graphs

## Public checkout and reproduction

- [Compiled PDF](../../preprints/directional-segment-graphs-fractional-hall-binding.pdf) and [native MathML reader](../../reading/directional-segment-graphs-fractional-hall-binding/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `python3 make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- To rebuild the manuscript locally, run the LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


OpenCombGeo research note, dated 29 December 2026.

## Files and reproducibility

- `paper.tex` and `opencombgeo-journal.sty`: complete LaTeX argument and local style. Run pdfLaTeX three times for settled cross-references.
- `paper.pdf`: typeset note.
- `make_figure.py`, `figure-1.pdf`, `figure-1.png`: schematic drawing of a local probe layer, including the pair of touching segments and two successor strips. Run `python3 make_figure.py` (Matplotlib). The figure is illustrative and not a computational certificate.
- `build_reader.py`, `index.html`, `reader.css`, `citation.bib`: native MathML reader, standalone style, reader builder and citation. The reader helper uses Python, Pandoc and lxml; run it after TeX compilation.
- `card.json`, `integration/note_public_excerpts.json`, `integration/card_math_spans.json`, `build_integration.py`: manuscript-derived catalogue and Notes metadata. Run the integration helper with the pinned OpenCombGeo tools directory as argument.
- `SHA256SUMS.txt`: integrity manifest of all included files except the manifest itself.

For deterministic rendering use SOURCE_DATE_EPOCH=1798502400 and FORCE_SOURCE_DATE=1; the figure and three LaTeX passes use that timestamp.

The proof is analytical and self-contained apart from standard finite linear programming duality and the credited sharp ordinary chromatic bound. It answers the approximate even-clique question in the published 2025 Duraj et al. Section 6, giving the exact Hall-ratio and fractional chromatic suprema for every prescribed clique number. The new core is the triangle-free lower bound for at least three directions, using finite measurable pair-sum demands and equal-weight joint pair replication. Earlier geometry, binary palette recurrence, two-direction results and clique blowups are expressly credited. No finite attainment, sharp vertex-count rate, or prescribed set of slopes is claimed. There is no computer-assisted proof or computational certificate.

## AI Usage

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
