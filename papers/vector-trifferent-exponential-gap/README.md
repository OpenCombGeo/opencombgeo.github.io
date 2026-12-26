# Vector trifferent codes have a strict exponential gap

Alexander Tolmachev, 25 December 2026.

The paper proves an eventual upper bound of `(3/2)^n exp(-10^-16 n)` for arbitrary real vector trifferent codes in products of the two-sphere. It answers the polynomial-improvement question of Bhandari and Khetan with a strict exponential gap; it does not determine the exact rate or settle the comparison between vector and ternary codes. The recent discrete exponential theorem and the polynomial filter of Girardi, Della Fiore, Lami and Dalai are credited.

## Reproduction

All proofs and numerical constant estimates are analytic. There is no computational proof certificate. The package includes LaTeX source and style, an explanatory figure (PDF/PNG) with its generator, the article PDF, a native MathML reader with its generator, CSS, and result metadata.

Run `python3 make_figure.py` (Matplotlib), compile `paper.tex` with pdfLaTeX twice, and run `python3 build_reader.py` (Pandoc and lxml) to reproduce the HTML reading edition from the LaTeX source and `paper.aux`. Verify the delivered files with `sha256sum -c SHA256SUMS`. PDF rebuilds may contain differing generation metadata.
