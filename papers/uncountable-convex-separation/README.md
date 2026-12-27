# Congruent disks with no two separable from a third

Alexander Tolmachev, 26 December 2026.

This note gives a negative answer to the bounded uncountable spatial separation question of Pach and Tardos (Discrete Mathematics, 2001, §4.3). The example consists of relatively open congruent two-dimensional unit disks. It also establishes the stronger uniqueness and cutting properties in dimension three, an exact moment-curve description for the construction in all finite dimensions d ≥ 3, and the positive counterpart for intervals. The classical oriented null halfplanes and the Totik endpoint argument are credited. The compact case is positive, not part of the counterexample.

## Reproduction

- Run `python3 make_figure.py` (Matplotlib) to produce the diagram PDF and PNG.
- Run `pdflatex paper.tex` twice, or until references stabilize, using the supplied style.
- Run `python3 build_reader.py` (Pandoc and lxml) after compilation to regenerate the native MathML reader `index.html` and canonical `citation.bib`.
- `card.json` contains collection metadata.

The proof is analytical. The diagram shows an affine chart of the oriented halfplanes, not a projection of the disks or a computational certificate.
