# Exact isometric Helly numbers of arbitrary planar convex bodies

## Public checkout and reproduction

- [Compiled PDF](../../preprints/exact-isometric-helly-planar-classification.pdf) and [native MathML reader](../../reading/exact-isometric-helly-planar-classification/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `python3 make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- To rebuild the manuscript locally, run the LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


OpenCombGeo research note, dated 28 December 2026.

## Files and reproducibility

- `paper.tex`, `opencombgeo-journal.sty`: complete LaTeX argument and local style. Run pdfLaTeX three times for settled cross-references.
- `paper.pdf`: typeset note.
- `figure-1.pdf`, `figure-1.png`, `make_figure.py`: illustrative normal-dependence / Peano-profile schematic; reproduce by running `python3 make_figure.py` (Python, NumPy and Matplotlib). Diagram is not a computational certificate.
- `index.html`, `reader.css`, `build_reader.py`, `citation.bib`: native MathML reader, standalone style, reader builder and citation. The reader helper uses Python, Pandoc and lxml; run it after TeX compilation.
- `card.json`, `integration/note_public_excerpts.json`, `integration/card_math_spans.json`, `build_integration.py`: manuscript-derived catalogue and Notes metadata. Run the integration helper with the pinned OpenCombGeo `tools` directory as argument.
- `SHA256SUMS.txt`: integrity manifest of all included files except the manifest itself.

The proof is analytical. It proves exact isometric Helly classification for arbitrary planar convex bodies with positive area, with compact test bodies whose full intersection has interior, and the historical polygon containment characterization for each fixed k≥3 (the triangle case is classical). The 2022 zero-hemisphere-contact criterion, 22 December MathNotSlop truncated-ball result and its short angular-interval exclusion method, and 27 December OpenCombGeo C² support argument are prior. The new steps handle nonsmooth BV derivatives by monotone Lipschitz running suprema, joint Peano approximations, and quantitative angular Fourier localization. No general affine-copy or higher-dimensional classification, and no separate Robinson point-covering property, is asserted.

## AI Usage

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
