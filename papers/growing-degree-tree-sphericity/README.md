# Geometric embeddings of trees with growing maximum degree

A sharp-order solution to Problem 1.6 of Altschuler, Dodos, Tikhomirov and Tyros. The worst-case dimension scale is uniform in the degree bound and the norm. The proof uses an application of sharp Young inequality, followed by the previously established path local lemma and Gaussian perturbation framework. The lower packing argument is classical, and the individual-tree cubicity theorem already gives the threshold order for the maximum norm.

Build the PDF, figure, and native MathML reading edition:

```sh
python3 make_figure.py
pdflatex -halt-on-error -interaction=nonstopmode paper.tex
pdflatex -halt-on-error -interaction=nonstopmode paper.tex
python3 build_reader.py
```

The reproducible figure uses NumPy and Matplotlib. The reader uses Pandoc and lxml. No numerical computations are required for the proof.
