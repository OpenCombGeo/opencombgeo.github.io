# Boundary localization for coverings by random spanned flats

Alexander Tolmachev, 26 December 2026.

The paper proves Werman's boundary-minimum question for lines in every convex body, the linear interior profile gap, and quadratic growth toward a finite minimizing set for polytopes. For ellipsoids it proves the boundary assertion and linear gap for every dimension of spanned flats, with exact shortest-semiaxis minimizers for lines and hyperplanes. A conditional almost sure localization theorem applies to spanned flats of any dimension. The general boundary-location assertion for dimensions of flats greater than one in arbitrary convex bodies, intermediate-dimensional ellipsoid minimizers, and the sharpness of the rates are not claimed.

## Reproduction

The proofs are analytic and require no computational certificate. The package includes the LaTeX source, publication style, explanatory chord diagram (PDF/PNG) with its generator, article PDF, native MathML reader with its generator, CSS, and result metadata.

Run `python3 make_figure.py` (Matplotlib), compile `paper.tex` with pdfLaTeX twice, and run `python3 build_reader.py` (Pandoc and lxml) to reproduce the HTML reading edition from the LaTeX source and `paper.aux`. Verify delivered files with `sha256sum -c SHA256SUMS`. PDF rebuilds may contain differing generation metadata.
