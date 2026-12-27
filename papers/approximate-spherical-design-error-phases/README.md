# Sharp error ranges for approximate spherical designs

Alexander Tolmachev, 27 December 2026.

All mathematical bounds and constructions are proved analytically; the schematic shows the exponents in the proved estimates at a fixed strength, and is not a computational certificate. The finite code is specified by a parity-check construction over a power-of-two field, with no search.

- `paper.tex` and `opencombgeo-journal.sty` are the PDF source.
- Run `python3 figure.py` (Matplotlib required) to recreate the schematic. Compile `pdflatex paper.tex` twice with TeX Live and the journal-style dependencies.
- `citation.bib` contains the standalone citation.
- `build_reader.py` generates the native-MathML reading edition within the supplied site layout using Python 3, Pandoc, and lxml.
