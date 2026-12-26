# The treewidth threshold for graphically local embeddings

This note answers Question 2.5 in Jain–Tu (2026) by exhibiting a planar family of treewidth-three constraint graphs with unbounded graphically local Euclidean distortion. It determines the optimal local distortion and target dimension for finite p≥2, and the sharp worst-case asymptotic order at fixed treewidth. The ordinary diamond lower bounds and corresponding inequalities are prior. The exact ℓ₁ local dimension 2^h and its binary construction are credited to Brinkman–Charikar, with a direct endpoint support argument supplied for comparison.

Build the PDF and native MathML reading edition:

```sh
python3 make_figure.py
pdflatex -halt-on-error -interaction=nonstopmode paper.tex
pdflatex -halt-on-error -interaction=nonstopmode paper.tex
python3 build_reader.py
```

The figure requires Matplotlib; the reader requires Pandoc and lxml. The small exact graph checks in the figure generator verify all specified distances for illustrative depths; the proof is analytical and does not rely on the checks.
