# Stability of covering-extremal spherical two-designs

An exact quantitative stability result for spherical 2-designs near the previous facet-based covering bound, with an explicit gap for nondivisible parameters and a Euclidean matched-point error bound. The exact metric equality characterization is a consequence of known covering and 2-level polytope results, and is proved directly to enable the stability argument. The note also removes the unrestricted covering conjecture assumption from the cross-polytope max–min polarization conclusion within spherical 2-designs, with strict uniqueness under the stated potential assumptions. It makes no claim for unrestricted covering or polarization or sharp stability constants.

Build the PDF and native MathML reading edition:

```sh
python3 make_figure.py
pdflatex -halt-on-error -interaction=nonstopmode paper.tex
pdflatex -halt-on-error -interaction=nonstopmode paper.tex
python3 build_reader.py
```

The reproducible figure requires NumPy and Matplotlib; the reader requires Pandoc and lxml. The figure illustrates the exact normalized facet-functional incidence matrix for n=6, k=3; the proof is entirely analytical.
