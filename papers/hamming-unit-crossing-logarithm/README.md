# The logarithmic unit-distance crossing penalty for ternary Hamming graphs

A spectral–moment lower bound for regular triangle-decomposed graphs yields the missing logarithmic factor in the unit-distance crossing number of ternary Hamming graphs. A local overlap lemma and the same moment inequality also give a uniform per-coordinate crossing lower bound, resolving Conjectures 1 and 2 of Silva Filho and Pegg for strict faithful drawings and d≥2. The total lower bound does not require the Minkowski classification, unlike the directional conclusion. Their upper bound and ordinary crossing order are prior; no optimal leading constant or exact small-case value is claimed.

Build the PDF and native MathML reading edition:

```sh
python3 make_figure.py
pdflatex -halt-on-error -interaction=nonstopmode paper.tex
pdflatex -halt-on-error -interaction=nonstopmode paper.tex
python3 build_reader.py
```

The reproducible figure requires NumPy and Matplotlib; the reader requires Pandoc and lxml. The figure illustrates the crossing charge for two congruent overlapping triangles. All proofs are analytical.
