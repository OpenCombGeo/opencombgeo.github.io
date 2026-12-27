# Sharp dimension-free degrees of Steiner minimal trees for p near one

The paper proves a linear universal upper bound on the degrees of Steiner
minimal trees in smooth ℓp spaces for conjugate exponent q≥3, and
an exact dimension-free threshold for q≥10000, at both terminals and
Steiner vertices. It credits Swanepoel's existing simplex construction
and pair test; the sharp converse is new. The proof is analytical.

## Files
- paper.tex: complete LaTeX source.
- opencombgeo-journal.sty: shared typesetting style.
- figure-1.pdf and figure-1.png: one-spike matrix and limiting pair test illustration.
- make_figure.py: reproducible illustration (Python 3, NumPy, Matplotlib), not a computational certificate.
- build_reader.py and reader.css: source-to-native-MathML reader generator and styles (Python 3, lxml, Pandoc); generated HTML is in the reading directory.
- card.json and citation.bib: public metadata.

Run python3 make_figure.py, followed by pdflatex paper.tex two or three times
with a standard LaTeX installation. Run python3 build_reader.py from
the directory containing the generated paper.aux to reproduce the HTML
reader and bibliography. The references link to public primary sources.

