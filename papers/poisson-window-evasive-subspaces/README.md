# Poisson laws for evasive subspaces over finite fields

Alexander Tolmachev, 27 December 2026.

The theorem is analytic; no finite-field computation or simulation is used in the proof. The figure plots the exact limiting probabilities.

- `paper.tex` and `opencombgeo-journal.sty` are the PDF source.
- Run `python3 figure.py` (Matplotlib required) to reproduce the plot, then compile `pdflatex paper.tex` twice from this directory using TeX Live with the journal-style dependencies.
- `citation.bib` contains the standalone citation.
- `build_reader.py` generates the native-MathML reading edition within the supplied site layout, using Python 3, Pandoc, and lxml.

