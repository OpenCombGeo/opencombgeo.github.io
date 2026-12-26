# Finite witnesses for planar Borsuk multicovers

Alexander Tolmachev, 25 December 2026. All mathematical arguments are analytic; the only generated figure illustrates the unit square in the maximum norm.

## Build

From this directory, with LaTeX (TeX Live, including `geometry`, `lmodern`, `amsmath`, `amssymb`, `amsthm`, `microtype`, `xcolor`, `graphicx`, `hyperref`, and `needspace`), Python 3, Matplotlib, lxml, and Pandoc installed:

```sh
python3 figure.py
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
python3 build_reader.py
```

The canonical manuscript is `paper.tex`, with the shared publication style `opencombgeo-journal.sty`. `figure-1.pdf` and `figure-1.png` depict the same example. `build_reader.py` produces the native-MathML reading edition in the site's `reading/multiple-borsuk-finite-witness/` directory. `card.json` and `citation.bib` supply article metadata and a standalone citation.
