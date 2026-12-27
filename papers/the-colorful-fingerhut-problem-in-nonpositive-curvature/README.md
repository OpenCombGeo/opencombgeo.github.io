# The colorful Fingerhut problem in nonpositive curvature

A complete analytic proof, in English. The paper establishes the common-center theorem for all maximizers of red–blue transport and the exact radial comparison in constant curvature bounds. Neither the proof nor the extremal examples need a numerical certificate, external dataset, or computer search.

## Reproducing the PDF, figure and reader

1. `python3 make_figure.py` regenerates both versions of the explanatory figure. It requires NumPy and Matplotlib. The hyperbolic arcs are circles orthogonal to the boundary of the Poincaré disk.
2. Run `pdflatex -no-shell-escape paper.tex` twice, or until references stabilize, with a standard TeX Live installation including AMS, Latin Modern and Hyperref. The project style and figure are included.
3. Run `python3 build_reader.py` using Pandoc and Python lxml. This reads the same TeX and its auxiliary labels to generate native MathML, internal references and the bibliographic entry. In the published collection the reader uses the shared styles and navigation.

The sidecars under `integration/` tie the Notes excerpts and card typography to these exact materials. `SHA256SUMS.txt` and `release-manifest.json` give the file checksums.
