# Sharp high-rate bounds and dual covering radii of linear anticodes

Alexander Tolmachev, 27 December 2026.

All results are analytical. The figure illustrates the normalized length bounds and their ranges of exact attainment, rather than a computational certificate.

- `paper.tex` with `opencombgeo-journal.sty` contains the complete proof and PDF source.
- Run `python3 figure.py` (NumPy and Matplotlib required) to recreate the illustration. Compile `pdflatex paper.tex` twice with TeX Live and the journal-style dependencies.
- `citation.bib` contains the standalone citation.
- `build_reader.py` generates the native-MathML reading edition within the supplied site layout using Python 3, Pandoc, and lxml.
