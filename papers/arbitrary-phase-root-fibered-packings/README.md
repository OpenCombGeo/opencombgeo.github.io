# Sharp density bounds for sphere packings with arbitrary root-lattice phases

The paper proves exact D5 and E6 densities in the respective classes invariant under the fixed A3 and A4 fiber lattices of minimum distance sqrt(2), permits arbitrary continuous phases, and gives necessary periodic equality structure. A general cyclic-distance rounding lemma is established for every A_m root torus. It credits the earlier finite-color reference-triangle certificate and neighboring partial results; it does not claim a solution of unrestricted sphere packing.

- paper.tex and opencombgeo-journal.sty: complete LaTeX source.
- paper.pdf: dated manuscript.
- figure-1.pdf and figure-1.png: vector and raster versions of the explanatory schematic.
- make_figure.py: reproducible illustrative figure generation (Python 3, matplotlib, NumPy).
- build_reader.py and reader.css: native MathML reader generation from the same source, using Pandoc 2.17 or newer and lxml; run after compiling LaTeX twice to provide the reference labels.
- card.json and citation.bib: public metadata and citation.

The proof is analytic and uses no numerical certificate, external input dataset, or private repository. To reproduce the PDF, run python3 make_figure.py (optional, since the figure is included), followed by pdflatex paper.tex twice. To create the reading edition, run python3 build_reader.py after the PDF compilation.
