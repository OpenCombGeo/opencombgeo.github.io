# Complete affine nets with only two-point lines

Alexander Tolmachev, 27 December 2026.

An explicit cyclic quadratic switching construction gives complete affine nets
with all lines of the minimum size two, for every prime power q >= 3 and every
D >= 3 (impossible for D = 2). The number of classical parallel classes changed
is at most Dq and at least D+q−1 for any such construction. Earlier nonclassical
nets and counterexamples to the symmetric-subnet conjecture are credited. The
exact contents of Mavron's 1984 paper could not be compared. The construction
at q = 3, D = 3 belongs to the previously enumerated designs. No claim concerns
orthogoval classical affine spaces or unrestricted frameproof code optimality.

- `paper.tex` and `opencombgeo-journal.sty`: self-contained LaTeX source
  (compile twice with `pdflatex paper.tex`).
- `figure.py` and `figure-1.png`: exact F_5 shear illustration (Python 3,
  NumPy and Matplotlib); no computation is used in the proof.
- `build_reader.py` and `reader.css`: native-MathML reading edition generated
  from the same source with Pandoc and lxml.
- `card.json` and `citation.bib`: publication metadata and standalone citation.
