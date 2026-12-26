# A smaller exact-radius soluble enclosure of the 120-cell

Alexander Tolmachev, 26 December 2026.

The paper proves that the regular 120-cell admits an exact-radius soluble transitive enclosure in dimension 100 rather than the previous dimension 600. A general compatible two-sided stabilizer construction explains the use of independent affine row actions. The prior solution of the subsolubility question, classical quaternionic coset decomposition, and normalized orbit-design method are credited. No minimum dimension is asserted.

## Reproduction

- Run `python3 make_figure.py` (Matplotlib) to reproduce the schematic vector PDF and preview PNG.
- Run `pdflatex paper.tex` twice, or until references stabilize, on a LaTeX installation with the supplied style.
- Run `python3 build_reader.py` (Pandoc and lxml) after compilation to regenerate the native MathML reader `index.html` and canonical `citation.bib`.
- `card.json` contains collection metadata.

The figure depicts orbit-label multiplicities, not a computed numerical realization. All steps of the construction and radius calculation are analytic and need no optimization, exhaustive search or external data. All bibliography links are public literature links.
