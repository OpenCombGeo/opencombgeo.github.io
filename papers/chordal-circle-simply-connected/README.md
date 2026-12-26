# The Gromov–Hausdorff distance from the chordal circle to simply connected length spaces

Alexander Tolmachev, 26 December 2026.

The exact infimal Gromov–Hausdorff distance from the unit circle with the chordal metric to a simply connected length space is 3√3/8. A compact five-edge metric tree attains it. The chordal question was posed by Rodríguez Martín (2024), whose intrinsic-circle tree and winding-number transfer are credited in the proof. The result also applies to specified concave transforms of angular distance; no uniqueness is asserted.

## Reproduction

The proofs are analytic. From this directory:

1. `python3 make_figure.py` (Matplotlib) creates the schematic tree in PDF and PNG format.
2. `pdflatex paper.tex` twice, using the supplied project style, builds the paper and resolves references.
3. `python3 build_reader.py` (Pandoc and lxml) builds the HTML reader and article BibTeX entry.

The figure illustrates the tree; it is not a computational certificate. No numerical searches, external data or private sources are required for the proof.
