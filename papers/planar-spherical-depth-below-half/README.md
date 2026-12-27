# A smooth planar distribution with maximum spherical depth below one half

Alexander Tolmachev, 27 December 2026. OpenCombGeo.

The manuscript gives a fivefold angular-density perturbation with exact
maximum spherical depth strictly below one half and a unique maximizing
point. A smooth compactly supported annular density and an asymptotic
finite planar configuration follow. No optimal worst-case planar depth or
lens-depth claim is made.

- paper.tex, opencombgeo-journal.sty, figure-1.pdf: complete LaTeX source.
- paper.pdf: compiled manuscript.
- index.html and reader.css: full reading-page text with native MathML.
- card.json, figure-1.png, citation.bib: publication metadata and illustration.
- integration/: exact reader-bound Notes excerpts and literal card math spans.
- make_figure.py: reproduces illustrative angle geometry and angular density.
- build_reader.py: HTML generation from manuscript and auxiliary labels.

With a standard TeX Live installation, compile using pdflatex twice from this
directory. To regenerate the illustration run python3 make_figure.py
(Python 3 with NumPy and Matplotlib). Then python3 build_reader.py requires
Pandoc and lxml; the published reader uses the site's shared math assets and
standard Notes link. All arguments are analytic; the illustration is not a
computational proof certificate.

SHA256SUMS.txt lists the exact payload. No private dependencies.
