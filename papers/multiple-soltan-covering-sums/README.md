# Multiple homothetic covers and Soltan's inequality

Alexander Tolmachev, 26 December 2026.

The paper extends Soltan's first-moment inequality to multiple covers of arbitrary convex bodies. For a simplex it establishes the exact first-moment infimum for every multiplicity q, together with nonattainment, and gives a divisibility test for sharpness of the intermediate integer face-moment bounds. The universal bound is sharp for q=1,2; the unrestricted universal optimum for higher multiplicity is not asserted.

## Reproduction

The proofs are analytic. The package includes the LaTeX source and style, an illustrative figure and its generator, the article PDF, a native MathML reader with its generator, CSS, and result metadata.

Run `python3 make_figure.py` (NumPy and Matplotlib), compile `paper.tex` with pdfLaTeX twice, and run `python3 build_reader.py` (Pandoc and lxml) to reproduce the HTML reading edition from the LaTeX source and `paper.aux`. Verify the delivered files with `sha256sum -c SHA256SUMS`. PDF rebuilds may contain differing generation metadata.
