# Sharp large-scale diameter partitions of hyperbolic space

Alexander Tolmachev, 26 December 2026.

The paper establishes a uniform sharp two-parameter asymptotic for the worst number of diameter-d pieces covering a set of diameter at most D in every fixed hyperbolic dimension, in the regime d and D-d tending to infinity. The planar constant and a quantitative bound are explicit. The Euclidean local covering density in dimension at least two is not evaluated.

## Reproduction

The proofs are analytic. The package includes the LaTeX source and style, an illustrative plot and its generator, the article PDF, a native MathML reader with its generator, CSS, and result metadata.

Run `python3 make_figure.py` (NumPy and Matplotlib), compile `paper.tex` with pdfLaTeX twice, and run `python3 build_reader.py` (Pandoc and lxml) to reproduce the HTML reading edition from the LaTeX source and `paper.aux`. Verify the delivered files with `sha256sum -c SHA256SUMS`. PDF rebuilds may contain differing generation metadata.
