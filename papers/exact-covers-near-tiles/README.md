# Exact point coverings near a translative tile

Alexander Tolmachev, 25 December 2026. All arguments are analytic. The schematic figure was generated to illustrate the two corner-scale limiting shapes.

## Build

With TeX Live (`geometry`, `lmodern`, `amsmath`, `amssymb`, `amsthm`, `microtype`, `xcolor`, `graphicx`, `hyperref`), Python 3, Matplotlib, lxml and Pandoc installed, run in this directory:

```sh
python3 figure.py
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
python3 build_reader.py
```

The native-MathML reading edition is generated under `reading/exact-covers-near-tiles/` at the collection root. `card.json` and `citation.bib` give the article's metadata and standalone citation.
