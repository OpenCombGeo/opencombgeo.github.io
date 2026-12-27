# Polynomial illumination of cyclic polytopes and exact illumination of moment bodies

Alexander Tolmachev, 27 December 2026. OpenCombGeo.

The article establishes a uniform quadratic bound for all primal combinatorially
cyclic polytopes, and exact illumination numbers for the continuous universal
Carathéodory orbitope and real moment body, including sufficiently dense finite
samples. It does not claim an exact bound for all finite cyclic polytopes.

- paper.tex, opencombgeo-journal.sty, figure-1.pdf: complete LaTeX source.
- paper.pdf: compiled manuscript.
- index.html and reader.css: full reading-page text with native MathML.
- card.json, figure-1.png, citation.bib: publication data and illustration.
- integration/: exact reader-bound Notes excerpts and reviewed card math spans.
- make_figure.py: reproduces the schematic arclength and parameter-circle anchors.
- build_reader.py: HTML generation from manuscript and auxiliary labels.

With a standard TeX Live installation, compile using pdflatex twice from this
directory. To regenerate the illustration run python3 make_figure.py (Python 3,
NumPy and Matplotlib). Then python3 build_reader.py requires Pandoc and lxml.
The published reader uses the site's shared math assets and standard Notes link.
All arguments are analytic; the illustration is not a computational certificate.
SHA256SUMS.txt lists the exact payload. No private dependencies.
