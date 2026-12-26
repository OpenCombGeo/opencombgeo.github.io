# Linear-size immovable crossing-free partitions

Alexander Tolmachev, 25 December 2026. A simplex-fiber lift reduces the previously exponential size bound for general-position immovable crossing-free Euclidean partitions to linear size, with a matching equal-block lower bound and additive upper and lower bounds for arbitrary part sizes. The same lift yields disconnected radial partition graphs from dimension four onwards; a separate argument gives planar radial-union connectivity. The proof is analytic; the figure illustrates the stability of a blocking crossing and is not a computational certificate.

## Build

With TeX Live (`geometry`, `lmodern`, `amsmath`, `amssymb`, `amsthm`, `microtype`, `xcolor`, `graphicx`, `hyperref`), Python 3, Matplotlib, lxml and Pandoc installed, run in this directory:

```sh
python3 figure.py
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
python3 build_reader.py
```

The native-MathML reading edition is generated in `reading/immovable-partitions/` at the collection root. The metadata and standalone citation are `card.json` and `citation.bib`.
