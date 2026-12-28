# Maximum-norm diameter partitions from planar coordinate sections

Alexander Tolmachev, 28 December 2026. OpenCombGeo.

For a normalized finite-dimensional convex body invariant under all coordinate permutations and sign changes, the exact fixed-count maximum-norm diameter threshold is determined by a scalar greedy iteration on its planar coordinate section whenever the dimension is greater than the smaller of k!/2 and 2^k−2. For families with a fixed section this gives the exact worst-dimension count. For strictly convex separable balls, the critical count is within an additive constant of the least k with central binomial coefficient at least 2d. The onset above that critical diameter has an exact leading constant governed by the order of planar contact and a matching joint order in dimension and diameter; no exact joint constant is claimed. The linear defining function gives the individual cross-polytope, with exact endpoint 2d and uniform count ceil(1/δ) at diameter 1+δ. The infinite sequence-ball statement concerns diameters of arbitrary subsets with the inherited maximum norm, not covers by balls centered in the space of null sequences.

The classical entropy-number estimates, subset coding, bottleneck passage-time law, and Darbo's noncompactness invariance are not claimed as new. The result is not a universal Euclidean diameter-partition estimate or a general solution of the entropy problem. All conclusions are analytical; the figure is an illustration, not numerical evidence.

## Files and reproduction

- `paper.tex`, `opencombgeo-journal.sty`, and `figure-1.pdf`: complete LaTeX source; `paper.pdf`: compiled note.
- `make_figure.py`: generates both figure formats using Python 3, NumPy and Matplotlib.
- `build_reader.py`, `reader.css`, `index.html`, `citation.bib`: source-derived full native-MathML reader and citation.
- `card.json`, `build_integration.py`, and `integration/`: exact metadata and inputs for the public catalogue's shared Notes and formula renderer.

From an extracted directory run `python3 make_figure.py`; then `pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error paper.tex` twice, preserving `paper.aux`; then `python3 build_reader.py`. With Pandoc and Python lxml installed, run `python3 build_integration.py /path/to/current/public/tools` (the current OpenCombGeo site's tools directory contains the shared renderer and Notes extractor). The standalone reader and card use the catalogue's shared CSS and scripts. These scripts do not publish or deploy a site. See `SHA256SUMS.txt` for integrity verification.

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
