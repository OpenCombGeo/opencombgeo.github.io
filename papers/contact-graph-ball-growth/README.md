# Sharp growth of balls in contact graphs of translative packings

Alexander Tolmachev, 27 December 2026.

The article establishes the exact leading coefficient of the maximum radius-n graph ball of arbitrary translative packings of every convex body, with a dimension-uniform polynomial error. The proof uses the equivalent normed-space center packing and connects dense local blocks via fixed boundary points and a compact translation minimization. Narrow angular sectors provide exactly unit-length contact paths of nearly radial total length. The planar leading equivalent was previously announced by Golovanov; the theorem proves the all-dimensional, all-convex-translative density law, not an optimal error coefficient or an improvement of any ordinary packing density.

## Files and reproduction

- The complete LaTeX source inputs are paper.tex, opencombgeo-journal.sty and figure-1.pdf. Run pdflatex -halt-on-error paper.tex twice using standard LaTeX, Latin Modern, AMS and hyperref packages.
- Run python3 make_figure.py (NumPy and Matplotlib) to regenerate Figure 1. Its left panel is a concrete planar block illustration; the right panel is a schematic grid in one angular sector. Neither panel is used as a computational certificate.
- The proof is entirely analytic. No solver, numerical proof, external data, or machine-verification archive is required.
- After the TeX passes, run python3 build_reader.py (Pandoc and lxml) to build the complete native-MathML reader index.html and citation.bib.
- The public card and exact reader-bound result-overview excerpts are in card.json and integration/.
- Collection paths: preprints/contact-graph-ball-growth.pdf, reading/contact-graph-ball-growth/, papers/contact-graph-ball-growth/.
- Verify file integrity with sha256sum -c SHA256SUMS.txt.
