# Ordinary p-adic chromatic numbers are unbounded

Alexander Tolmachev, 27 December 2026.

The paper proves unbounded ordinary chromatic numbers for the anisotropic p-adic planes (primes p congruent to 3 modulo 4), equality with the weak-measurable chromatic number, and an exact finite-quotient formula for fractional chromatic numbers. The proof uses a rigidity theorem for totally imaginary number fields, explicit adelic denominator estimates, and local Fourier mixing. The result does not claim equality with the everywhere-proper Borel chromatic number.

Reproduction:
- Run `python3 make_figure.py` (Matplotlib) to generate the explanatory figure in PDF and PNG format.
- Run `pdflatex paper.tex` until cross-references stabilize, using the supplied style.
- Run `python3 build_reader.py` (Pandoc and lxml) after compilation to regenerate the native MathML reader `index.html` and citation.
- `card.json` contains collection metadata.

The mathematical proof is analytic; no numerical search or code certificate is required.

