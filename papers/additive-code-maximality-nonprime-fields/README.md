# Extendable but additively maximal codes over nonprime fields

Alexander Tolmachev, 27 December 2026.

All mathematical results are proved analytically. The figure illustrates the integral incidence balancing, rather than numerical evidence.

- `paper.tex` with `opencombgeo-journal.sty` contains the complete proof and PDF source.
- Run `python3 figure.py` (Matplotlib required) to recreate the illustration. Compile `pdflatex paper.tex` twice with TeX Live and the journal-style dependencies.
- `citation.bib` contains the standalone citation.
- `build_reader.py` generates the native-MathML reading edition within the supplied site layout using Python 3, Pandoc, and lxml.
