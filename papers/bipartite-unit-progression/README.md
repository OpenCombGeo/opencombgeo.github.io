# Bipartite graphs forcing unit progressions in the plane

Alexander Tolmachev, 26 December 2026.

For each integer h ≥ 2, the graph G_h on labels 0, …, 5h with adjacency differences 1 and 5 has an injective planar unit-copy, and in every planar unit-copy its residue-class paths are exact unit-spaced arithmetic progressions. For h = 5 this gives a 26-vertex bipartite graph with 46 edges whose monochromatic unit-copies can be avoided by the classical two-coloring of the plane avoiding a monochromatic six-point progression. This gives an upper bound of 26 in Axenovich, Liu and Sagdeev’s Question 4 (arXiv:2512.15516v3) and an explicit family for the existence aspect of their Question 5. Neither the minimum order nor a classification is claimed; extra unit distances among nonedges and edge crossings are allowed.

## Reproduction

- Run `python3 make_figure.py` (Matplotlib and NumPy) to generate the PDF and PNG illustrating the explicit realization.
- Run `pdflatex paper.tex` twice, or until references stabilize, with the supplied style.
- Run `python3 build_reader.py` (Pandoc and lxml) after compilation to regenerate the native MathML reader `index.html` and canonical `citation.bib`.
- `card.json` contains collection metadata.

The proof is exact and algebraic; the numerical figure illustrates the realization but is not a certificate.
