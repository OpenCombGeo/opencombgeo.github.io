# Stable universality of finite spherical Rips complexes

Alexander Tolmachev, 26 December 2026.

For each finite complex K with nonempty realization, every sufficiently high suspension of K occurs as a Vietoris–Rips complex of a finite set on S² at every scale sufficiently close to π, in two shrinking antipodal caps. In particular arbitrary torsion occurs. This establishes stable universality for finite samples, not an unsuspended universality theorem or a classification for the full sphere.

## Reproduction

The proofs are analytic. From this directory:

1. `python3 make_figure.py` (Matplotlib and NumPy) produces the explanatory diagram in PDF and PNG format.
2. Run `pdflatex paper.tex` twice, using the supplied project style, to produce the paper and resolve references.
3. `python3 build_reader.py` (Pandoc and lxml) builds the MathML HTML reader and article BibTeX entry.

The diagram is schematic, not a computational certificate. No private data or external computations are required.
