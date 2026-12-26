# Linear local covering density for regular simplices

Alexander Tolmachev, 25 December 2026. All mathematical arguments are analytic; the generated figure illustrates the transport in projective coordinates.

## Build

In this directory, with TeX Live (including `geometry`, `lmodern`, `amsmath`, `amssymb`, `amsthm`, `microtype`, `xcolor`, `graphicx`, `hyperref` and `needspace`), Python 3, Matplotlib, lxml and Pandoc installed:

```sh
python3 figure.py
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
python3 build_reader.py
```

The canonical manuscript is `paper.tex`, with the shared publication style `opencombgeo-journal.sty`. `figure-1.pdf` and `figure-1.png` depict the same schematic. The reader script produces the native-MathML reading edition under the site's `reading/regular-simplex-local-density/` directory, with metadata in `card.json` and the standalone citation in `citation.bib`.
