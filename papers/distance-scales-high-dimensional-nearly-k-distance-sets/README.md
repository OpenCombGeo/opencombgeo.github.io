# Distance scales in high-dimensional nearly k-distance sets

Alexander Tolmachev · 27 December 2026

This paper proves an exact high-dimensional extremal theorem for each prescribed profile of distance scales. Its conclusion is given in terms of ordinary few-distance maxima, not a closed formula for those maxima. The proof is analytic; no exhaustive search, external dataset, or floating-point result is used. The chart depicts the proved profile coefficients, not measured data.

## Reproducing the materials

1. Run `python3 make_figure.py` with Matplotlib to generate the chart as a vector PDF and a PNG for the reader. Each curve is evaluated directly from the finite product in the paper.
2. Run `pdflatex -halt-on-error paper.tex` twice, until references stabilize. Standard TeX Live with Latin Modern, AMS and microtype suffices. The publication stylesheet is supplied.
3. Run `python3 build_reader.py` with Pandoc and Python lxml to reproduce the native-MathML reader and BibTeX from the same corrected manuscript and its auxiliary file.
4. Integration paths are `preprints/distance-scales-high-dimensional-nearly-k-distance-sets.pdf` for the supplied PDF, `reading/distance-scales-high-dimensional-nearly-k-distance-sets/` for the reader and its PNG, and `papers/distance-scales-high-dimensional-nearly-k-distance-sets/` for the reproducibility materials. The reader calls the standard site math CSS and small-screen display script. The two files under `integration/` contain checked card spans and exact reader-derived overview excerpts. Merge the new keys into the corresponding site catalogs. Nothing in this package deploys the site.
