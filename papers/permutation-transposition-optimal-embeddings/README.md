# Optimal embeddings of the permutation transposition metric

This directory contains a self-contained analytic proof, the TeX source, a reproducible explanatory figure, and a native MathML reading edition. Compile with:

```sh
python3 make_figure.py
pdflatex -halt-on-error -interaction=nonstopmode paper.tex
pdflatex -halt-on-error -interaction=nonstopmode paper.tex
python3 build_reader.py
```

The Python scripts use Matplotlib and lxml; the reader also uses Pandoc. The TeX build uses the included journal style and standard LaTeX packages. The figure illustrates two extremal types of permutation differences and is not a computer-assisted proof. All cited works are independently accessible; no private repository content is required.
