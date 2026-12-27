# Sharp fixed-lattice bounds between packing and covering deficits

The paper answers the lattice analogue requested by Prosanov, giving
two density-deficit inequalities without changing prescribed centers.
It treats arbitrary multiplicity and extends to periodic arrangements
with finitely many lattice cosets. The exponent is sharp for fixed
lattices in both directions. The proof is entirely analytical.

## Files
- paper.tex: complete LaTeX source.
- opencombgeo-journal.sty: shared typesetting style.
- figure-1.pdf and figure-1.png: geometric illustration.
- make_figure.py: reproducible illustration of two planar examples
  (Python 3, NumPy, Matplotlib), not a computational certificate.
- build_reader.py and reader.css: source-to-native-MathML reader
  generator and styles (Python 3, lxml, Pandoc); generated HTML is in
  the reading directory.
- card.json and citation.bib: public metadata.

Run python3 make_figure.py, followed by pdflatex paper.tex twice or
three times with a standard LaTeX installation. Run python3
build_reader.py from the directory containing the generated paper.aux
to reproduce the HTML reader and bibliography. The references in the
paper link to the public primary sources.
