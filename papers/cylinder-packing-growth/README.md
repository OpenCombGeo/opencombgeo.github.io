# The order of the cylinder-packing constant in high dimensions

Alexander Tolmachev, 26 December 2026.

This note determines the optimal order of the regular-base line-cylinder packing coefficient from Bezdek and Litvak (2016), gives sharp leading asymptotic bounds in cubes for two normalizations, and improves the universal asymptotic lower coefficient using products of polytopes. The proof is analytic and uses no computational certificate.

Build the illustrative figure, PDF and MathML reading edition:

```sh
python3 make_figure.py
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
python3 build_reader.py
```

The figure generator uses NumPy and Matplotlib; the reader generator uses Pandoc and lxml. The figure illustrates the chord construction in a signed two-coordinate slice of the cube. The article citation is in citation.bib.
