# Long edges and vertex separation in convex polytopes

The paper relates lower bounds for the lengths of the edges to the positions of all vertices. In a normed space it separates each vertex from the hull of the other vertices; in Euclidean space it compares minimum edge length with minimum point separation. This yields an upper bound for edge-antipodal polytopes, exact Euclidean nonsimplex thresholds in the stated ranges, and a strict fixed-dimensional diameter gap in dimensions four and five. The general exponential vertex bound and the six-dimensional limiting diameter remain open. The arguments are analytic; no numerical search or computer certificate is needed.

## Reproducing the materials

1. Run `python3 make_figure.py` with Matplotlib and NumPy to regenerate the PDF figure and its PNG preview. The left panel places the three coordinate neighbors at the unit vectors; the right panel puts a centered regular triangle and a centered unit segment in orthogonal subspaces.
2. With pdfLaTeX, Latin Modern and standard AMS, graphics and hyperlink packages, run `pdflatex -no-shell-escape paper.tex` twice, keeping the style and the PDF figure beside the source.
3. Run `python3 build_reader.py` with Pandoc and Python lxml installed. The script reads the LaTeX source, cross-reference numbers and card metadata and produces the HTML reader with native MathML and the citation file. The site supplies its shared typography and reader script.

The two integration sidecars bind card typography and Notes excerpts to the accepted materials. The manifest and checksum list bind the publication files.
