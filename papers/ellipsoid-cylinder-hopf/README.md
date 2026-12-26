# Cylindrical covering infima of ellipsoids via Hopf fibrations

Alexander Tolmachev, 26 December 2026.

The surface measure lower bound for finite cylindrical coverings is sharp in the quaternionic and octonionic families and their stated hyperplane restrictions. The two-cylinder construction contradicts the Ellipsoid Conjecture whenever the base and axis dimensions are both at least three. The proofs are analytical and do not require numerical certification.

Build the figure, PDF and MathML reading edition:

~~~sh
python3 make_figure.py
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
python3 build_reader.py
~~~

The figure generator uses NumPy and Matplotlib; the reader generator uses Pandoc and lxml. The figure illustrates the exact two-cylinder covering condition. The article citation is in citation.bib.
