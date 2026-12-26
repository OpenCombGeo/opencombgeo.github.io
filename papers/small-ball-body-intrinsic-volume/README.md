# Sharp small-volume intrinsic-volume asymptotics for ball bodies

Alexander Tolmachev, 26 December 2026.

The note obtains exact small-volume leading constants for intrinsic-volume maxima of ball bodies, proves projection estimates and limiting-shape rigidity, and derives first-order minima of the ball-dual intrinsic volumes. The previously known surface and planar cases and the strong-convexity antecedents are explicitly credited. The proof is analytic; no computational certificate is required.

Build the illustrative figure, PDF and MathML reading edition:

```sh
python3 make_figure.py
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
python3 build_reader.py
```

The figure generator uses Matplotlib and NumPy; the reader generator uses Pandoc and lxml. The figure illustrates the meridional geometry of the disk ball hull and its limiting transverse fiber profile. The article citation is in citation.bib.
