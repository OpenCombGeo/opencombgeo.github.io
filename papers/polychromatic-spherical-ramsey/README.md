# Polychromatic Ramsey degrees of spherical configurations

Alexander Tolmachev · 27 December 2026

This paper concerns the number of colors on a congruent copy in every *fixed finite* coloring of sufficiently high-dimensional Euclidean space. For algebraic coordinates this degree equals the minimum number of concentric spheres needed to cover the configuration. For spherical configurations the worst-case degree in each affine dimension and cardinality is determined. We also obtain the exact almost-sure degree on higher-dimensional spheres and for rank-one real projectors, under a general criterion using the dimension of quadratic restrictions. The projectors are viewed as points of a Euclidean space, not as the coloring domain. The results are not a classification of individual configurations with arbitrary real coordinates and do not give a dimension uniform over all palette sizes.

## Files

- `paper.tex`, `opencombgeo-journal.sty`, `figure-1.pdf`: complete LaTeX source with its compiled illustration.
- `verify_example.py`: self-contained exact verifier for the optional nine-point example. No input files, floating-point arithmetic, solver, external downloads or third-party libraries are used by this verifier.
- `make_figure.py`: source of Figure 1 (Python 3 and Matplotlib).
- `card.json`, `citation.bib`, `reader.css`, `build_reader.py`, `figure-1.png`: catalog record, citation and HTML-reader sources.
- The ready PDF is at `preprints/polychromatic-spherical-ramsey.pdf` and the ready HTML reader and image are at `reading/polychromatic-spherical-ramsey/` relative to the site root.

## Reproduce the exact example

Run `python3 verify_example.py` using Python 3.8 or later. Expected output:

```
Prime 1000003: 3281 partitions, all ranks 6.
By number of blocks: 1: 1, 2: 255, 3: 3025
```

With the nine rational constants in the section on the extremum and the nine-point example, the stereographic parameters at the auxiliary specialization are rational. The program checks primality and evaluates their six-coordinate rows modulo the prime. Modular inverses are taken only for nonzero denominators. Restricted-growth words enumerate partitions into at most three blocks exactly once. Within each block the first site is chosen as root; subtracting its row from each other row gives the matrix to row-reduce. Rank six modulo the prime proves rank six over the rationals. A nonzero algebraic-function argument in the paper transfers these finitely many minors to a transcendental specialization; at the rational specialization itself the configuration is Ramsey. None of the general theorems requires a computer search.

## Rebuild PDF and reader

From the paper directory, optionally regenerate the illustration using `python3 make_figure.py` (the stored PDF and PNG suffice instead). Run `pdflatex -no-shell-escape -halt-on-error paper.tex` twice, then `python3 build_reader.py`. The latter requires Pandoc with MathML support and Python's lxml; it consumes the LaTeX auxiliary file to match the theorem numbering and references. No network access is needed to compile or run the verifier.
