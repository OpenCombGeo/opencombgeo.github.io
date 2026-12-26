# Diameter partitions of the real projective plane

Alexander Tolmachev · 2026-12-09

The publication sources and figures are here. Compile using pdfLaTeX with a standard TeX Live installation (including AMS packages, Latin Modern, geometry, hyperref, microtype, graphicx, TikZ, booktabs, fvextra and needspace). Run `pdflatex -no-shell-escape -halt-on-error paper.tex` three times. The ready publication PDF is in `../../preprints/real-projective-diameter-partitions.pdf`.

In this directory run `sha256sum -c SHA256SUMS` and `node projective-certificate.js` (tested with Node.js 24.24.0). The authenticated original checker and its original instructions are included. Five exact extreme-ray comparisons certify the specified upper-bound configurations; the lower bounds are proved in the manuscript.
