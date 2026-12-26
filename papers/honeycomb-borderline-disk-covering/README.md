# The last density-borderline spacing for honeycomb disk coverings

Alexander Tolmachev, 26 December 2026.

The honeycomb with minimum distance 2/√39 cannot be covered by closed unit disks with pairwise disjoint interiors. This answers Kittipassorn, Phetmak and Sriamorn's question in Section 7(1) of arXiv:2611.16894v1, completing their twelve density-borderline honeycomb spacings. The packing-density reduction and exact maximum occupancy counts are their prior results. The new proof uses a forbidden region of center positions, arithmetic of the relative triangular lattice, and a forced repetition of one translation class at tangency. No complete classification of other spacings is claimed.

## Reproduction

- Run `python3 verify_counts.py` (Python standard library only) to check the two prior occupancy bounds. The output is `(42, 6686, 6602, 26, 25)`, with no floating arithmetic. The fields give the size of the finite candidate point set, the numbers of pair/triple candidates of radius at most and strictly less than the threshold, and the respective maximum point counts.
- Run `python3 make_figure.py` (Matplotlib) to regenerate the figure PDF and PNG.
- Run `pdflatex paper.tex` twice, or until references stabilize, with the supplied style.
- Run `python3 build_reader.py` (Pandoc and lxml) after compilation to regenerate the native MathML reader `index.html` and canonical `citation.bib`.
- `card.json` contains collection metadata.

The diagram uses actual lattice coordinates. The proof uses exact arithmetic, not numerical optimization. All references are openly accessible research literature.
