# Fractional exponents in weighted covers of the cube by smaller homothets

Alexander Tolmachev, 26 December 2026.

The note classifies exact fractional-exponent equality in Glazyrin's weighted homothet covers of cubes, gives a positive gap for all middle exponents, and proves unique optimal half-cube tilings throughout an interval below each intermediate integer exponent. It uses an analytic proof, with no computational certificate.

Build the illustrative figure, PDF and MathML reading edition:

```sh
python3 make_figure.py
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
python3 build_reader.py
```

The figure generator uses Matplotlib; the reader generator uses Pandoc and lxml. The illustration shows the limiting vertex-box patterns and a slice missed by retained vertex cubes when adjacent sides sum to less than one. The article citation is in citation.bib.
