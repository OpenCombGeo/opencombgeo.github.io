# Finite maximal equilateral sets in Hilbert max-products

This article contains full analytic proofs of the cylinder formula, the finite-dimensional-summand threshold, and the sixteen-point construction in the max-product of two Hilbert spaces. The sixteen points remain maximal in every pair of larger Hilbert spaces. Minimum maximal cardinality is different from maximum equilateral cardinality.

## Reproducing the exact data and documents

1. See `verification/README.md`. The included pure-Python rational checker tests the coordinates and the invariant of the weighted product table. Its expected output and checksums are provided, both unpacked and in the standalone `finite-maximal-equilateral-sets-in-hilbert-max-products.zip`. No network, packages, approximate coordinates or solver are needed for this check.
2. Run `python3 make_figure.py` with NumPy and Matplotlib to generate the PDF and PNG illustrations. The planar diagram uses outer radius 0.55 and inner radius 0.45; the table uses the exact six pairs in the proof.
3. With TeX Live including AMS, Latin Modern and Hyperref, run `pdflatex -no-shell-escape paper.tex` twice, or until references stabilize. The project style is included.
4. Run `python3 build_reader.py` with Pandoc and Python lxml installed. It reads the same TeX and auxiliary labels to generate the native MathML reader and BibTeX entry. The reader uses the site's shared typography and Notes link.

The two `integration/` sidecars bind card typography and Notes extracts to the exact sources. `SHA256SUMS.txt` and `release-manifest.json` identify the complete package.

