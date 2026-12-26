# Quadratic chromatic bounds for disjointness graphs of affine lines

Alexander Tolmachev, 26 December 2026.

This paper improves the earlier cubic affine-line disjointness chromatic bound to a quadratic bound. The proof combines a local lexicographic selection algorithm with maximal-clique grouping and produces an explicitly verifiable clique and coloring. Input coordinates may be rational or given in an exact arithmetic and incidence model. The projective quadratic bound, earlier lower bounds and symmetric Ramsey exponent are not claimed as new. No optimal-exponent or segment-disjointness claim is made.

## Reproduction

- Run `python3 make_figure.py` (Matplotlib) to regenerate the schematic PDF and PNG.
- Run `pdflatex paper.tex` twice, or until references stabilize, with the supplied style.
- Run `python3 build_reader.py` (Pandoc and lxml) after compilation to regenerate the native MathML reader `index.html` and canonical `citation.bib`.
- `card.json` contains collection metadata.

The results are analytical and self-contained apart from standard linear algebra. The schematic is illustrative, not a computational certificate. All cited literature is publicly accessible.
