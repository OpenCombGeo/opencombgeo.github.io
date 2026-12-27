# Facet growth and the degree ratio of symmetric edge polytopes

This paper determines the extremal facet growth rate for unweighted graph symmetric edge polytopes as the minimum degree tends to infinity under a bound on the degree ratio. It also gives a finite bound for regular graphs and the total count for logarithmically dense random graphs. The proofs are combinatorial and probabilistic; neither an experiment nor a computational certificate is required.

## Reproducing the materials

1. Run `python3 make_figure.py` with NumPy and Matplotlib. The graph on the left plots the two explicit rate formulas. The right-hand drawing is one height assignment on the extremal join construction.
2. With pdfLaTeX, Latin Modern and standard AMS, graphics and hyperlink packages, run `pdflatex -no-shell-escape paper.tex` twice, keeping the style and the PDF figure beside the source.
3. Run `python3 build_reader.py` with Pandoc and Python lxml installed. Cross-references and native mathematical annotations are generated from the same source. The published site supplies the shared typography and reader script.

The integration sidecars bind card typography and Notes excerpts to these accepted materials. The manifest and checksum list bind the publication files.

