# The rate of uniacute spherical codes at nonintegral spectral parameters

Alexander Tolmachev, 27 December 2026. OpenCombGeo.

For the full negative interval, at the integer-ratio boundary and nonintegral spectral parameter, the note proves exact limiting coefficients in the regimes stated in Theorem 1 and confirms asymptotic modularity there. At the critical parameter λ=√2 this includes the exact rate for p≥4 and the bound between 4 and 9/2 for p=3. The lower construction, block structure theorem, spectral concentration estimate and earlier signed-graph work are explicitly credited. The other small-parameter regimes and arbitrary subsets of the negative interval are not claimed solved.

All arguments are analytic. The plot is an illustration of the rate for p=6, not a proof certificate.

- `paper.tex`, `opencombgeo-journal.sty`, `figure-1.pdf`: complete LaTeX source.
- `paper.pdf`: compiled paper.
- `index.html`, `reader.css`, `build_reader.py`: reading edition and generator with native MathML.
- `card.json`, `figure-1.png`, `citation.bib`: result metadata and illustration.
- `integration/`, `build_integration.py`: exact reader excerpts and literal math spans for the website adapter, with their generator.
- `make_figure.py`: generates both figure formats.

To rebuild using TeX Live, run `pdflatex -interaction=nonstopmode -halt-on-error paper.tex` twice, then `python3 build_reader.py` and `python3 build_integration.py` (Pandoc and lxml), in this directory. `python3 make_figure.py` requires Matplotlib. The site's shared assets are used by the reader. `SHA256SUMS.txt` checks the supplied payload, independently of any rebuild metadata.

All conclusions are stated in terms of limits or lower and upper limits, with the unresolved parameter ranges explicit. The mathematical proofs were independently checked by AI agents, not by formal verification or human referees. This local package is not itself a publication or deployment.
