# Exponential lower bounds for rational designs on two- and three-spheres

An analytical divisibility argument gives explicit exponential cardinality lower bounds for rational spherical designs on S² and S³, resolving the polynomial-growth part of Misawa–Sawa–Špiranec's Problem 5.8(ii) for ambient dimensions three and four. The proof uses a factorial polynomial, elementary parity restrictions and spherical moments. It does not assert optimal growth rates, an exponential upper bound, or results for ambient dimensions at least five.

Build the PDF and native MathML reading edition:

```sh
python3 make_figure.py
pdflatex -halt-on-error -interaction=nonstopmode paper.tex
pdflatex -halt-on-error -interaction=nonstopmode paper.tex
python3 build_reader.py
```

The reproducible figure requires Matplotlib and Python 3.10+; the reader requires Pandoc and lxml. The figure plots the exact integer divisibility exponent formulas of the theorem, with dashed asymptotic reference slopes. The proof is entirely analytical and uses no computational certificate.
