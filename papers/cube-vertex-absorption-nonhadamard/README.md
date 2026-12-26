# Cube-vertex simplices with optimal absorption in non-Hadamard dimensions

Alexander Tolmachev, 26 December 2026.

An explicit balanced block-matrix construction attains the optimal absorption index under the cube-vertex restriction in infinitely many non-Hadamard dimensions. It gives simultaneous centered and centroid Banach–Mazur equality certificates. The earlier unrestricted finite absorption equalities and the classical cofactor and Hadamard constructions are credited in the text.

Build the figure, PDF and MathML reading edition:

~~~sh
python3 make_figure.py
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
python3 build_reader.py
~~~

The figure generator uses NumPy, SymPy and Matplotlib; the reader generator uses Pandoc and lxml. The proof is analytical; the figure illustrates the exact dimension-nine instance and is not a computational verification of the theorem. The article citation is in `citation.bib`.
