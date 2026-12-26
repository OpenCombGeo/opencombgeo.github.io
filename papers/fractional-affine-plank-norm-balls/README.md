# Sharp fractional affine plank costs of high-dimensional norm balls

Alexander Tolmachev, 26 December 2026.

The paper proves sharp leading terms for the all-direction fractional affine plank cost of crosspolytopes and a general large-coordinate-cube class containing all fixed ℓ_p balls with p > 2. The Euclidean case is earlier work. No exact finite-multiplicity bound or intermediate-p asymptotic is claimed.

## Reproduction

The proofs are analytic. The package includes the LaTeX source and style, an illustrative diagram and its generator, the article PDF, a native MathML reader with its generator, CSS, and result metadata.

Run `python3 make_figure.py` (Matplotlib), compile `paper.tex` with pdfLaTeX twice, and run `python3 build_reader.py` (Pandoc and lxml) to reproduce the HTML reading edition from the LaTeX source and `paper.aux`. Verify the delivered files with `sha256sum -c SHA256SUMS`. PDF rebuilds may contain differing generation metadata.
