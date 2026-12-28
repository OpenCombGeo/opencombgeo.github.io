# The Erdős–Lovász–Vesztergombi conjecture in strictly convex normed planes

## Public checkout and reproduction

- [Compiled PDF](../../preprints/elv-large-distance-graphs-chromatic-conjecture.pdf) and [native MathML reader](../../reading/elv-large-distance-graphs-chromatic-conjecture/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `python3 make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- To rebuild the manuscript locally, run the LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


OpenCombGeo research note, dated 28 December 2026.

## Files and reproducibility

- `paper.tex`, `opencombgeo-journal.sty`: complete LaTeX argument and local style. Run pdfLaTeX twice to resolve cross-references.
- `paper.pdf`: the typeset note.
- `figure-1.pdf`, `figure-1.png`, `make_figure.py`: schematics of the parallel-section argument and exceptional triangle equality, generated using Python and Matplotlib. The schematic is not used in the proof. Run `python3 make_figure.py` to recreate it.
- `index.html`, `reader.css`, `build_reader.py`, `citation.bib`: native MathML reader, standalone CSS, conversion helper and citation. The reader helper uses Pandoc, Python and lxml; run it after the TeX passes.
- `card.json`, `integration/note_public_excerpts.json`, `integration/card_math_spans.json`, `build_integration.py`: catalogue and manuscript-derived Notes metadata. The integration helper takes the current OpenCombGeo `tools` directory as an argument and uses the project's MathML and excerpts validators.
- `SHA256SUMS.txt`: integrity manifest of all included files, excluding the manifest itself.

There is no computational step in the mathematical proof. The result is the sharp universal chromatic bound for the graph of the largest distinct distances on finite weakly convex boundary sets of strictly convex normed planes. The old Altman referee chord argument, rank-compression method, and Euclidean regular odd-polygon sharpness witness are credited. The exceptional chord equality for weakly convex sets is handled explicitly. The separate edge-count conjecture, arbitrary nonconvex-position point sets, nonstrictly convex norms and attainment in every fixed norm are not asserted.

## AI Usage

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
