# Metric lines on spheres and projective spaces

Alexander Tolmachev, 25 December 2026.

The paper proves the Chen–Chvátal conjecture on finite subsets of round spheres and the compact rank-one projective spaces, uses Jirásek and Klavík’s weighted-cycle theorem for the circle case, and characterizes equality in the incidence lower bound. The classical incidence and closure-line theorems are credited separately.

## Reproduction

The proof is analytic and no computational certificate is required. The package includes the LaTeX source and style, an illustrative plot with its generator, the article PDF, a native MathML reader with its generator, CSS, and result metadata.

Run `python3 make_figure.py` (NumPy and Matplotlib), compile `paper.tex` with pdfLaTeX twice, and run `python3 build_reader.py` (Pandoc and lxml) to reproduce the HTML reading edition from the LaTeX source and `paper.aux`. Verify the delivered files with `sha256sum -c SHA256SUMS`. PDF rebuilds may contain differing generation metadata.
