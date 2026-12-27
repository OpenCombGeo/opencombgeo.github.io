# Sharp cycle rounding in checkerboard tori and seven-dimensional fibered sphere packings

This article proves the exact parity-dependent cycle distance maximum and a convex domination theorem for checkerboard tori D_n of every rank n >= 4, together with the sharp E7 density in the seven-dimensional packing class with fixed D5 fibers and arbitrary torus phases. The periodic equality assertion is a necessary phase and Delaunay-shape condition. The manuscript also gives a direct counterexample to an all-contact reduction in a proposed unrestricted proof, not to the unrestricted density conjecture.

- paper.tex and opencombgeo-journal.sty: complete LaTeX source.
- paper.pdf: dated manuscript.
- figure-1.pdf and figure-1.png: vector and raster versions of the explanatory schematic.
- make_figure.py: reproducible illustrative figure generation (Python 3, matplotlib, NumPy).
- build_reader.py and reader.css: native MathML reader generation from the same source, using Pandoc 2.17 or newer and lxml; run after compiling LaTeX twice to provide the reference labels.
- card.json and citation.bib: public metadata and citation.

The proof is analytic and uses no numerical certificate, external input dataset, or private repository. To reproduce the PDF, run python3 make_figure.py (optional, since the figure is included), followed by pdflatex paper.tex twice. To create the reading edition, run python3 build_reader.py after the PDF compilation.
