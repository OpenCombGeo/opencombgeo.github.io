# Exact diameter partitions of cube sections in the total variation metric

Alexander Tolmachev · 25 December 2026 · Significance: 3/5.

## Result and scope

For the slice P(n,s) of the cube [0,1]^n with coordinate sum s, the theorem gives the exact optimum for covering it by two sets of bounded diameter, in the metric half the l1 distance. Write u = min(s,n−s) and r = floor(n/2). The value is min(u,r) for odd n; for even n it is u if u ≤ r−1 and (u+r−1)/2 otherwise. The proof uses a geometric bridge between neighboring set labels in a Johnson graph to show sharpness.

The capped-simplex reduction also gives exact diameter values for n, n+1 and n+2 parts of the probability simplex. A separate general principle gives the exact bisection diameter, namely diameter minus 1/2, for centrally symmetric matroid base polytopes in the same metric.

The qualitative Borsuk number of integral hypersimplices is a Kneser graph result; Lovász (1978), López-Campos, Meunier and Ramírez Alfonsín (2025), and Goodfellow (2026) are credited. Goodfellow addresses the qualitative Borsuk property for all matroids. This note's main contribution concerns **quantitative** partitions of the full polytopes (rather than only the vertices), including nonintegral cube sections. No general solution of the Borsuk partition conjecture or a general matroid exchange conjecture is claimed.

## Build and verification

Compile `paper.tex` with `pdflatex -no-shell-escape -halt-on-error paper.tex` three times using the journal style and both figure PDFs. A standard TeX Live installation with needspace, AMS, Latin Modern, geometry, hyperref, microtype and graphics packages suffices. The two illustrations can be regenerated with `python make_figure.py` (NumPy and Matplotlib). This is an analytical theorem; no computational certificate is required for the proof.

The MathML reader is generated from the same TeX with `python build_reader.py` (Python 3, Pandoc 3.1 or later, and lxml), using `card.json` and `reader.css`. The two PNG illustrations accompany the reading edition.
