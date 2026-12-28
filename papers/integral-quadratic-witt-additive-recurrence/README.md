# Integral-distance sets over finite fields: an additive Witt recurrence and the ternary elliptic case

## Public checkout and reproduction

- [Compiled PDF](../../preprints/integral-quadratic-witt-additive-recurrence.pdf) and [native MathML reader](../../reading/integral-quadratic-witt-additive-recurrence/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `python3 make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- [Verification archive](../../verification/integral-quadratic-witt-additive-recurrence.zip). Download and extract it into a clean directory, then follow its included README.
- To rebuild the manuscript locally, run the LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


Alexander Tolmachev, 28 December 2026.

Part of [OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/).

This note proves an additive dimension recurrence for integral-distance sets in both unresolved Witt types of odd-characteristic finite fields, an even elliptic cross zero-distance criterion, exact all-dimensional elliptic maxima over F_3, and a restricted digit recurrence for the ternary odd nonsquare type. The older Gaussian eigenvalue formulas, integral-distance pair distributions, product lift, and known finite examples are credited explicitly.

## Contents and reproduction

- `paper.tex`, `opencombgeo-journal.sty`, `figure-1.pdf`: standalone LaTeX source.
- `paper.pdf`: compiled manuscript.
- `index.html`, `reader.css`, `figure-1.png`: native MathML reader.
- `make_figure.py`: reproducible schematic (Matplotlib).
- `verify.py`, `verification-output.txt`, `VERIFICATION-README.md`: exact finite base computations.
- `verification.zip`: the same small standalone certificate.
- `card.json`, `citation.bib`, `build_reader.py`, `build_integration.py`, `integration/`: metadata and reader integration.

With a standard TeX Live installation, run `pdflatex -halt-on-error paper.tex` twice. To recreate the schematic, run `python3 make_figure.py`. The reader is produced with `python3 build_reader.py` (Pandoc and lxml; a fresh paper.aux from compilation is required). To reproduce the finite bases, follow VERIFICATION-README.md. The website integration helper takes the public collection's tools directory as its argument and creates excerpt and literal-span sidecars from the reader. These steps do not modify or publish the collection.

The finite verifier concerns only three small ternary bases. All higher-dimensional statements are analytic. The odd ternary digits and general-field exact finite values remain undetermined here. The theorem includes zero distances between distinct points and does not address real distances or chromatic numbers.

## AI Usage

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
