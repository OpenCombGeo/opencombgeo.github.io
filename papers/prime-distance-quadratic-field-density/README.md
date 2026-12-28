# The prime-distance density in imaginary quadratic fields

## Public checkout and reproduction

- [Compiled PDF](../../preprints/prime-distance-quadratic-field-density.pdf) and [native MathML reader](../../reading/prime-distance-quadratic-field-density/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `python3 make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- To rebuild the manuscript locally, run the LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


OpenCombGeo research note, dated 28 December 2026.

## Files and reproducibility

- `paper.tex`, `opencombgeo-journal.sty`: full LaTeX argument and local style. Run pdfLaTeX twice to resolve cross-references.
- `paper.pdf`: the typeset note.
- `figure-1.pdf`, `figure-1.png`, `make_figure.py`: explanatory schematics of anchor control at a split prime and primitive-pair thinning (not a prime-distance realization), generated with Python and Matplotlib. Run `python3 make_figure.py` to reproduce them. The diagrams are not used in the proof.
- `index.html`, `reader.css`, `build_reader.py`, `citation.bib`: native MathML reader, standalone CSS, conversion helper and citation. The reader helper uses Pandoc, Python and lxml; run it after the TeX passes.
- `card.json`, `integration/note_public_excerpts.json`, `integration/card_math_spans.json`, `build_integration.py`: catalogue and manuscript-derived Notes metadata. The integration helper takes the current OpenCombGeo `tools` directory as an argument and uses the project's MathML and excerpts validators.
- `SHA256SUMS.txt`: integrity manifest of all included files, excluding the manifest itself.

There is no computational step in the mathematical proof. Classical ideal and squareclass arguments, bipartite Ramsey thinning, the Evertse–Schlickewei–Schmidt unit-equation theorem and Erdős–Stone yield the exact leading coefficient for prime-distance graphs in imaginary quadratic fields, uniformly under a bound on class-group 2-torsion. The old lower construction is credited. The geometric reduction covers only the specified tripartite affine configurations; no unrestricted real-plane density, field-independent forbidden threshold, finite exact maximum or new number-theoretic theorem is claimed.

## AI Usage

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
