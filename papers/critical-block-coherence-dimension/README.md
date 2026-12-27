# Sharp dimension thresholds at critical block coherence

Alexander Tolmachev, 27 December 2026.

All mathematical bounds and constructions are proved analytically. The figure illustrates the exact dimension thresholds; it is not a computational certificate or an assumption of the proof.

- `paper.tex` and `opencombgeo-journal.sty` are the PDF source.
- Run `python3 figure.py` (Matplotlib required) to recreate the figure. Compile `pdflatex paper.tex` twice with TeX Live and the journal-style dependencies.
- `citation.bib` contains the standalone citation.
- `build_reader.py` generates the native-MathML reading edition within the supplied site layout using Python 3, Pandoc, and lxml.
