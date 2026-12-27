# Primitively inner-illuminated polytopes with arbitrarily many vertices

Alexander Tolmachev, 27 December 2026. OpenCombGeo.

The manuscript gives an analytic existence construction for rational simplicial
polytopes with complete graph minus a perfect matching in fixed dimension 13,
and every sufficiently large even vertex count in dimensions at least 14.
Every missing pair is an inner diagonal. The question is the 1999 finite-bound
problem for primitive internal illumination by the entire vertex set, not
Grünbaum's original conjecture on primitive source sets for general bodies.

- paper.tex, opencombgeo-journal.sty, figure-1.pdf: complete LaTeX source.
- paper.pdf: compiled manuscript.
- index.html and reader.css: full reading-page text with native MathML.
- card.json, figure-1.png, citation.bib: publication metadata and illustration.
- integration/: exact reader-bound Notes excerpts and literal card math spans.
- make_figure.py: reproduces illustrative diagram, not a proof or a computed realization.
- build_reader.py: HTML generation from manuscript and its auxiliary labels.

With a standard TeX Live installation, compile using pdflatex twice from this
directory. To regenerate the illustration run python3 make_figure.py
(Python 3 with NumPy and Matplotlib). After the LaTeX build, python3 build_reader.py
requires Pandoc and lxml; the published reader uses the site's shared math assets
and standard Notes link. The proof uses existence and strict perturbation
arguments; it does not depend on a numerical certificate.

SHA256SUMS.txt lists the exact payload. No private dependencies.
