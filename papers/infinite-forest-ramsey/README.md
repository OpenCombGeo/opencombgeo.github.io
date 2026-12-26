# Infinite monochromatic forests in distance graphs

Alexander Tolmachev, 25 December 2026.

The paper proves the ordinary two-color induced Ramsey property for countable forests in strictly convex normed spaces, and full forest chromatic equalities for volume-measurable and, separately, Baire-property color classes in normed, spherical and projective spaces (with the stated induced-copy hypotheses). The regular noninduced results extend to continuum-size forests and the induced results do so for Euclidean and angular-distance graphs and strictly convex normed planes. The ordinary unrestricted question for three or more colors is not claimed solved.

## Reproduction

The proofs are analytic and require no computational certificate. The package includes the LaTeX source and shared article style, explanatory distance-circle geometry figure (PDF/PNG) with its Matplotlib generator, article PDF, native MathML reader with its generator, CSS, and result metadata.

Run `python3 make_figure.py` (Matplotlib), compile `paper.tex` with pdfLaTeX twice, and run `python3 build_reader.py` (Pandoc and lxml) to reproduce the HTML reading edition from the LaTeX source and `paper.aux`. Verify delivered files with `sha256sum -c SHA256SUMS`. PDF rebuilds may contain differing generation metadata.
