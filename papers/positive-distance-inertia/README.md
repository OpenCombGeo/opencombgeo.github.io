# Minimal obstructions for positive distance inertia

This note determines the maximum positive distance index of any nonnegatively edge-weighted graph with exactly m blocks isomorphic to K(2,3). Each such graph is a minor-minimal obstruction to the class of graphs with universal positive index at most m. It also constructs a sparse two-connected family with unbounded positive distance inertia. The exact block algebra and earlier unrestricted conjecture counterexamples are credited to the prior literature; the new content is the minor-minimality and the cyclic bounded-degree family. The figure generator verifies all distances and the positive subspace Gram certificate for the illustrated 24-vertex graph in integer arithmetic. The general proofs are analytic.

To build the PDF and native MathML reading edition:

```sh
python3 make_figure.py
pdflatex -halt-on-error -interaction=nonstopmode paper.tex
pdflatex -halt-on-error -interaction=nonstopmode paper.tex
python3 build_reader.py
```

The figure requires Matplotlib; the reader requires Pandoc and lxml. All references are to independently accessible public works.
