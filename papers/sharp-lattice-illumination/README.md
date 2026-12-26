# Sharp high-dimensional bounds for lattice illumination

Alexander Tolmachev, 26 December 2026.

The paper establishes a uniform sharp-order distance bound for illumination by n + 1 lattice points, with sharp high-dimensional leading coefficient when the lattice covering radius is small compared with n times the body's diameter. A separate dense-lattice estimate improves the continuous diameter coefficient of Fukshansky (2025). The exact finite-dimensional optimum is not claimed.

## Reproduction

The proofs are analytic. The package includes the LaTeX source and style, an illustrative plot and its generator, the article PDF, a native MathML reader with its generator, CSS, and result metadata.

Run `python3 make_figure.py` (NumPy and Matplotlib), compile `paper.tex` with pdfLaTeX twice, and run `python3 build_reader.py` (Pandoc and lxml) to reproduce the HTML reading edition from the LaTeX source and `paper.aux`. Verify the delivered files with `sha256sum -c SHA256SUMS`. PDF rebuilds may contain differing generation metadata.
