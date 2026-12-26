# The rate of uniacute spherical codes on the integer boundary

Alexander Tolmachev, 25 December 2026.

The paper proves the exact rate at integer alpha/beta = p-1 when lambda < 1 and verifies asymptotic modularity for the full interval L = [-1,-beta] union {alpha} in this regime. The new cases have p >= 3; p = 2 and the noninteger rates are prior results. The all-parameter problem and arbitrary subsets of the interval are not claimed solved.

## Reproduction

The proof is analytic and does not require a computational certificate. The package includes the LaTeX source and style, an explanatory rate plot (PDF/PNG) with its generator, the article PDF, a native MathML reader with its generator, CSS, and result metadata.

Run `python3 make_figure.py` (Matplotlib), compile `paper.tex` with pdfLaTeX twice, and run `python3 build_reader.py` (Pandoc and lxml) to reproduce the HTML reading edition from the LaTeX source and `paper.aux`. Verify the delivered files with `sha256sum -c SHA256SUMS`. PDF rebuilds may contain differing generation metadata.
