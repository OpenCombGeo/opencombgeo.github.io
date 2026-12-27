# Three-point piercing of all but one color for polygons with three edge directions

Alexander Tolmachev, 27 December 2026.

The theorem applies to all finite cross-intersecting color families, with at least two colors, when the common polygon has at most three unoriented edge directions. It does not settle the conjecture for all quadrilaterals or all centrally symmetric bodies. The mathematical argument is analytic and uses no computer certificate.

## Reproduction

1. Run `python3 make_figure.py` (Python 3 and Matplotlib) for the illustration. Rational clipping of the parameter example determines the polygons in `figure-1.pdf` and `figure-1.png`; color is purely illustrative.
2. With a standard TeX Live installation, run `pdflatex paper.tex` until references stabilize. Keep `opencombgeo-journal.sty` and `figure-1.pdf` in the same directory.
3. Run `python3 build_reader.py` after the PDF is compiled. Python with `lxml` and Pandoc produce the native MathML `index.html` from the LaTeX source, using `paper.aux` for numbered cross-references. The script also emits `citation.bib`; `card.json` and `reader.css` are inputs.
