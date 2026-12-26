# Exact-distance colorings of geometric regular trees

Alexander Tolmachev, 26 December 2026.

The paper proves equality with the vertex-only problem at every positive even integer distance, a sharp odd-integer range, and uniform order r/log r at large real distances for the geometric regular tree. Prior discrete results and the special-vertex block construction are credited; no new discrete constant or complete real-radius classification is claimed.

## Reproduction

The proof is analytic and uses no computational certificate. The package includes the LaTeX source and style, an explanatory sector diagram (PDF/PNG) with its generator, the article PDF, a native MathML reader with its generator, CSS, and result metadata.

Run `python3 make_figure.py` (Matplotlib), compile `paper.tex` with pdfLaTeX twice, and run `python3 build_reader.py` (Pandoc and lxml) to reproduce the HTML reading edition from the LaTeX source and `paper.aux`. Verify the delivered files with `sha256sum -c SHA256SUMS`. PDF rebuilds may contain differing generation metadata.
