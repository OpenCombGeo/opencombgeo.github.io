# Sharp symmetrization for closed-curve covers

Alexander Tolmachev, 25 December 2026. The paper establishes the sharp universal comparison between asymmetric planar lengths and the polar of their symmetrization, with a triangular equality example. The other results give exact symmetric covers for small Lipschitz perturbations of smooth strictly convex norms and regular odd polygons. All proofs are analytic. The figure is illustrative and not a computational certificate.

## Build

With TeX Live (`geometry`, `lmodern`, `amsmath`, `amssymb`, `amsthm`, `microtype`, `xcolor`, `graphicx`, `hyperref`), Python 3, NumPy, Matplotlib, lxml and Pandoc installed, run in this directory:

```sh
python3 figure.py
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
python3 build_reader.py
```

The native-MathML reading edition is generated in `reading/symmetrized-curve-covers/` at the collection root. The metadata and standalone citation are `card.json` and `citation.bib`.
