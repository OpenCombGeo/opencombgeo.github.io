# Packing density and clique-isodiametric problems in normed spaces

Alexander Tolmachev, 26 December 2026.

The leading volume and half-ordered edge measure of clique-free large-distance graphs in any fixed norm are governed by its unit ball’s translative packing density. The natural distant-ball inequalities hold at all clique thresholds exactly for translative tiles. The Euclidean low-dimensional volume conjecture of Doležal et al. fails for all sufficiently large clique thresholds; the planar disk with radius 8441/500 gives a certified volume counterexample at k=286, and disjoint distant unit disks extend it to all k≥286. No minimal threshold, optimal shape or exact edge counterexample at k=286 is claimed.

## Reproduction

- Run `python3 make_figure.py` (Matplotlib) to generate the deterministic guard-margin schematic and print the exact rational certificate. The picture is an illustration, not a packing optimum.
- Run `pdflatex paper.tex` twice, or until references stabilize, with the supplied style.
- Run `python3 build_reader.py` (Pandoc and lxml) after compilation to regenerate the native MathML reader `index.html` and canonical `citation.bib`.
- `card.json` contains collection metadata.

The proof is analytical. The planar numerical certificate uses only rational arithmetic and the stated classical bounds on π and √3.
