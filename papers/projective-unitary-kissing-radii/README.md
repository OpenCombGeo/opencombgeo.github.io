# Exact kissing radii for pairs in projective unitary groups

Alexander Tolmachev, 26 December 2026.

The paper extends the known ordinary unitary half-eigenangle pair radius to the global-phase quotient and expresses it exactly as a planar signed-sum maximum. Applying the known sharp planar polarization inequality yields the sharp universal two-point kissing radius and its equality spectra. Explicit examples correct the previously claimed upper bound and the identification of chordal and intrinsically shortest-geodesic midpoints. The ordinary unitary formula and the signed-sum inequality are credited as prior results.

## Reproduction

- Run `python3 make_figure.py` (Matplotlib and NumPy) to reproduce the vector PDF and preview PNG.
- Run `pdflatex paper.tex` twice, or until references stabilize, on a LaTeX installation with the supplied style.
- Run `python3 build_reader.py` (Pandoc and lxml) after compilation to regenerate the native MathML reader `index.html` and canonical `citation.bib`.
- `card.json` contains collection metadata.

The figure is computed from the exact formulas and illustrates the regular root zonotope. No numerical experiment, external data, or optimization is required for the proofs. All bibliography links refer to public literature.
