# Contact deficits in locally separable packings and graphs with nonacute incident angles

Alexander Tolmachev, 27 December 2026.

The article establishes a dimension-explicit lower bound for the deficit in edge count of finite graph realizations with nonacute incident angles, the stronger degree-sequence inequality, and its application to locally separable ball packings. The proof uses a prescribed-volume convex subdivision of a target ball and a local imbalance estimate. It does not assert an optimal deficit coefficient, equality of the locally and totally separable extremal contact numbers, or full lattice optimality.

## Reproduction

- Run pdflatex -halt-on-error paper.tex twice using standard LaTeX, Latin Modern, AMS and hyperref packages. Complete sources: paper.tex, opencombgeo-journal.sty, figure-1.pdf.
- Run python3 make_figure.py (NumPy and Matplotlib) to regenerate the illustrative planar cross and its exact equal-area convex target cells. The figure is illustrative and not a numerical certificate.
- Run python3 build_reader.py (Pandoc and lxml), after compiling TeX to obtain aux labels, to generate the full native-MathML reader and citation.
- The mathematical card and exact reader-bound Notes excerpts are in card.json and integration/.
- Collection paths: preprints/contact-deficits-locally-separable-transport.pdf, reading/contact-deficits-locally-separable-transport/, papers/contact-deficits-locally-separable-transport/.
- Verify the artifact payload using sha256sum -c SHA256SUMS.txt.
