# The affine chromatic number of the rational plane

Alexander Tolmachev, 27 December 2026.

This note answers Sokolov's 2018 question on the affine chromatic number of the rational plane. It proves an exact classification of unit-distance colorings on stretched rational planes, a homomorphism at each ramified prime, bounds and sharp cases for odd girth and fractional and circular coloring, and a finite-radical common-prime extension. The proof is analytic; the illustrative finite cycles are not needed for the main theorem.

## Files

- `paper.tex`, `opencombgeo-journal.sty`, `paper.pdf`: the complete manuscript and its typeset edition.
- `figure-1.pdf`, `figure-1.png`, `make_figure.py`: the illustrative five-cycle and the figure generator.
- `verify_examples.py`: standard-library exact arithmetic checks of the finite cycles for q=15, 231 and 1155. This verifies the listed examples, not the general proof.
- `card.json`, `citation.bib`: result metadata, reference history and standalone citation.
- `build_integration.py`, `integration/card_math_spans.json`, `integration/note_public_excerpts.json`: reviewed literal card spans, native-reader excerpts and integration generator for the current site format.
- `index.html`, `reader.css`, `build_reader.py`: native MathML reading edition, stylesheet and generator.

## Reproduction

Run `python3 make_figure.py` (Matplotlib), compile `paper.tex` with pdfLaTeX twice (a standard TeX Live installation including Latin Modern, AMS packages, hyperref, microtype, xcolor and graphicx), then run `python3 build_reader.py` (Pandoc and lxml) using the resulting `paper.aux`. The paper's date is retained; generation metadata may differ between builds. Run `python3 build_integration.py` after building the HTML reader to reproduce the integration metadata. Run `python3 verify_examples.py` to check the illustrative cycles using exact rational arithmetic. Verify the delivered files with `sha256sum -c SHA256SUMS`.

The relative reader and preprint links in the HTML and card are intended for the OpenCombGeo site layout.
