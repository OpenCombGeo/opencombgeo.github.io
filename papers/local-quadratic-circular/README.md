# Circular colorings of quadratic graphs over local fields

Alexander Tolmachev, 25 December 2026.

The paper gives a general automatic-regularity theorem for ratios below four and the exact sub-four circular spectrum for all nondegenerate quadratic forms over finite extensions of the p-adic numbers, in dimension at least two and at a nonzero represented level. The anisotropic classification includes ramified and unramified quadratic norms and pure/full quaternion norms, with the precise prior standard-plane classification credited. No regularity or exact chromatic-number claim is made for general palettes of four or more.

## Reproduction

The proofs are analytic; there is no computational proof certificate. The package contains LaTeX source and style, PDF, the explanatory figure and generator, native MathML reader and generator, CSS, and metadata card.

Run `python3 make_figure.py` (Matplotlib), then compile `paper.tex` with pdfLaTeX twice. Run `python3 build_reader.py` using Pandoc and lxml to regenerate the reading edition from the LaTeX source and `paper.aux`. Verify the delivered files with `sha256sum -c SHA256SUMS`. PDF rebuilds may contain differing generation metadata.
