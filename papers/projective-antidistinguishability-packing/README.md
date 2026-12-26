# Exact asymptotic packing of non-antidistinguishable projective codes

An exact leading-constant theorem for the fixed-dimensional projective packing problem associated with non-antidistinguishability, answering Eriksson's December 2026 Open Problem 3 and establishing the real counterpart. The strict projective-volume maximum and a compactness argument for varying witness ellipsoids give the exact constants and asymptotic spectral and distributional rigidity. The dual normal form, two-dimensional constants, and fixed-body best-packing theorem are previous results.

Build the PDF and native MathML reading edition:

```sh
python3 make_figure.py
pdflatex -halt-on-error -interaction=nonstopmode paper.tex
pdflatex -halt-on-error -interaction=nonstopmode paper.tex
python3 build_reader.py
```

The reproducible figure requires NumPy and Matplotlib; the reader requires Pandoc and lxml. The figure illustrates the equal-trace projective-volume comparison. All proofs are analytical.
