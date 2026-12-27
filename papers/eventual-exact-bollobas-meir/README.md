# The Bollobás–Meir constants in sufficiently high dimensions

Alexander Tolmachev, 27 December 2026.

This article establishes the exact eventual unit-cube constants for Hamiltonian path and tour costs, with strictness outside the opposite-corner pair. Spanning tree and perfect matching bounds and all larger real exponents follow. The proof uses the published uniform negligible-remainder theorem of Gordeev, plus an exact absorption argument. There is no determination of the first valid dimension or of the remaining low-dimensional cases.

## Reproduction

- Run pdflatex -halt-on-error paper.tex twice using standard LaTeX, Latin Modern, AMS and hyperref packages. Complete sources: paper.tex, opencombgeo-journal.sty, figure-1.pdf.
- Run python3 make_figure.py (Matplotlib and NumPy) to reproduce the schematic path-rotation figure. No numerical certificate is required for the analytical proof.
- Run python3 build_reader.py (Pandoc and lxml), after compiling TeX to obtain aux labels, to generate the full native-MathML reading edition and citation.
- The reviewed card and reader-bound Notes excerpts are in card.json and integration/.
- Collection paths: preprints/eventual-exact-bollobas-meir.pdf, reading/eventual-exact-bollobas-meir/, papers/eventual-exact-bollobas-meir/.
- Verify the artifact payload using sha256sum -c SHA256SUMS.txt.
