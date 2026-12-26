# Sharp weighted coverings of projective spaces

Alexander Tolmachev, 25 December 2026. A random projective-subspace counting argument and an orthogonal-complement construction give exact beta-weighted costs for all parameters and multiplicities over the real, complex and quaternionic fields. The note also determines ordinary top-power costs and additional pure-power values on the quaternionic projective line. All proofs are analytic; the figure illustrates the formulas and is not a computational certificate.

## Build

With TeX Live (`geometry`, `lmodern`, `amsmath`, `amssymb`, `amsthm`, `microtype`, `xcolor`, `graphicx`, `hyperref`), Python 3, Matplotlib, lxml and Pandoc installed, run in this directory:

```sh
python3 figure.py
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
python3 build_reader.py
```

The native-MathML reading edition is generated in `reading/projective-weighted-coverings/` at the collection root. The metadata and standalone citation are `card.json` and `citation.bib`.
