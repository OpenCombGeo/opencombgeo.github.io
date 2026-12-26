# The negative-type threshold of the folded Hamming cube

This directory contains a self-contained analytic proof, the TeX source, a reproducible explanatory figure and a native MathML reading edition. Compile with:

```sh
python3 make_figure.py
pdflatex -halt-on-error -interaction=nonstopmode paper.tex
pdflatex -halt-on-error -interaction=nonstopmode paper.tex
python3 build_reader.py
```

The Python scripts use Matplotlib and lxml; the reader also uses Pandoc. The TeX build uses the included journal style and standard LaTeX packages. The figure plots exact binomial ratios that describe the leading spectral terms. It illustrates the analytic proof, which uses no computer-assisted verification. No source or citation from a private repository is required.
