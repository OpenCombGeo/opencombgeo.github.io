# Frequent neighbors in geometric permutations of balls

This paper gives an analytical proof. No numerical certificate or external dataset is required. The sharp growth law is for Euclidean balls of arbitrary radii; for general convex sets the conclusion concerns the two conjectures at fixed repetition threshold. The paper does not claim an exact last frequency.

## Reproducing the documents

1. Run `python3 make_figure.py` with Matplotlib. The vector and raster figures depict the offsets of three threshold lists and the nine distinct choices in one selected cell of the construction.
2. Keep the provided style file and vector figure next to `paper.tex` and run `pdflatex -no-shell-escape paper.tex` twice, using normal pdfLaTeX, Latin Modern and standard AMS, hyperlink and graphics packages.
3. Run `python3 build_reader.py` with Pandoc and Python lxml installed. The native-MathML reader and BibTeX citation are generated directly from the manuscript. The reader uses the site's shared typography and reading script.

The integration sidecars contain the approved literal card formulas and the reviewed Notes excerpts. The manifest and checksum list bind all publication files.
