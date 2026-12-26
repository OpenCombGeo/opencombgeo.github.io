# Multiple X-rays of products of smooth convex bodies

Alexander Tolmachev, 25 December 2026.

The paper establishes the exact multiple X-ray number of the product of two smooth convex bodies, with a universal family of distinct lines. The lower bound is valid for arbitrary convex factors. The classical Gale–Fiedler hemisphere law is credited, and directed illumination of general products is not claimed.

## Reproduction

The proof is analytic and no computational certificate is required. The package includes the LaTeX source and style, an illustrative plot with its generator, the article PDF, a native MathML reader with its generator, CSS, and result metadata.

Run `python3 make_figure.py` (NumPy and Matplotlib), compile `paper.tex` with pdfLaTeX twice, and run `python3 build_reader.py` (Pandoc and lxml) to reproduce the HTML reading edition from the LaTeX source and `paper.aux`. Verify the delivered files with `sha256sum -c SHA256SUMS`. PDF rebuilds may contain differing generation metadata.
