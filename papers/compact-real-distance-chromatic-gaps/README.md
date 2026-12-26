# Prescribed chromatic numbers for compact distance sets on the real line

Alexander Tolmachev, 26 December 2026.

The paper realizes every finite pair of ordinary and equal measurable/Borel chromatic numbers by a nonempty compact positive distance set on the real line. Its sharp ratio threshold for the constructed pairs, finite-witness transfer, and unbounded convolution Hoffman gap use a classical theorem of Rudin. This is not a classification of general Borel graphs or a proof of measurable/ordinary equality for higher-dimensional unit-distance graphs. The interval obstruction and its finite witness, the general Borel spectra, and the operator Hoffman inequality are credited to the prior literature.

## Reproduction

The proofs are analytic. The figure script draws a finite circular witness for (k=4), (p=2) and schematic target neighborhoods of permitted displacements. The shaded intervals do not represent explicit coordinates of the independent compact set.

1. `python3 make_figure.py` (Matplotlib).
2. `pdflatex -halt-on-error paper.tex` twice, using the supplied style file.
3. `python3 build_reader.py` (Pandoc and lxml), to produce the native MathML reading edition using the compiled equation labels from `paper.aux`.

Verify the delivered files with `sha256sum -c SHA256SUMS`. PDF rebuilds may contain differing generation metadata.
