# Regular circular colorings of compact abelian Cayley graphs

Alexander Tolmachev, 26 December 2026.

The paper proves an exact criterion for Borel, Haar-measurable and Baire-measurable circular colorability below four on compact metrizable abelian groups with finite symmetric connection sets: such a coloring exists exactly when a continuous character sends every step into the allowed closed arc. It distinguishes equality of the ordinary and regular circular infima from possible failure of attainment, and gives examples for all rational ratios in [2,4). The underlying abstract winding characterization is prior work by Galán. Infinite connection sets and ratios at or above four are not covered.

## Reproduction

The proofs are analytic and require no computational certificate. Run `python3 make_figure.py` (Matplotlib) to generate the illustrative curve plot, compile `paper.tex` twice with pdfLaTeX to obtain the article, and run `python3 build_reader.py` (Pandoc and lxml) to reproduce the native MathML reading edition from the TeX and auxiliary labels. The complete package contains the common publication style, explanatory figure PDF/PNG, article PDF, reader, card, and source files. Verify the delivered files with `sha256sum -c SHA256SUMS`. PDF rebuilds may contain differing generation metadata.
