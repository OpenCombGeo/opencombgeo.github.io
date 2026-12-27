# The optimal exponential rate of maximum-weight-spectrum codes

Alexander Tolmachev, 27 December 2026.

All mathematical results are proved analytically. The figure is a schematic of the modular first-difference argument, rather than a computational certificate.

- `paper.tex` with `opencombgeo-journal.sty` contains the complete proof and PDF source.
- Run `python3 figure.py` (Matplotlib required) to recreate the illustration. Compile `pdflatex paper.tex` twice with TeX Live and the journal-style dependencies.
- `citation.bib` contains the standalone citation.
- `build_reader.py` generates the native-MathML reading edition within the supplied site layout using Python 3, Pandoc, and lxml.
