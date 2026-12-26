# Diameter-bounded partitions with prescribed measures

Alexander Tolmachev, 25 December 2026. A completely analytic proof of Voinov's finite prescribed-measure partition conjecture in connected Ahlfors–David regular spaces, in the stronger lower-regular setting. The figure illustrates the equal-mass exchange used in the proof, not a computational certificate.

## Build

With TeX Live (`geometry`, `lmodern`, `amsmath`, `amssymb`, `amsthm`, `microtype`, `xcolor`, `graphicx`, `hyperref`), Python 3, Matplotlib, lxml and Pandoc installed, run in this directory:

```sh
python3 figure.py
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
python3 build_reader.py
```

The native-MathML reading edition is generated in `reading/weighted-diameter-partitions/` at the collection root. The metadata and standalone citation are `card.json` and `citation.bib`.
