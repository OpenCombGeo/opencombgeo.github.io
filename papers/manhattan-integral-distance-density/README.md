# Density and chromatic numbers for integral Manhattan distances

Alexander Tolmachev, 26 December 2026.

This directory contains the TeX source, a reproducible illustration and the native MathML reading edition of sharp density bounds and factorial chromatic lower bounds for integral Manhattan distances.

## Reproduction

Run `python3 figure.py` (Matplotlib), compile `paper.tex` with pdfLaTeX twice, and run `python3 build_reader.py` (Pandoc and lxml) to reproduce the HTML reading edition from the LaTeX source and `paper.aux`. The figure illustrates the proven estimates; the proof is analytic and uses no computational certificate or external source file. Verify the delivered files with `sha256sum -c SHA256SUMS`. PDF rebuilds may contain differing generation metadata.
