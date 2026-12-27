# Volumetric symmetry and halfspace depth at the John and Löwner centers

Alexander Tolmachev, 27 December 2026. Research preprint for the OpenCombGeo collection.

## Contents

* `paper.pdf` is the typeset article. Its full LaTeX source is `paper.tex` with `opencombgeo-journal.sty` and vector figure `figure-1.pdf`.
* `index.html` is the full reader with native MathML. `reader.css` is its local stylesheet; the relative links to the site's shared typography, reading script and Note are intentional.
* `card.json` and `citation.bib` describe the article. The `integration` sidecars identify formula spans and exact reader excerpts for the site.

## Reproduction

The proofs are analytic. No data or numerical certificate is required. With Python, NumPy, SciPy and Matplotlib installed, run `python3 make_figure.py` to reproduce the vector and PNG illustration. Compile `pdflatex paper.tex` three times under TeX Live. To regenerate the reader and citation from the final source and its auxiliary file, run `python3 build_reader.py` with Pandoc and Python lxml installed. All compiled public files are included.
