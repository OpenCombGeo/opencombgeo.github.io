# Even exact powers of line graphs and bounded expansion

Alexander Tolmachev, 26 December 2026.

The paper proves a degree-independent bound for even exact powers of line graphs, a linear-in-distance bound answering Quiroz's chordal-graph question, and a characterization of bounded expansion for subgraph-closed classes. The older case of distance two for chordal graphs, the earlier degeneracy-conjecture refutation, and the length-two signature bound are credited explicitly.

## Reproduction

The mathematical proof is analytic. No computational certificate is required. The source includes the LaTeX manuscript and style, an explanatory edge-neighborhood diagram generator, a native MathML reader generator with CSS, and result metadata.

Run `python3 make_figure.py` (Matplotlib), compile `paper.tex` with pdfLaTeX twice, and run `python3 build_reader.py` (Pandoc and lxml) to reproduce the HTML reading edition from the LaTeX source and `paper.aux`. Verify the delivered files with `sha256sum -c SHA256SUMS`. PDF rebuilds may contain differing generation metadata.
