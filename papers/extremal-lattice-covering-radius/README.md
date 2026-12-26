# Lattice simplices of maximal covering radius

Alexander Tolmachev, 26 December 2026.

This directory contains the TeX source, a reproducible illustration and the native MathML reading edition of the classification of lattice simplices of maximal covering radius.

## Reproduction

Run `python3 figure.py` (Matplotlib), compile `paper.tex` with pdfLaTeX twice, and run `python3 build_reader.py` (Pandoc and lxml) to reproduce the HTML reading edition from the LaTeX source and `paper.aux`. The figure illustrates the dyadic sharpness family; the proof is analytic and uses no computational certificate or external source file. Verify the delivered files with `sha256sum -c SHA256SUMS`. PDF rebuilds may contain differing generation metadata.
