# The second-order minimum of polygonal geometric dilation

A sharp dimension-independent second-order asymptotic for the infimum
of geometric dilation of polygons, an exact equilateral theorem for
every order, and a necessary asymptotic mesh condition. The proof is
analytical. The scope is the intrinsic closed polygonal boundary metric
at all boundary points, not dilation of a containing graph or of vertices only.

## Files
- paper.tex: complete LaTeX source.
- opencombgeo-journal.sty: shared typesetting style.
- figure-1.pdf and figure-1.png: sampled half-perimeter chord and half-chord curve.
- make_figure.py: reproducible illustrative figure (Python 3, NumPy, Matplotlib), not a computational certificate.
- build_reader.py and reader.css: source-to-native-MathML reader generator and styles (Python 3, lxml, Pandoc); generated HTML is in the reading directory.
- card.json and citation.bib: public metadata.

Run python3 make_figure.py, followed by pdflatex paper.tex two or three times
with a standard LaTeX installation. Run python3 build_reader.py from
the directory containing the generated paper.aux to reproduce the HTML
reader and bibliography. The references link to public primary sources.
