# The first face gap for finite metric transportation balls

For strict finite metrics this paper determines the smallest face vector other than that of a star and classifies equality in each positive rank. Separate theorems establish quantitative face bounds for smooth surface and circular realizations, and a cubical comparison for the polar Lipschitz ball under extreme-point deletion. The proofs are analytic and combinatorial. No computational certificate or random experiment is needed.

## Reproducing the materials

1. Run `python3 make_figure.py` with Matplotlib installed. This draws the two exact changes to an additive square carrier and produces a PDF figure and a PNG preview.
2. With pdfLaTeX, Latin Modern and standard AMS, graphics and hyperlink packages, run `pdflatex -no-shell-escape paper.tex` twice, keeping the style and the PDF figure beside the source.
3. Run `python3 build_reader.py` with Pandoc and Python lxml installed. The reader uses the article source, cross-reference numbers and metadata. The published site supplies its shared math typography and reader script.

The integration sidecars bind card typography and Notes excerpts to the accepted materials. The manifest and checksum list bind the publication files.
