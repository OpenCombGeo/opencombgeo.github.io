# Uniform contractions of norm balls and sharp cubical thresholds

Alexander Tolmachev, 25 December 2026. All arguments in the paper are analytic. The figure illustrates the planar cases of the sharpness constructions.

## Build

In this directory, with TeX Live (including `geometry`, `lmodern`, `amsmath`, `amssymb`, `amsthm`, `microtype`, `xcolor`, `graphicx`, `hyperref` and `needspace`), Python 3, Matplotlib, lxml and Pandoc installed:

```sh
python3 figure.py
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
python3 build_reader.py
```

The canonical manuscript is `paper.tex`, with the shared publication style `opencombgeo-journal.sty`. The two figure formats depict the same construction. The reader script generates the native-MathML reading edition under the site's `reading/uniform-norm-contractions/` directory, with metadata in `card.json` and citation in `citation.bib`.
