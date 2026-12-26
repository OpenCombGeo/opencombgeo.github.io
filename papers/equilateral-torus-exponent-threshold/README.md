# The exponent threshold for equilateral subgroups of a product torus

This directory contains a self-contained analytic proof, the TeX source, a reproducible explanatory figure and a native MathML reading edition. Compile with:

```sh
python3 make_figure.py
pdflatex -halt-on-error -interaction=nonstopmode paper.tex
pdflatex -halt-on-error -interaction=nonstopmode paper.tex
python3 build_reader.py
```

The Python scripts use NumPy, Matplotlib and lxml; the reader also uses Pandoc. The TeX build uses the included journal style and standard LaTeX packages. The figure illustrates the second-primitive moment argument for one example (a=7); the proof is analytic and uses no computer-assisted verification. No source or citation from a private repository is required.
