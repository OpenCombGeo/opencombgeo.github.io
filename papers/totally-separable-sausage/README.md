# The sausage conjecture for totally separable packings

Alexander Tolmachev, 26 December 2026.

This analytic note solves the remaining dimensions of the Bezdek–Lángi sausage conjecture for totally separable packings. It also proves a sharp parallel-volume increment for two separated convex sets, and a direct proof in every dimension. The unrestricted conjecture in dimensions 3 and 4 is not claimed, and the theorem for ordinary packings in dimensions at least 5 is due to Stolzenberg. There is no computer-assisted part of the proof.

## Reproduction

Run `python3 make_figure.py`; compile `paper.tex` twice with pdfLaTeX; run `python3 build_reader.py` using Pandoc and lxml. Verify integrity with `sha256sum -c SHA256SUMS`. The build creates local files only.
