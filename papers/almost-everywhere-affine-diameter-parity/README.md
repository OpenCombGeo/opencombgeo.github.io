# Almost-everywhere parity of affine diameters

Alexander Tolmachev, OpenCombGeo, 27 December 2026.

This package contains the English mathematical manuscript, its PDF, native MathML reader, source, illustration, publication metadata and exact integration sidecars. It is an analytic proof, not a computational certificate. In particular the degree and dimension arguments do not depend on the illustration or on numerical computations.

To reproduce the illustration from source, run python3 make_figure.py with NumPy and Matplotlib installed. This writes figure-1.pdf (TeX illustration) and figure-1.png (reader illustration).
Compile paper.tex twice using pdflatex with the supplied opencombgeo-journal.sty and standard LaTeX fonts/packages. Then run python3 build_reader.py with Pandoc and lxml installed; it uses paper.tex and the auxiliary equation/theorem labels to generate index.html and citation.bib. The public reader references the standard shared OpenCombGeo math-typography stylesheet and math-reading script. SHA256SUMS.txt lists exact final payload digests. The JSON files in integration are exact reader-bound Notes excerpts and reviewed card math spans, not independent mathematical content.
