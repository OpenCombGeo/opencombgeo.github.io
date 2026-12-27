# The cubical threshold for pairwise touching homothets

The article proves a scale-window cardinality bound and sharp cubical rigidity for pairwise touching positive homothets of centrally symmetric convex bodies. It also gives a section-packing estimate for Minkowski arrangements and identifies the planar four-copy scale ratio using the Jung constant. The proof is geometric. No computational certificate is required.

## Reproducing the materials

1. Run `python3 make_figure.py` with NumPy and Matplotlib to regenerate the endpoint hexagon diagram.
2. With pdfLaTeX, Latin Modern and standard AMS, graphics and hyperlink packages, run `pdflatex -no-shell-escape paper.tex` twice (or until references stabilize) using the included style and figure.
3. Run `python3 build_reader.py` with Pandoc and Python lxml installed. The HTML reader derives its native MathML from the same source; the published site supplies shared typography and navigation.

The integration sidecars bind card typography and Notes excerpts to the accepted materials. The manifest and checksum list bind individual files.

