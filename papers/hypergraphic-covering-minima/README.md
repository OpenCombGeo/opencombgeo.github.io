# Covering minima of weighted hypergraphic polytopes

Alexander Tolmachev, 26 December 2026.

This directory contains the TeX source and reproducible figure and reading edition for the proof of all covering minima for positive weighted hypergraphic polytopes. The figure is illustrative, and no computational certificate or external source file is required for the proof.

## Reproduction

Run `python3 figure.py` (NumPy and Matplotlib), compile `paper.tex` with pdfLaTeX twice, and run `python3 build_reader.py` (Pandoc and lxml) to reproduce the HTML reading edition from the LaTeX source and `paper.aux`. The package includes the LaTeX style, article PDF, reader CSS, figure PDF and PNG, card metadata, and BibTeX citation. Verify the delivered files with `sha256sum -c SHA256SUMS`. PDF rebuilds may contain differing generation metadata.
