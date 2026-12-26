# Equal-diameter strip partitions in normed planes

Alexander Tolmachev, 25 December 2026. The proof uses no numerical computation or search. The only generated figure illustrates the Euclidean equilateral-triangle example.

## Build

From this directory, with LaTeX (TeX Live, including `geometry`, `lmodern`, `amsmath`, `amssymb`, `amsthm`, `microtype`, `xcolor`, `graphicx`, `hyperref`, and `needspace`), Python 3, Matplotlib, lxml, and Pandoc installed:

```sh
python3 figure.py
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
python3 build_reader.py
```

The canonical manuscript is `paper.tex`, with the shared publication style `opencombgeo-journal.sty`. `figure-1.pdf` and `figure-1.png` depict the same construction. `build_reader.py` produces the native-MathML reading edition in the site's `reading/equal-diameter-parallel-strips/` directory. `card.json` and `citation.bib` supply article metadata and a standalone citation.
