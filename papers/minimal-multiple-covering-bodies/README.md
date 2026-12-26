# Minimal multiple coverings and finite local complexity

Alexander Tolmachev, 26 December 2026.

The paper proves polytopality and local facet rigidity for minimal multiple covering bodies of fixed translation sets with finite local complexity, with exact equality in the facet bound. It also constructs a Delone translation set realizing any convex body as a minimal covering body at any prescribed positive multiplicity. The ordinary lattice precursor and the earlier three-dimensional equality classification are credited.

## Reproduction

The proof is analytic and no computational certificate is required. The package includes the LaTeX source and style, an illustrative plot with its generator, the article PDF, a native MathML reader with its generator, CSS, and result metadata.

Run `python3 make_figure.py` (NumPy and Matplotlib), compile `paper.tex` with pdfLaTeX twice, and run `python3 build_reader.py` (Pandoc and lxml) to reproduce the HTML reading edition from the LaTeX source and `paper.aux`. Verify the delivered files with `sha256sum -c SHA256SUMS`. PDF rebuilds may contain differing generation metadata.
