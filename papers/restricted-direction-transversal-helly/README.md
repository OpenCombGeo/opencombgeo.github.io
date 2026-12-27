# A discrete Helly theorem for planar translates with restricted transversal directions

The paper proves a universal test size of eight for common line transversals to finite pairwise disjoint families of translates of a compact planar convex set, with arbitrary allowed line directions. Halman's earlier lower bound seven leaves the exact universal value open between seven and eight.

- paper.tex and opencombgeo-journal.sty: complete LaTeX source.
- paper.pdf: dated manuscript.
- figure-1.pdf and figure-1.png: vector and raster versions of the explanatory schematic.
- make_figure.py: reproducible figure generation (Python 3, matplotlib, NumPy).
- build_reader.py and reader.css: native MathML reader generation from the same source, using Pandoc 2.17 or newer and lxml; run after compiling LaTeX twice to provide the reference labels.
- card.json and citation.bib: public metadata and citation.

The proof is analytic; no numerical certificate, external input dataset, or private repository is required. To reproduce the PDF, run python3 make_figure.py (optional, since the figure is included), followed by pdflatex paper.tex twice. To create the reading edition, run python3 build_reader.py after the PDF compilation.
