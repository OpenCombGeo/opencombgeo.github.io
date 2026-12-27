# Banach–Mazur distances for regular polygons and rotationally symmetric disks

Alexander Tolmachev, 27 December 2026. Research preprint for the OpenCombGeo collection.

## Contents

* `paper.pdf` is the typeset article; `paper.tex` and `opencombgeo-journal.sty` are its complete source. `figure-1.pdf` is the vector figure; `figure-1.png` is the matching web illustration.
* `index.html` is the native-MathML reading page; `reader.css` is the local typography. Its relative links refer to the collection’s shared math stylesheet and script and to the corresponding Note.
* `card.json` and `citation.bib` identify the article. The `integration` directory contains the literal math spans for the card and the excerpts taken from this exact reader.

## Reproduction

All scientific arguments are analytic; there are no numerical certificates or external data. To regenerate the decagon illustration, run `python3 make_figure.py` with NumPy and Matplotlib installed. To rebuild the PDF, run `pdflatex paper.tex` three times with a standard TeX Live installation. To regenerate the single-page reader and BibTeX entry from the final source and `paper.aux`, install Pandoc and Python lxml, then run `python3 build_reader.py`. The checked-in reader can be used without rebuilding it.
