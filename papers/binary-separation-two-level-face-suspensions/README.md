# Binary separation and two-level face suspensions

The paper gives an intrinsic criterion for a face suspension, recognizes the two-level constructions whose top fits by translation inside the base, and classifies the universal bases that are centrally symmetric or have a simple vertex. The graph theorem identifies exactly the trivially perfect graphs among stable-set polytopes. It does not assert a recursive classification for arbitrary nonsymmetric bases. All proofs are analytic; there is no numerical or computer-assisted certificate.

## Reproducing the materials

1. Run `python3 make_figure.py` with Matplotlib installed to regenerate the vector figure and PNG preview. The two panels concern the square with its upper-right vertex lifted one unit.
2. With pdfLaTeX, Latin Modern and standard AMS, graphics and hyperlink packages, run `pdflatex -no-shell-escape paper.tex` twice, keeping the style and the PDF figure beside the source.
3. Run `python3 build_reader.py` with Pandoc and Python lxml installed. The reader is produced from the TeX source, the current cross-reference numbers and the card. The site supplies its shared typography and reader script.

The integration sidecars bind card typography and Notes excerpts to the accepted materials. The manifest and checksum list bind the publication files.
