# A sharp stabilization threshold for geometric permutations of balls

The proof is analytical; no numerical certificate or external data is required. The same constants work in every dimension at least two. The theorem gives an order of growth, not an optimal constant or an exact finite threshold.

## Reproducing the documents

1. Run `python3 make_figure.py` with Matplotlib. The first panel plots the circular boundaries and three tangent lines from the proof at size ratio 32 so their angles can be distinguished. The second plots the normalized placement intervals for four scales, independently of the ratio in the first panel. The large-family proof uses ratios at least 4096 before treating the compact range separately.
2. Run `pdflatex -no-shell-escape paper.tex` twice, keeping the provided style file and vector figure beside the source. The build uses normal pdfLaTeX, Latin Modern and standard AMS, color, hyperlink and graphics packages.
3. Run `python3 build_reader.py` with Pandoc and Python lxml installed. The native-MathML reader and BibTeX citation are generated from the same manuscript. The reader links to the site's shared typography and reading script.

The integration sidecars record exact local formulas for cards and reviewed Notes excerpts. The manifest and checksum list bind the publication payload.
