# A triangle-free graph with no odd-distance realization

Alexander Tolmachev, 25 December 2026. Part of OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry.

This note answers the triangle-free odd-distance realization question of Rosenfeld and Lê (2014), reiterated by Damásdi (online 2021, journal issue 2023). The explicit 80-vertex graph is triangle-free, four-chromatic and admits no graph homomorphism to the plane odd-distance graph. Its proof uses a low-rank congruence obstruction and a five-by-five array. No minimum order or extension to arbitrary girth is claimed. This is a distinct question from the infinite chromatic number of the odd-distance plane graph proved by Davies (2024). The result is not about straight-line planar drawings without crossings.

## Files and reproduction

- `paper.tex`, `opencombgeo-journal.sty`: LaTeX source.
- `paper.pdf`: compiled note.
- `figure-1.pdf`, `figure-1.png`, `make_figure.py`: original diagram and its generator (Matplotlib and NumPy).
- `index.html`, `reader.css`, `build_reader.py`: native-MathML reading edition, generated from the same source with Pandoc and lxml.
- `card.json`: catalogue metadata.

The proof is analytic and no computational certificate is required. Run `pdflatex paper.tex` twice with a standard TeX Live installation to rebuild the PDF, `python make_figure.py` to recreate the illustration, and `python build_reader.py` to rebuild the reader. The checksums in `SHA256SUMS` describe the supplied edition (fresh PDF builds need not be byte-identical).
