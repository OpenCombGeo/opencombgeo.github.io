# The structure of lattice polytopes of maximal covering radius

This analytic paper proves the recursive fiber structure, tightness, reflexivity, normalized volume bound and sharp combinatorial bounds for arbitrary extremal non-hollow lattice polytopes, extending the earlier public simplex article. It provides a finite recursive equality criterion and a five-dimensional example not affinely decomposable as a free sum of simplices. It credits the previously established numerical bound and earlier equality counterexamples.

- paper.tex and opencombgeo-journal.sty: complete LaTeX source.
- paper.pdf: dated manuscript.
- figure-1.pdf and figure-1.png: vector and raster versions of the explanatory schematic.
- make_figure.py: reproducible illustrative figure generation (Python 3, matplotlib, NumPy).
- build_reader.py and reader.css: native MathML reader generation from the same source, using Pandoc 2.17 or newer and lxml; run after compiling LaTeX twice to provide the reference labels.
- card.json and citation.bib: public metadata and citation.

The proof is analytic and uses no computational certificate or private input. The recursive decision criterion is proved, not implemented as a numerical search. To reproduce the PDF, run python3 make_figure.py (optional, since the figure is included), followed by pdflatex paper.tex twice. To create the reading edition, run python3 build_reader.py after the PDF compilation.
