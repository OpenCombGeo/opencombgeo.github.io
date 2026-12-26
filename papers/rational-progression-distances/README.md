# Arithmetic progressions of distances in rational quadratic spaces

Alexander Tolmachev, 25 December 2026. Part of OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry.

A positive definite rational form representing 1 admits a finite coloring avoiding a fixed coprime arithmetic progression of positive integral lengths if and only if it is anisotropic at some prime dividing the modulus. The proof combines simultaneous local approximation, a quadratic-field resonance argument, and a discrete Fourier measure. The exact odd-distance chromatic numbers of stretched rational planes are also determined.

The contribution concerns fixed rational forms (particularly dimensions 2–4), not the already solved odd-distance problem or progression theorem in the real plane. The high-dimensional infinite case also follows from earlier work via Meyer's theorem; the two-color cases and the triangular-lattice example are credited to the earlier literature.

## Files and reproduction

- paper.tex, opencombgeo-journal.sty: typesetting source.
- paper.pdf: compiled paper.
- figure-1.pdf, figure-1.png, make_figure.py: original illustration in print and reader formats. The script uses NumPy and Matplotlib.
- index.html, reader.css, build_reader.py: self-contained native-MathML reading edition. The script uses Pandoc 3.1 or later and lxml; run from any directory.
- card.json: catalogue metadata.

The proofs are analytic; there is no computational certificate required. To reproduce the PDF, run pdflatex paper.tex twice from this directory using a standard TeX Live installation. To regenerate the original figure, run python make_figure.py. To regenerate the reader, run python build_reader.py. The check hashes in SHA256SUMS refer to the supplied final files, not necessarily to byte-identical fresh PDF compilations.
