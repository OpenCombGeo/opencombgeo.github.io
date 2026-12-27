# When opposite orthants cannot be balanced

This English article contains complete analytic proofs, including the explicit projected Cartan cubic for the three-cut obstruction and its four-dimensional algebraic converse. It distinguishes exact equality for independent oblique cuts from a uniform discrepancy for orthogonal cuts. No numerical experiment, dataset, or computer-assisted proof is required.

## Reproducing the PDF, figure and mathematical reader

1. Run `python3 make_figure.py` with Matplotlib installed. This writes the PDF and PNG of the two explanatory panels. The left panel gives a four-cell distribution; the right panel plots explicit numbers of conditions and parameters, not experimental data.
2. With a standard TeX Live installation including AMS, Latin Modern and Hyperref, run `pdflatex -no-shell-escape paper.tex` twice, or until references stabilize. The local project style and figure are included.
3. Run `python3 build_reader.py` with Pandoc and Python lxml installed. The script uses the same TeX and labels to create the native MathML reader and BibTeX entry. The published reader uses the site's shared typography and Notes navigation.

The JSON sidecars in `integration/` bind the Notes extracts and card typography to these exact materials. File checksums are listed in `SHA256SUMS.txt` and `release-manifest.json`.

