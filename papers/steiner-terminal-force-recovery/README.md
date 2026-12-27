# Terminal-force recovery and generic uniqueness of Euclidean Steiner networks

Alexander Tolmachev, 27 December 2026.

The article establishes generic recovery of stationary reduced weighted forest types by their terminal forces, using a local arbitrary-degree force perturbation. For every fixed finite signed mass vector and 0<p<1 in R^d with d≥3, the reduced Gilbert–Steiner minimizer is unique outside a semialgebraic exceptional set of position configurations of codimension at least one. For the ordinary Steiner problem the exact global ambiguity dimension is dn−1 for n≥4; the December 21 proposed upper bound announced on Teplitskaya's public poster is credited. There is no claim to a first ordinary upper-bound result, a nongeneric codirectedness theorem, or arbitrary varying-boundary or planar weighted uniqueness.

## Reproduction

- Run pdflatex -halt-on-error paper.tex twice using standard LaTeX, Latin Modern, AMS and hyperref packages. Complete sources: paper.tex, opencombgeo-journal.sty, figure-1.pdf.
- Run python3 make_figure.py (Matplotlib and NumPy) to reproduce the schematic figure. The proof is analytic and uses no numerical certificate.
- Run python3 build_reader.py (Pandoc and lxml), after compiling TeX to obtain aux labels, to generate the full native-MathML reading edition and citation.
- The reviewed card and current reader-bound Notes excerpts are in card.json and integration/.
- Collection paths: preprints/steiner-terminal-force-recovery.pdf, reading/steiner-terminal-force-recovery/, papers/steiner-terminal-force-recovery/.
- Verify the artifact payload using sha256sum -c SHA256SUMS.txt.
