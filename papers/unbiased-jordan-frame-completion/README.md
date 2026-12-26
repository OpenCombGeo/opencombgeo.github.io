# Completion of mutually unbiased Jordan frames

The source contains a self-contained analytic proof using standard spectral and Peirce facts for Euclidean Jordan algebras. The figure illustrates the decomposition of traceless Hermitian quaternionic matrices in rank four. It is not a computational certificate or an assumed configuration.

To build the PDF and native MathML reading edition:

```sh
python3 make_figure.py
pdflatex -halt-on-error -interaction=nonstopmode paper.tex
pdflatex -halt-on-error -interaction=nonstopmode paper.tex
python3 build_reader.py
```

The Python scripts use Matplotlib and lxml; the HTML conversion uses Pandoc. The TeX build uses the included journal style and standard packages. No code or citations from a private repository are required.
