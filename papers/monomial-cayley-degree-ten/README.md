# Three colors for nonintegral monomial Cayley graphs through degree ten

Alexander Tolmachev, 25 December 2026. Part of OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry.

Davidson's Conjecture 4.3 asks whether the monomial Cayley graph of every nonintegral algebraic parameter of modulus one is three-colorable. The prior theorem established this through degree eight. This note settles the first previously unresolved degree, ten, and gives the exact chromatic number in terms of the parity of the primitive integer minimal polynomial at 1. Its main argument is analytic: a fifth- and tenth-root norm criterion covers the infinite family outside a bounded region. The remaining twelve pairs have explicit periodic characters. The conjecture in degree twelve and above remains open.

## Files and reproduction

- `paper.tex`, `opencombgeo-journal.sty`: manuscript source and common publication style.
- `paper.pdf`: compiled manuscript.
- `verify_tail.py`: standalone standard-library verifier. It enumerates the complete finite parameter box justified in the proof, independently expands all polynomial coefficients, checks the twelve-row table, and verifies all 112 cyclic congruences using integer arithmetic only.
- `figure-1.pdf`, `figure-1.png`, `make_figure.py`: mathematical figure and reproducible generation script (requires NumPy and Matplotlib).
- `index.html`, `reader.css`, `build_reader.py`: native-MathML reading edition; generation requires Pandoc and lxml.
- `card.json`: catalogue metadata.
- `SHA256SUMS`: hashes of the supplied files.

Run `python3 verify_tail.py` from this directory. The expected last line is `12 complete survivor pairs; 112 cyclic equations: PASS`. No SAT, symbolic algebra or optimization package is required. Run `python3 make_figure.py` to recreate the figure, `pdflatex paper.tex` twice to compile the PDF, and `python3 build_reader.py` to recreate the reading edition. The hashes describe the delivered files, not necessarily byte-identical fresh PDF or figure compilations.
