# Asymptotic constants for high-dimensional sphere inspection

This note proves existence and equality of the normalized length limits for
open and closed paths with a convex hull containing the unit ball, including
the specified origin, exterior, and boundary-endpoint constraints. A
finite-dimensional variational formula and an explicit path provide a
strict upper bound below 2.463. A corresponding normalized Hausdorff length
limit is established for compact connected sets, with an explicit tree
upper bound below 1.917. Neither exact limit is evaluated.

The proof is analytical; no numerical search or computer-assisted certificate
is required. Numerical values are illustrative (the path upper bound is also
verified by explicit rational estimates).

## Files
- paper.tex: complete LaTeX source of the arguments and references.
- opencombgeo-journal.sty: shared typesetting style.
- figure-1.pdf and figure-1.png: illustrative arc path and orthogonal joining.
- make_figure.py: reproducible illustrative figure (Python 3, NumPy, Matplotlib), not a computational certificate.
- build_reader.py and reader.css: source-to-native-MathML reader generator and styles (Python 3, Pandoc, lxml); generated HTML is in the reading directory.
- card.json and citation.bib: public metadata.

To regenerate, run `python3 make_figure.py` followed by `pdflatex paper.tex`
two or three times, then `python3 build_reader.py` from the directory with
`paper.aux`. References point to open or published literature only.
