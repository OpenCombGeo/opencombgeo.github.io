# The radius profile of four balls

This paper describes the closed set of feasible radius vectors for four fixed centers in real Banach spaces with the three-ball intersection property. It also identifies the exact universal budget for four prescribed radii, including the case when some radii are held fixed. The fixed-center statement is in general an infimum; the universal guarantee includes equality. All proofs are analytic. No computational certificate or random experiment is needed.

## Reproducing the materials

1. Run `python3 make_figure.py` with Matplotlib installed. This draws the half-plane of guaranteed allocations for two adjustable unit balls and the exact scale-dependent error for three markers. It produces both the PDF figure and the PNG preview.
2. With pdfLaTeX, Latin Modern and standard AMS, graphics and hyperlink packages, run `pdflatex -no-shell-escape paper.tex` twice, keeping the style and the PDF figure beside the source.
3. Run `python3 build_reader.py` with Pandoc and Python lxml installed. The reader uses the article source, cross-reference numbers and metadata. The published site supplies its shared math typography and reader script.

The integration sidecars bind card typography and Notes excerpts to the accepted materials. The manifest and checksum list bind the publication files.
