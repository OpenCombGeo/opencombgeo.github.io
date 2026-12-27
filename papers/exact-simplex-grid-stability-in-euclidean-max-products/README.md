# Exact simplex-grid stability in Euclidean max products

This paper proves that almost every point of a nearly extremal equilateral set in a Euclidean maximum product belongs exactly to a single grid of regular unit simplices. The exception bound is linear in the cardinality deficit and independent of the number of blocks when their dimensions are bounded. The proof is analytic; no computation or external data is required.

## Reproducing the materials

1. Run `python3 make_figure.py` with Matplotlib installed to regenerate the PDF and PNG diagrams of the vacancy argument.
2. Run `pdflatex -no-shell-escape paper.tex` twice, or until references stabilize. The source includes the project style and figure; standard AMS and hyperlink packages and Latin Modern fonts are required.
3. Run `python3 build_reader.py` with Pandoc and Python lxml installed. The self-contained HTML reader includes native MathML derived from the same manuscript; in the published site it also uses the shared visual styles and navigation.

The accompanying integration sidecars bind card typography and Notes excerpts to precisely these materials. SHA256SUMS.txt and release-manifest.json record their checksums.
