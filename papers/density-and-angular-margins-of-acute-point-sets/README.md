# Density and angular margins of acute point sets

Alexander Tolmachev · 27 December 2026

This paper proves a stronger vanishing deficit for strictly acute Euclidean sets, an exact centered spherical core at the improved density scale for nonobtuse sets, and a local angular-margin bound. It does not show a dimension-independent deficit for arbitrary strictly acute sets. Both proofs are analytic. The chart plots the proved finite-dimensional cap bounds and their limiting curve; it is not used as evidence in the proof.

## Reproducing the materials

1. Run `python3 make_figure.py` with NumPy, SciPy and Matplotlib to generate the chart as a vector PDF and a PNG. It evaluates normalized spherical cap measures through the regularized incomplete beta function and uses its inverse to obtain the cap radius. The script checks normalization, the hemisphere domain and monotonicity of the displayed curves.
2. Run `pdflatex -halt-on-error paper.tex` twice, until references stabilize. Standard TeX Live with Latin Modern, AMS and microtype suffices. The publication stylesheet is supplied.
3. Run `python3 build_reader.py` with Pandoc and Python lxml to reproduce the native-MathML reader and BibTeX from this manuscript and its auxiliary file.
4. Integration paths are `preprints/density-and-angular-margins-of-acute-point-sets.pdf` for the supplied PDF, `reading/density-and-angular-margins-of-acute-point-sets/` for the reader and its PNG, and `papers/density-and-angular-margins-of-acute-point-sets/` for the reproducibility materials. The reader calls the standard site math CSS and small-screen display script. The two files under `integration/` contain checked card spans and exact reader-derived overview excerpts. Merge the new keys into the corresponding site catalogs. Nothing in this package deploys the site.
