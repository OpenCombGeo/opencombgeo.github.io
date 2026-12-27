# Asymptotically sharp central-section joins and the sixth Busemann–Petty problem

Alexander Tolmachev, 27 December 2026. OpenCombGeo.

The manuscript gives a sharp leading asymptotic for the sixth Busemann–Petty
problem and a growing-codimension generalization for all centroid-centered
convex bodies. It is an implication of the explicitly cited quadratic-form
and Stein-kernel estimates of Letwin (arXiv:2607.24164v1) and Liu
(arXiv:2608.27657v2). It does not independently prove those estimates or
settle the exact finite-dimensional extremal problem.

- paper.tex, opencombgeo-journal.sty, figure-1.pdf: complete LaTeX source.
- paper.pdf: compiled manuscript.
- index.html and reader.css: full reading-page text with native MathML.
- card.json, figure-1.png, citation.bib: publication metadata and illustration.
- integration/: exact reader-bound Notes excerpts and literal card math spans.
- make_figure.py: reproduces the schematic illustration only.
- build_reader.py: HTML generation from manuscript and auxiliary labels.

With a standard TeX Live installation, compile using pdflatex twice from this
directory. To regenerate the illustration run python3 make_figure.py
(Python 3 with NumPy and Matplotlib). Then python3 build_reader.py requires
Pandoc and lxml; the published reader uses the site's shared math assets and
standard Notes link. All arguments are analytic; the illustration is not a
computational proof certificate.

SHA256SUMS.txt lists the exact payload. No private dependencies.
