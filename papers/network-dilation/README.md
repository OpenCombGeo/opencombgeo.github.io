# A tangent obstruction to small dilation in plane networks

An analytical lower bound for the universal geometric dilation of finite
point sets. The proof retains the classical shortest surrounding cycles,
introduces a circular tangent interface obstruction, and uses planar
orientation and localization. It does not depend on a disk-packing
theorem. The scope is finite plane networks and their intrinsic metric
at all points including edge interiors, not vertex-only stretch.

## Files
- paper.tex: complete LaTeX source.
- opencombgeo-journal.sty: shared typesetting style.
- figure-1.pdf and figure-1.png: schematic of the shared interfaces and enclosing walk.
- make_figure.py: reproducible illustrative figure (Python 3, NumPy, Matplotlib), not a computational certificate.
- build_reader.py and reader.css: source-to-native-MathML reader generator and styles (Python 3, lxml, Pandoc); generated HTML is in the reading directory.
- card.json and citation.bib: public metadata.

Run python3 make_figure.py, followed by pdflatex paper.tex two or three times
with a standard LaTeX installation. Run python3 build_reader.py from
the directory containing the generated paper.aux to reproduce the HTML
reader and bibliography. The references link to public primary sources.
