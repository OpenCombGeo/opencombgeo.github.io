# Inscribed quadrilaterals and extremal hull ratios for polygons

Alexander Tolmachev, 27 December 2026. Research preprint for the OpenCombGeo collection.

## Contents

* `paper.pdf` is the typeset article; `paper.tex` and `opencombgeo-journal.sty` are its complete source. `figure-1.pdf` is the vector figure; `figure-1.png` is the matching web figure.
* `index.html` is the native-MathML reading page; `reader.css` is the local typography. The reader links to the collection’s shared math stylesheet and script and to the corresponding Note.
* `card.json` and `citation.bib` identify the article. The `integration` directory contains the literal math spans for the card and the excerpts taken from this exact reader.

## Reproduction

The results are analytic. There are no numerical certificates or external data. To regenerate the figure, use Python 3 with NumPy and Matplotlib and run `python3 make_figure.py`. With a standard TeX Live installation, run `pdflatex paper.tex` until the cross-references have settled (three runs suffice). To regenerate the single-page reader and BibTeX entry from the final source and its `paper.aux`, install Pandoc and Python lxml and run `python3 build_reader.py`. The checked-in reader can be used without rebuilding it.
