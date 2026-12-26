# Norm rigidity for monotone random grid distances

Alexander Tolmachev, 26 December 2026.

The paper establishes a negative answer to Question 3 of Cai, Chen, Du, Filtser, Pettie and Skora (SoCG 2026) on independent identically distributed weights for asymptotically Euclidean expected monotone grid distances. It proves exact norm rigidity for coordinate-specific edge laws with finite positive means, pointwise closure on rational rays among genuine norms, and a uniform Euclidean gap with finite-displacement strip and diagonal bounds. The classical Khintchine inequality and higher-moment square-root boundary asymptotics are prior; no first square-root effect, unrestricted passage result, almost-sure shape theorem, irrational-ray convergence, or optimal numerical distortion bound is claimed.

## Reproduction

- Run `python3 make_figure.py` (Matplotlib) to reproduce the schematic PDF and PNG.
- Run `pdflatex paper.tex` twice, or until references stabilize, with the supplied style.
- Run `python3 build_reader.py` (Pandoc and lxml) after compilation to regenerate the native MathML reader `index.html` and canonical `citation.bib`.
- `card.json` contains collection metadata.

The results are analytical. The diagram is illustrative, not a computed limiting shape. References are published or openly accessible research literature.
