# The growth threshold for slightly obtuse point sets

Alexander Tolmachev · 27 December 2026

This analytic paper proves a sharp threshold for a polynomial bound on the logarithm of the maximum cardinality of a point set whose angles may be slightly obtuse. The comparison with nearly orthogonal lines uses a small amount of angular slack; equality of asymptotic rates is not asserted at right discontinuities. The separate normal-cone estimate applies only below the convex-position threshold stated in the paper. No numerical experiment underlies the proof.

## Reproducing the materials

1. Run `python3 make_figure.py` with Matplotlib to draw the two angles used in the tree estimate. The vector PDF and the PNG for the reader are included.
2. Run `pdflatex -halt-on-error paper.tex` twice, until references stabilize. Standard TeX Live with Latin Modern, AMS and microtype suffices. The publication stylesheet is supplied.
3. Run `python3 build_reader.py` with Pandoc and Python lxml to reproduce the native-MathML reader and BibTeX from this manuscript and its auxiliary file.
4. Integration paths are `preprints/growth-threshold-for-slightly-obtuse-point-sets.pdf` for the supplied PDF, `reading/growth-threshold-for-slightly-obtuse-point-sets/` for the reader and its PNG, and `papers/growth-threshold-for-slightly-obtuse-point-sets/` for the reproducibility materials. The reader calls the standard site math CSS and small-screen display script. The two files under `integration/` contain checked card spans and exact reader-derived overview excerpts. Merge the new keys into the corresponding site catalogs. Nothing in this package deploys the site.
