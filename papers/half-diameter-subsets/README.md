# The half-diameter subset bound for planar sets of at least 22 points

Alexander Tolmachev · 2026-12-13

The publication sources and figures are here. Compile using pdfLaTeX with a standard TeX Live installation (including AMS packages, Latin Modern, geometry, hyperref, microtype, graphicx and TikZ). Run `pdflatex -no-shell-escape -halt-on-error paper.tex` three times. The ready publication PDF is in `../../preprints/half-diameter-subsets.pdf`.

For the finite certificate components, use Node.js 24 (verified with v24.24.0), without third-party dependencies:

- `node check-28.cjs`: integer 28-point witness.
- `node check-small-orders.cjs`: cyclotomic inequalities and matchings for the smaller orders.
- `node check-tail.cjs`: finite Hall ranges and two thinnings.

The infinite family is analytical; see Sections 3 and 4 of the paper. These scripts check the finite components, not a formalization of the entire proof.
