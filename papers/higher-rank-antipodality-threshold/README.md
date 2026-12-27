# A threshold for higher-rank antipodality

Alexander Tolmachev · 27 December 2026

The manuscript proves a sharp threshold for bounded versus unbounded affine excess in higher-rank antipodal configurations. The proofs are analytic. The included figure illustrates the defining Gaussian tail integrals; it is not a computational certificate.

## Reproduction

1. Run `python3 make_figure.py` with NumPy and Matplotlib to generate the figure in vector PDF and PNG.
2. With the supplied figure and journal style next to `paper.tex`, run `pdflatex -halt-on-error paper.tex` twice (or until immutable cross-references stabilize).
3. With Pandoc and Python lxml installed, run `python3 build_reader.py`. The script synchronizes the MathML article with equation and figure numbers from `paper.aux` and generates `index.html` and `citation.bib`.
4. Open `index.html` next to `figure-1.png`. Its surrounding site navigation points to the collection's canonical public paths. The artifact does not contain or require previous manuscripts or private data.
