# Piercing nine homothets of a planar convex body

Alexander Tolmachev · 2026-12-22

The publication sources and figures are here. Compile using pdfLaTeX with a standard TeX Live installation (including AMS packages, Latin Modern, geometry, hyperref, microtype, graphicx and TikZ). Run `pdflatex -no-shell-escape -halt-on-error paper.tex` three times. The ready publication PDF is in `../../preprints/nine-homothet-piercing.pdf`.

Verify the finite proof and the ten-disk witness in the support directory: run `sha256sum -c SHA256SUMS`, `python3 -B certificate.py check`, `python3 -B verify.py`, and `python3 -B verify-ten.py`. Python 3.12.16 standard library, assertions enabled. Both independent certificate checks cover all 50 triangulations. The exact data and scripts are unchanged. The integer table can be regenerated with `python3 tools/make-coordinates.py` and compared with `cmp tools/disk-data.tex disk-data.tex`. The original vector illustration is supplied; its optional generator `python3 tools/draw.py` uses NumPy and Matplotlib and writes figures to tools/; to replace the manuscript illustration after regeneration, copy the corresponding verified output from tools/ into the article source directory. No generator needed for compilation or verification.
