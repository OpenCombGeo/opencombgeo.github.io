# The missing nine-plane simplex in four dimensions

This directory contains a self-contained analytic proof, the TeX source, a reproducible explanatory figure and a native MathML reading edition. Compile with:

```sh
python3 make_figure.py
pdflatex -halt-on-error -interaction=nonstopmode paper.tex
pdflatex -halt-on-error -interaction=nonstopmode paper.tex
python3 build_reader.py
```

The Python scripts use Matplotlib and lxml; the reader also uses Pandoc. The TeX build uses the included journal style and standard LaTeX packages. The figure illustrates the tensor decomposition and does not constitute a computer-assisted proof. No source or citation from a private repository is required.
