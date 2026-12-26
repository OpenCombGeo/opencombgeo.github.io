# Asymptotically optimal cyclic Grassmannian packings and coverings

Alexander Tolmachev, 26 December 2026.

For every fixed prime power q and integers 2 ≤ t < m, as n tends to infinity through all integers, the Grassmannian has a t-packing contained in a t-covering, both invariant under the full Singer normalizer and both asymptotic to the Gaussian packing/covering ratio. This answers both sides of the Blackburn–Etzion fixed-block cyclic question. The proof uses uniform conditional quadratic and Frobenius-ratio genericity, sparse quotient incidence and classical hypergraph edge coloring, then accounts separately for the exceptional short t-orbits. Prior max-span Sidon theory, orbit-incidence reductions, ordinary packing-to-covering completion and the general hypergraph theorem are expressly credited. The t=1 cyclic formulas use the classical stabilizer-subfield and spread facts. There is no claim of a finite exact design, explicit algebraic construction, or growing-block-dimension result.

## Reproduction

- Run `python3 make_figure.py` (Matplotlib) to produce the schematic PDF and PNG.
- Run `pdflatex paper.tex` twice, or until references stabilize, using the supplied style.
- Run `python3 build_reader.py` (Pandoc and lxml) after compilation to regenerate the native MathML reader `index.html` and canonical `citation.bib`.
- `card.json` contains collection metadata.

The results are analytical. The quotient incidence diagram is schematic, not an actual finite-field construction or a numerical certificate.
