# Sharp lattice symmetrization for simplices with a common optimal parallelepiped

Alexander Tolmachev, 26 December 2026.

The paper proves a sharp leading constant for lattice symmetrization in the class of simplices with a common optimal lattice-basis parallelepiped fit for the simplex and its difference body. The unrestricted covering-radius conjecture is not resolved.

## Reproduction

The proofs are analytic. The package includes the LaTeX source and style, an illustrative tree diagram and its generator, the article PDF, a native MathML reader with its generator, CSS, and result metadata.

Run `python3 make_figure.py` (Matplotlib), compile `paper.tex` with pdfLaTeX twice, and run `python3 build_reader.py` (Pandoc and lxml) to reproduce the HTML reading edition from the LaTeX source and `paper.aux`. Verify the delivered files with `sha256sum -c SHA256SUMS`. PDF rebuilds may contain differing generation metadata.
