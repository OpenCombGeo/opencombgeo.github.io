# The sharp reverse isodiametric inequality for planar bisections

Alexander Tolmachev · 2026-12-20

The publication sources and figures are here. Compile using pdfLaTeX with a standard TeX Live installation (including AMS packages, Latin Modern, geometry, hyperref, microtype, graphicx and TikZ). Run `pdflatex -no-shell-escape -halt-on-error paper.tex` three times. The ready publication PDF is in `../../preprints/sharp-reverse-isodiametry-planar-bisections-full-conjecture.pdf`.

Reproduce the two independent exact certificate checks: enter the verification directory, run `sha256sum -c SHA256SUMS`, `node verify.js certificate.json` (Node 24.24.0), and `python3 -B verify-independent.py certificate.json` (Python 3.12.16). Both check 9,195 leaves and 73,120 nodes; no external libraries. The finite computations support the analytic proof rather than replace it. The original figure sources and responsive assets are included.
