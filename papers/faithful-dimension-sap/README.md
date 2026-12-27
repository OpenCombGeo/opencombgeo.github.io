# Sharp faithful unit-distance dimensions for sparse graphs

Alexander Tolmachev, 27 December 2026.

This paper determines the worst faithful Euclidean unit-distance dimension as d+1 for graphs of maximum degree d≥3, and 2k−1 for k-degenerate graphs with k≥3. It proves regular realizability in the corresponding dimensions. The first result uses a geometric transfer of Hall's 2026 matrix theorem, with an explicit repair of repeated positions. The second uses a two-stage spherical and Euclidean construction. The lower obstructions are credited to Alon and Kupavskii. The paper also gives the leading asymptotic term of the general faithful edge threshold and a partial bound for the faithful distance Ramsey dimension. It does not improve Hall's or Mitchell's matrix theorems, determine the exact general edge threshold or Ramsey asymptotic, or settle the dimension-three question for 2-degenerate graphs.

## Files
- paper.tex, opencombgeo-journal.sty: complete LaTeX proof.
- make_figure.py, figure-1.pdf, figure-1.png: schematic illustration of position separation and dimension bounds.
- build_reader.py, reader.css: native MathML article reader and typography.
- card.json, citation.bib: collection card and citation.

The results are analytical, not dependent on numerical calculations. Regenerate the illustration using python3 make_figure.py (Python 3, NumPy and Matplotlib). Compile paper.tex with pdfLaTeX three times with shell escape disabled. Generate the native MathML reader using python3 build_reader.py (Pandoc and lxml); the public shared site assets provide the math typography and reader scripts.
