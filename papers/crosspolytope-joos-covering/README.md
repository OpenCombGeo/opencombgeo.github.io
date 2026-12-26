# A proof of Joós's cross-polytope covering conjecture

Alexander Tolmachev, 26 December 2026.

This note solves Conjecture 2 of Joós (2023; published 2025) about the smallest homothetic covering radius with 2d+3 pieces, even for covers by arbitrary diameter-bounded sets. It establishes an exact multiple and fractional covering reduction to a binary graph. All proofs are analytic. The preview illustrates the residual facet and four independent sign classes in dimension three.

## Reproduction

Run `python3 make_figure.py` to regenerate the illustration. Compile `paper.tex` twice with pdfLaTeX, and run `python3 build_reader.py` with Pandoc and lxml to regenerate the MathML reading edition. Verify integrity with `sha256sum -c SHA256SUMS`. These commands create local files only.

