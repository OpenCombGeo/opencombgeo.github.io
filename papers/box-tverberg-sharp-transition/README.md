# The sharp high-dimensional transition for Tverberg partitions into boxes

Alexander Tolmachev, 26 December 2026.

The paper establishes the high-dimensional leading term for the number of points guaranteeing a partition into any prescribed number of nonempty parts with intersecting axis-parallel bounding boxes. The error bound is uniform over all numbers of parts, without a growth restriction. The classical two-part leading term is credited; the exact fixed-dimensional partition numbers and the general partition conjecture are not claimed.

## Reproduction

The proofs are analytic. The package includes the LaTeX source and style, an illustrative plot and its generator, the article PDF, a native MathML reader with its generator, CSS, and result metadata.

Run `python3 make_figure.py` (NumPy and Matplotlib), compile `paper.tex` with pdfLaTeX twice, and run `python3 build_reader.py` (Pandoc and lxml) to reproduce the HTML reading edition from the LaTeX source and `paper.aux`. Verify the delivered files with `sha256sum -c SHA256SUMS`. PDF rebuilds may contain differing generation metadata.
