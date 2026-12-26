# Small full-dimensional distance graphs in rational quadratic spaces

Alexander Tolmachev, 25 December 2026.

Every represented squared distance in a positive definite rational quadratic space of dimension n has a finite induced graph of ordinary and faithful real unit-distance dimension n, on at most n+2 vertices (n≥2). The minimum is n+1 if the graph contains the full simplex clique, and n+2 otherwise. The result resolves Noble's Question 1 and verifies his suggested complete multipartite constructions, in the more general setting of rational quadratic forms. It does not claim a new chromatic number or a new unrestricted multipartite dimension formula.

## Reproduction

The proof is analytic and uses no computational certificate. The package contains `paper.tex`, `opencombgeo-journal.sty`, `paper.pdf`, `figure-1.pdf`, `figure-1.png`, `make_figure.py`, the native MathML reader `index.html`, `build_reader.py`, `reader.css`, `card.json` and `SHA256SUMS`.

Run `python3 make_figure.py` (Matplotlib and NumPy), then compile `paper.tex` with pdfLaTeX twice. Run `python3 build_reader.py` with Pandoc and lxml to regenerate the reading edition. Check the delivered files with `sha256sum -c SHA256SUMS`. PDF and figure rebuilds may contain differing generation metadata.
