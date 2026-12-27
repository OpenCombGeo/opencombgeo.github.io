# Third-order sum-free functions in dimension six

Alexander Tolmachev, 27 December 2026.

The proof is analytic conditional on the published complete classification of five-variable APN functions (Brinkmann and Leander, Theorem 5 and Table 3). The small rank calculations are fully reproducible; no new classification or search over six-variable functions is required.

- `paper.tex` and `opencombgeo-journal.sty` are the PDF source.
- `check_invariants.py` transcribes the seven Table 3 representatives with source attribution, checks APN by exact arithmetic, extracts the coefficients by the binary Möbius transform, and checks their leading ranks. Run `python3 check_invariants.py` with Python 3.10+; no external dependencies. It prints seven class summaries and the final pass message.
- `figure.py` reproduces the explanatory diagram using Matplotlib.
- Run `python figure.py` and `pdflatex paper.tex` twice from this directory, using a TeX Live installation with the journal-style dependencies.
- `citation.bib` contains the standalone citation.
- `build_reader.py` generates the native-MathML reading edition within the supplied site layout, using Python, Pandoc, and lxml.

