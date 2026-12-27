# Exact Helly and Hadwiger numbers for line transversals to balls

The proof is analytical. It uses no numerical search or machine certificate. The geometric inputs, homological multinerve theorem and earlier lower construction are cited in the text. All references are open literature or the publicly released collection.

## Reproducing the documents

1. Run _python3 make_figure.py_ with Matplotlib installed. This writes the PDF and PNG figure. The disk centers in its left panel are, from left to right, (−5,0), (0,±1.002), and (5,0), all of radius one; the line directions make angles of plus and minus ten degrees with the horizontal. The right panel is a schematic of the intersection of two sets.
2. Run _pdflatex -no-shell-escape paper.tex_ twice with pdfLaTeX, Latin Modern and standard AMS, color and graphics packages. Keep the included journal style and figure PDF beside the source.
3. Run _python3 build_reader.py_ with Pandoc and Python lxml installed. It builds the native-MathML HTML reader and the BibTeX citation from the manuscript. The reader uses the shared website typography and reading script.

The integration sidecars identify the vetted Notes excerpts and literal card formulas. The release manifest and SHA256SUMS.txt bind the exact publication payload.
