# The sharp local cubic gain of Fourier zeros near the Euclidean ball

Alexander Tolmachev, 27 December 2026. OpenCombGeo.

The manuscript determines the sharp local asymptotic improvement in the first
real Fourier-zero distance at the Euclidean ball in every dimension at least
two. It also proves attainment of the leading gain in smooth strictly convex
positively curved approximations and, in the plane, in arbitrarily strong
fixed-strip analytic topology. It does not claim a new global counterexample
to the ball conjecture or a solution of the planar global maximizer question.

- paper.tex, opencombgeo-journal.sty, figure-1.pdf: complete LaTeX source.
- paper.pdf: compiled manuscript.
- index.html and reader.css: full reading-page text with native MathML.
- card.json, figure-1.png, citation.bib: publication metadata and illustration.
- integration/: exact reader-bound Notes excerpts and literal card math spans.
- make_figure.py: reproduces illustrative cubic inequality graph and smooth
  Fejér waveform, not a proof certificate.
- build_reader.py: HTML generation from manuscript and its auxiliary labels.

With a standard TeX Live installation, compile using pdflatex twice from this
directory. To regenerate the illustration run python3 make_figure.py
(Python 3 with NumPy and Matplotlib). After the LaTeX build, python3 build_reader.py
requires Pandoc and lxml; the published reader uses the site's shared math assets
and standard Notes link. All estimates are analytic and do not depend on
numerical computation or a certificate.

SHA256SUMS.txt lists the exact payload. No private dependencies.
