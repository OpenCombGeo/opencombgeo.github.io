# Metric entropy and exceptional directions of convex shadow boundaries

Alexander Tolmachev, 26 December 2026.

The article proves all-scale angular collar entropy bounds and an exceptional-direction dimension estimate, with integer sharpness for the cube. It explicitly distinguishes the earlier results on individual convex supporting-flat contacts and on ordinary shadows of Hausdorff dimension zero or one. The proofs are analytical; no numerical certification is needed.

Build the figure, PDF and MathML reading edition:

~~~sh
python3 make_figure.py
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
python3 build_reader.py
~~~

The figure generator uses NumPy and Matplotlib; the reader generator uses Pandoc and lxml. The figure illustrates the normal collar and its lift to an outer parallel body. The article citation is in citation.bib.
