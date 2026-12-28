# The second edge minimum for Euclidean unit-distance dimension

## Public checkout and reproduction

- [Compiled PDF](../../preprints/second-extremal-unit-distance-dimension.pdf) and [native MathML reader](../../reading/second-extremal-unit-distance-dimension/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `python3 make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- [Verification archive](../../verification/second-extremal-unit-distance-dimension.zip). Download and extract it into a clean directory, then follow its included README.
- To rebuild the manuscript locally, run the LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.

Alexander Tolmachev, 28 December 2026.

This private author package contains the English manuscript, deterministic source and native MathML reader, article metadata and integration sidecars, an illustrative schematic and its generator, and a small exact verification archive. The theorem is for ordinary injective unit-distance representations in dimension d ≥ 6, with nonedges unconstrained. It determines the K_{d+2}-free second edge minimum and the unique extremizing graph up to isolated vertices; the known witness and earlier minimum-at-M uniqueness are explicitly credited. It makes no claim about faithful or all-spherical embeddings, all dimension-critical graphs, or dimensions below six.

## Contents and reproduction

- `paper.tex`, `opencombgeo-journal.sty`, `paper.pdf`: manuscript. Compile twice with pdfLaTeX (TeX Live, Latin Modern, standard amsmath, microtype, hyperref).
- `make_figure.py`: Python 3, Matplotlib, NumPy; generates `figure-1.pdf` and `figure-1.png`. Both panels are explicitly schematic.
- `index.html`, `reader.css`, `build_reader.py`, `citation.bib`: source-derived HTML reader (Pandoc native MathML, Python 3 and lxml; run after PDF compilation).
- `card.json`, `integration/`: exact metadata and manuscript-derived excerpts for the OpenCombGeo site. `build_integration.py PATH/TO/SITE/tools` uses the project's current reader-excerpt and math parser tools to rebuild the sidecars.
- `verification.zip`: exact tiny, dependency-free arithmetic certificate; see the included `VERIFICATION-README.md`. It enumerates only integer parameter rows in the Hall-test proof, not graphs.
- `SHA256SUMS.txt`: integrity manifest of all other archive payloads. Validate with `sha256sum -c SHA256SUMS.txt`.

The publication and collection citation metadata in the reader point to the chosen public slug. This package is a private author freeze for independent review, not itself a public publication.

## AI Usage

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
