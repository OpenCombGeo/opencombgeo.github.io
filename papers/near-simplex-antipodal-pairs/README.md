# The minimum number of strictly antipodal pairs near a simplex

Alexander Tolmachev, 26 December 2026. A strengthened projection bound and a component-size lemma give the exact minimum of strictly antipodal pairs for three extra vertices in all previously open dimensions and for excess k≥4 in dimensions d≥2k². All proofs are analytic; the figure illustrates the graph argument, not a computational certificate.

## Build

With TeX Live (`geometry`, `lmodern`, `amsmath`, `amssymb`, `amsthm`, `microtype`, `xcolor`, `graphicx`, `hyperref`), Python 3, Matplotlib, lxml and Pandoc installed, run in this directory:

```sh
python3 figure.py
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
python3 build_reader.py
```

The native-MathML reading edition is generated in `reading/near-simplex-antipodal-pairs/` at the collection root. The metadata and standalone citation are `card.json` and `citation.bib`.
