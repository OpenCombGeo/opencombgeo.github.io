# Radial colorings and fixed-palette Euclidean Ramsey thresholds

Alexander Tolmachev · 27 December 2026

The paper proves that scalar norm-square obstructions are complete for a fixed finite palette and any family of labeled color patterns on a finite Euclidean configuration of algebraic affine type. The metric may be arbitrary Euclidean. For a minimal affine dependence the scalar problem has one equation; over characteristic-zero fields the paper characterizes exactly when the number of variables is an avoiding palette. Sharp high-dimensional geometric applications include prescribed nonrectangular parallelograms and the unit three-term progression. No least forcing dimension, full avoiding number for every unbalanced circuit, or corresponding assertion for unrestricted affine types is claimed.

## Contents

- The complete LaTeX source is `paper.tex`, with `opencombgeo-journal.sty` and the compiled vector illustration `figure-1.pdf`.
- `verify_example.py` is an exact, standalone checker for the twelve-height example at the end of the paper. It has no third-party dependencies and uses no input file, floating point, network or solver.
- `make_figure.py` creates Figure 1 as PDF and PNG; it uses Python and Matplotlib. The supplied images are sufficient to build the paper without Matplotlib.
- `build_reader.py`, `reader.css`, `figure-1.png`, `card.json`, and `citation.bib` supply the article reader, catalog record and citation. The finished PDF, mathematically marked-up HTML and PNG reader image are in the site's `preprints/` and `reading/fixed-palette-radial-transfer/` directories.
- The release includes integration records for the exact reader passages displayed on the result page and for mathematical spans of the card. The release manifest and `SHA256SUMS.txt` identify every content file.

## Reproduce the finite witness

Run `python3 verify_example.py` with Python 3.8 or later. Expected output:

```
12 heights; 15 pair edges and 21 triple edges.
36 normalized pair-free colorings; monochrome triples -> colorings:
1 -> 3, 2 -> 20, 3 -> 11, 4 -> 2
```

Labels 0 through 11 represent heights j/3. The checker enumerates every set from i+k−2j=6, including pairs caused by repetition. The pair edges split into three rows; avoiding them forces the first three labels of each row to use all colors and the fourth label to repeat the first color. A common color permutation fixes the first row, so enumerating two independent permutations covers all 36 remaining cases. Each gives at least one monochromatic triple. This is a finite **scalar** certificate; the geometric forcing step is proved in the paper. No computation is used in the general theorems.

## Rebuild PDF and HTML

From the article source directory, run `pdflatex -no-shell-escape -halt-on-error paper.tex` twice and then `python3 build_reader.py`. The HTML step needs Pandoc with MathML support and Python lxml. For a complete standalone site preview put the generated PDF and reader at their declared site paths, with the site's existing shared stylesheet and reader script in `assets/`. No private data, auxiliary manuscripts or remote files are needed for compilation.
