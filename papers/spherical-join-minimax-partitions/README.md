# Exact diameter partitions of spherical joins

Alexander Tolmachev, 26 December 2026.

The paper reduces the optimal r-part diameter of a spherical join of r compact metric factors to an explicit finite second-order cone program depending only on the factor diameters. It gives exact solutions for equal diameters and for two or three factors, and a one-parameter four-factor family in which weighted maximum-coordinate partitions are not optimal unless all diameters agree.

## Reproduction

The proofs are analytic. The package includes the LaTeX source and style, an illustrative figure and its generator, the article PDF, a native MathML reader with its generator, CSS, and result metadata. The figure is calculated directly from the exact probabilities in Section 4, with c = 1/sqrt(6), z = 1/12.

Run `python3 make_figure.py` (NumPy and Matplotlib), compile `paper.tex` with pdfLaTeX twice, and run `python3 build_reader.py` (Pandoc and lxml) to reproduce the HTML reading edition from the LaTeX source and `paper.aux`. Verify the delivered files with `sha256sum -c SHA256SUMS`. PDF rebuilds may contain differing generation metadata.
