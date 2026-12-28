# Sharp Gevrey separation scales for diameter graph universality

Alexander Tolmachev, 28 December 2026. OpenCombGeo.

This note studies exact diameter-one realizations of finite colorable graphs with a common nonedge gap. For a fixed Gevrey norm the worst-case gap is at most doubly exponentially small; for every order s>1 this scale is attained by one positively curved norm when D≥3 and 2≤m≤2^{D−2}+1. For a varying family with uniform Gevrey-s bounds the gap is at most exp(−c n^{2/(s(D−1))}); the stretched-exponential power is sharp for s>1 in odd dimension D=2q+1≥3 and 2≤m≤2^q+1. Both upper bounds also hold at analytic order s=1. In dimension three, uniform analytic derivative bounds and a common positive lower Hessian bound for squared gauges imply a finite uniform bound on the number of common unit neighbors of three distinct centers whose mutual distances are at most one. Hence such a varying analytic family uniformly excludes a fixed complete bipartite diameter graph and cannot be universal. This non-effective bound is not asserted for arbitrary unit-distance triples, higher dimensions, or without the curvature floor. No matching analytic lower or even-dimensional power is claimed. The paper explicitly credits the known spectral approximation, smooth interpolation, universal graph and localized spherical polynomial interpolation methods, and develops the new sharp regularity-dependent graph-separation rates.

All mathematical arguments are analytical. The figure illustrates the interpolation kernel and a twelve-target example on an angular circle; it is not numerical evidence or a certificate for any theorem.

## Files and reproduction

- `paper.tex`, `opencombgeo-journal.sty`, and `figure-1.pdf`: complete LaTeX source; `paper.pdf`: compiled paper.
- `make_figure.py`: creates both PDF and PNG figure formats using Python 3, NumPy and Matplotlib.
- `build_reader.py`, `reader.css`, `index.html`, `citation.bib`: source-derived full native-MathML reader and citation.
- `card.json`, `history-labels.json`, `build_integration.py`, and `integration/`: result card, exact history titles, and inputs for the site's shared template for Notes and formula rendering.
- `make_metadata.py`: regenerates the card and history metadata from explicit literals, including the exact stated scope.

From the extracted directory run `python3 make_figure.py`, then `pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error paper.tex` twice, preserving `paper.aux`, then `python3 build_reader.py` and `python3 build_integration.py` (Pandoc and Python lxml required). These scripts do not enable or deploy a site. The standalone reader and card use the catalogue's shared CSS and scripts. See `SHA256SUMS.txt` for integrity verification of the distributed files.

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
