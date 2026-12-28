# Curvature and uniform triple intersections in analytic normed spaces

Alexander Tolmachev, 28 December 2026. OpenCombGeo.

The manuscript proves a class-uniform common-neighbor bound for unrestricted triples of distinct centers in three-dimensional norms with common analytic radial derivative bounds and a positive uniform squared-gauge Hessian floor. It extends the prior published Gevrey diameter-compatible theorem by handling external tangency. With no Hessian floor, it gives a uniform bound when at least one pair of centers stays away from coincidence and distance two. Counterexamples show that the unrestricted floor cannot be omitted: for each fixed integer h≥2, a sequence of individually positively curved analytic norms, with common holomorphic radial neighborhoods and limiting unit ball (x²+y²)^2+z^{2h}≤1, realizes K_{2h−1,n} as exact diameter graphs. The curvature floor and the center-part diameter admit exponential lower bounds in n, yielding logarithmic lower growth of the uniform triple cap in the reciprocals of the floor and pair-separation threshold. The norms vary with n; no matching upper growth, one common class for all h, balanced-biclique construction, arbitrary-graph universality, or higher-dimensional claim is made.

The proof is analytical. The figure illustrates the interpolation geometry, with magnified schematic center offsets; it is not numerical evidence or a Euclidean distance diagram. Fixed-norm triple-intersection geometry and the prior diameter-compatible class bound are explicitly credited, as are the earlier typical-norm construction of Greilhuber, Schildkraut and Tidor and classical incidence methods. The secondary incidence consequence uses **three** degrees of freedom and the previously known balanced exponent 11/7; its significance is the family-uniform constant, not a new numerical exponent.

## Files and reproduction

- `paper.tex`, `opencombgeo-journal.sty`, and `figure-1.pdf`: complete LaTeX source; `paper.pdf`: compiled note.
- `make_figure.py`: regenerates the figure in PDF and PNG with Python 3, NumPy and Matplotlib.
- `build_reader.py`, `reader.css`, `index.html`, `citation.bib`: source-derived full native-MathML reader and citation.
- `card.json`, `history-labels.json`, `build_integration.py`, and `integration/`: exact metadata and inputs for the public catalogue's shared Notes and formula renderer.

From an extracted directory run `python3 make_figure.py`, then `pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error paper.tex` twice, preserving `paper.aux`, then `python3 build_reader.py`. The reader generator requires Pandoc and Python lxml. For exact reproducible Notes/card sidecars run `python3 build_integration.py /path/to/current/public/tools` against the OpenCombGeo shared renderer and Notes extractor. The reader and card use the catalogue's shared CSS and scripts. These commands do not publish or deploy a site. See `SHA256SUMS.txt` for integrity verification.

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
