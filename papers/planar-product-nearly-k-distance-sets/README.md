# The planar product formula for nearly k-distance sets

Alexander Tolmachev · 27 December 2026

This paper proves an eventual exact cardinality for planar narrow-distance-band sets. Its proof is analytic. It gives no effective threshold in the number of bands. The short script checks only the bounded integer table in the section on four, five and six bands; it is not evidence for the asymptotic theorem.

## Reproducing the materials

1. Run `python3 verify_small_cases.py` (Python standard library). It checks all possible integer heights on the edges of a three-center coarse triangle: the unconstrained maxima and the additional cap and injectivity condition for a five-point cluster. It does not enumerate point coordinates.
2. Run `python3 make_figure.py` (Matplotlib) to regenerate the two-panel figure in PDF and PNG format. The supplied drawing illustrates the proof; the columns’ spacing is schematic.
3. Run `pdflatex -halt-on-error paper.tex` twice, until references stabilize. Standard TeX Live with Latin Modern, AMS and microtype suffices. The publication stylesheet is supplied.
4. Run `python3 build_reader.py` (Pandoc and Python lxml) to reproduce the standalone native-MathML reader and BibTeX from this same paper and its auxiliary file.
5. The deployment destinations are `preprints/planar-product-nearly-k-distance-sets.pdf` for the supplied PDF, `reading/planar-product-nearly-k-distance-sets/` for the reader and its PNG, and `papers/planar-product-nearly-k-distance-sets/` for the reproducibility materials. The reader calls the standard site math CSS and small-screen display script. The two files under `integration/` contain the checked card spans and exact reader-derived overview excerpts. Merge the new keys into the corresponding site catalogs. Nothing in this package deploys the site.
