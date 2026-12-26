# Sharp antipode–neighbor exponents in finite-dimensional normed spaces

Alexander Tolmachev, 26 December 2026.

The paper proves a sharp norm-dependent exponent for antipode–neighbor counts in every finite-dimensional ℓ_p norm, and sharp two-scale orders in the stated regimes, including every norm with a facet. The prior convex supporting-cap incidence theorem of Korsky is used as input. The Euclidean two-scale conjecture is an immediate consequence of the prior equal-scale theorem by a grid comparison, not a separately new Euclidean method. No sharpness is claimed for finite p>2 and δ>η.

## Reproduction

- Run `python3 make_figure.py` (Matplotlib) to regenerate the schematic PDF and PNG.
- Run `pdflatex paper.tex` twice, or until references stabilize, with the supplied style.
- Run `python3 build_reader.py` (Pandoc and lxml) after compilation to regenerate the native MathML reader `index.html` and canonical `citation.bib`.
- `card.json` contains collection metadata.

The results are analytical and use the explicitly cited prior incidence estimate. The schematic is illustrative, not a computational certificate. All cited literature is publicly accessible.
