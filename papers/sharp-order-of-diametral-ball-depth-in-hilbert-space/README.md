# The sharp order of diametral-ball depth in Hilbert space

Complete analytic proof in English. A signed random displacement and a deterministic row-mass iteration prove the universal lower estimate. The finite-field construction for the matching upper estimate is earlier work and is linked in the paper. Neither theorem in this article requires a dataset, numerical optimization, simulation, or executable certificate.

## Reproducing the PDF, figure and mathematical reader

1. Run `python3 make_figure.py` with Matplotlib installed. This writes the PDF and PNG of the explanatory diagram. The three arrows use scalar projections 1, −0.8 and −0.35; the second panel plots the elementary exponent recurrence, not experimental data.
2. With a standard TeX Live installation including AMS, Latin Modern and Hyperref, run `pdflatex -no-shell-escape paper.tex` twice, or until references stabilize. The local project style and figure are included.
3. Run `python3 build_reader.py` with Pandoc and Python lxml installed. The script reads the same TeX and labels to create the native MathML reader and BibTeX entry. The published reader uses the site's shared typography and Notes navigation.

The JSON sidecars in `integration/` bind the Notes extracts and card typography to these exact materials. File checksums are listed in `SHA256SUMS.txt` and `release-manifest.json`.
