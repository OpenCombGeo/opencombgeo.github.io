# Counterexamples to three problems on the covering index of convex bodies

Alexander Tolmachev, 26 December 2026.

The article gives negative answers to all three covering-index problems of Bezdek and Khan (2016), including both forms of the Minkowski-sum lower bound. The proofs use a volume rigidity argument, a sharp probability measure for Cartesian products of disks, and an explicit alternating pairing of coordinates. No numerical certification is required.

Build the figure, PDF and MathML reading edition:

~~~sh
python3 make_figure.py
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
python3 build_reader.py
~~~

The figure generator uses NumPy and Matplotlib; the reader generator uses Pandoc and lxml. The figure illustrates the six-dimensional ellipse pairings. The article citation is in citation.bib.
