# Quadrance cliques over odd finite chain rings

Alexander Tolmachev, 26 December 2026.

The paper studies the clique number of quadratic representation graphs over odd finite chain rings. Its principal results are the length-decreasing graph recurrence for nonunit target, and a corrected four-case table for regular forms at unit target. The mixed-characteristic failures of the previously published table are illustrated by three counterexamples over Z/9Z. General local representation theory, identity-target factorization, and the known regular zero-target formula are credited; no first general Gram criterion or field-case priority is claimed.

## Reproduction

- Run `python3 make_figure.py` (Matplotlib) to reproduce the two exact graph drawings as PDF and preview PNG. The edges are computed directly from the two quadrance conditions on the nine residues; no numerical search is involved.
- Run `pdflatex paper.tex` twice, or until references stabilize, on a LaTeX installation with the supplied style.
- Run `python3 build_reader.py` (Pandoc and lxml) after compilation to regenerate the native MathML reader `index.html` and canonical `citation.bib`.
- `card.json` contains collection metadata.

The proof is analytical. All bibliography links refer to public literature.
