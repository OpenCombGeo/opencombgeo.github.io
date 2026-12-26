# A cardinal obstruction to finite congruence encodings of unit-distance colorings

Alexander Tolmachev, 25 December 2026.

The identity component of the linear isometry group provides a quotient obstruction to congruence-template equivalence for all optimal unit-distance colorings. A nonzero common fixed vector forces the exact minimum number of templates to be the cardinality of the continuum. In dimensions two and three the finite-encoding property characterizes inner-product norms, answering the question of Fiscus, Myzelev and Zhang in those dimensions. The result does not claim that every non-Euclidean norm in higher dimensions is covered.

## Reproduction

The proof is analytic and uses no computational certificate. The package includes the LaTeX source and style, PDF, explanatory figure (PDF and PNG), figure generator, native MathML reader, reader generator and CSS, and metadata card.

Run `python3 make_figure.py` (Matplotlib), then compile `paper.tex` with pdfLaTeX twice. Run `python3 build_reader.py` using Pandoc and lxml to regenerate the reading edition from the LaTeX source and the resulting `paper.aux`. Check the delivered files with `sha256sum -c SHA256SUMS`. PDF rebuilds may contain differing generation metadata.
