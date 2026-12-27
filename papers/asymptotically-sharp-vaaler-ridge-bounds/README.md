# Asymptotically sharp ridge bounds for polytopes and cube sections

Alexander Tolmachev, 27 December 2026. OpenCombGeo.

The manuscript proves a sharp leading asymptotic lower bound for the ridge
measure of every admissible polytope, with a finite-dimensional explicit
Gaussian expectation as correction. It proves the exact cube bound for
admissible tangential polytopes and the broader pairwise-nonpositive-normal
class. The unrestricted finite-dimensional conjecture is not asserted;
the sharp logarithmic correction pertains only to the local Gaussian
integral comparison.

- paper.tex, opencombgeo-journal.sty, figure-1.pdf: complete LaTeX source.
- paper.pdf: compiled manuscript.
- index.html and reader.css: full reading-page text with native MathML.
- card.json, figure-1.png, citation.bib: publication metadata and illustration.
- integration/: exact reader-bound Notes excerpts and literal card math spans.
- make_figure.py: reproduces illustrative facet-plane cover and plots the
  analytic conditional Gaussian comparison functions, not a proof certificate.
- build_reader.py: HTML generation from manuscript and its auxiliary labels.

With a standard TeX Live installation, compile using pdflatex twice from this
directory. To regenerate the illustration run python3 make_figure.py
(Python 3 with NumPy and Matplotlib). After the LaTeX build, python3 build_reader.py
requires Pandoc and lxml; the published reader uses the site's shared math assets
and standard Notes link. All estimates are analytic and do not depend on
numerical computation or a certificate.

SHA256SUMS.txt lists the exact payload. No private dependencies.
