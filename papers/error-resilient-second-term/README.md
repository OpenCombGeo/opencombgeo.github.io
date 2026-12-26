# The second term in planar error-resilient partitions

Alexander Tolmachev, 25 December 2026. A completely analytic proof of the second-order asymptotic separation in area-bounded planar error-resilient partitions. The figure illustrates the classical hexagonal sublattice construction and the support-function mechanism of the upper bound, not a computational certificate.

## Build

With TeX Live (`geometry`, `lmodern`, `amsmath`, `amssymb`, `amsthm`, `microtype`, `xcolor`, `graphicx`, `hyperref`), Python 3, Matplotlib, lxml and Pandoc installed, run in this directory:

```sh
python3 figure.py
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
python3 build_reader.py
```

The native-MathML reading edition is generated in `reading/error-resilient-second-term/` at the collection root. The metadata and standalone citation are `card.json` and `citation.bib`.
