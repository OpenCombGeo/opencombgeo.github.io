# Optimal width gaps and the area of reduced planar bodies

Alexander Tolmachev, 27 December 2026. OpenCombGeo.

The manuscript gives analytic proofs of the exact one-gap optimum and the
nonmaximality of the disk and quarter-disk, a variational theorem for realizable
finite separated gap data, and unrestricted lower and upper area bounds.
It does not settle the exact unrestricted supremum or its attainment.
The original area conjecture was disproved by Kominers in June 2026.

- paper.tex, opencombgeo-journal.sty, figure-1.pdf: complete LaTeX source.
- paper.pdf: compiled manuscript.
- index.html and reader.css: full reading-page text with native MathML.
- card.json, figure-1.png, citation.bib: publication metadata and illustration.
- integration/: exact reader-bound Notes excerpts and literal card math spans.
- make_figure.py: figure reproduction, not part of the mathematical proof.
- build_reader.py: HTML generation from manuscript and its auxiliary labels.

With a standard TeX Live installation, compile using pdflatex twice from this
directory. To regenerate the illustration run python3 make_figure.py
(Python 3 with NumPy and Matplotlib). The script samples the explicit support
functions and plots the boundary position and segment jumps; displayed areas
are illustrative polygonal approximations. No numerical certification is needed
for the analytic theorems. After the LaTeX build, python3 build_reader.py
requires Pandoc and lxml; the published reader uses the site's shared math assets
and standard Notes link.

SHA256SUMS.txt lists the exact payload. No private dependencies.
