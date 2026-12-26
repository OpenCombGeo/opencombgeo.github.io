# Optimal Schubert subspace codes from polynomial graphs

Exact finite-field extremal attainment for arbitrary intersection dimension ℓ in the large-complement regime n−k≥max(k,u), together with a kernel-filtered polynomial graph construction and the exact size of the constructed family for larger pairwise intersection dimension. The fixed-dimension asymptotic exponent follows from prior Ferrers/MRD methods; the disjoint-spread threshold and field-reduction nonoptimality in the stated range also follow from prior constructions. The finite-field improvement over the single-cell lower bound and attainment for general ℓ are the main results. No unrestricted Schubert-code optimum is claimed.

Build the PDF and native MathML reading edition:

```sh
python3 make_figure.py
pdflatex -halt-on-error -interaction=nonstopmode paper.tex
pdflatex -halt-on-error -interaction=nonstopmode paper.tex
python3 build_reader.py
```

The reproducible figure requires Matplotlib; the reader requires Pandoc and lxml. All plotted ratios are derived by exact integer arithmetic from the finite-field formula before the plotting conversion; the proof is entirely analytical.
