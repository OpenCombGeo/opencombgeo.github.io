# The size of nearly k-distance sets in fixed dimension

Alexander Tolmachev · 27 December 2026

This paper determines the exact maximum for each fixed dimension and all sufficiently large numbers of narrow distance bands. The proof is analytic and uses no computer search or numerical certificate. Its threshold may depend on the dimension. The scope does not include unrestricted joint growth of dimension and number of bands.

## Reproducing the materials

1. Run `python3 make_figure.py` (Matplotlib and NumPy) to reproduce the schematic in PDF and PNG format. It depicts the geometry of the proof, not data used by the proof.
2. Run `pdflatex -halt-on-error paper.tex` twice, until references stabilize. Standard TeX Live with Latin Modern, AMS and microtype suffices. The publication stylesheet is supplied.
3. Run `python3 build_reader.py` (Pandoc and Python lxml) to reproduce the standalone native-MathML reader and BibTeX from this same paper and its auxiliary file.
4. The deployment destinations are `preprints/fixed-dimension-nearly-k-distance-product.pdf` for the supplied PDF, `reading/fixed-dimension-nearly-k-distance-product/` for the reader and its PNG, and `papers/fixed-dimension-nearly-k-distance-product/` for the reproducibility materials. The reader calls the standard site math CSS and small-screen display script. The two files under `integration/` contain checked card spans and exact reader-derived overview excerpts. Merge the new keys into the corresponding site catalogs. Nothing in this package deploys the site.
