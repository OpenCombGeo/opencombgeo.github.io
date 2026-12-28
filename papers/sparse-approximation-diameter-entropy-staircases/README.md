# Sparse approximation thresholds for diameter partitions and entropy numbers

Alexander Tolmachev, 28 December 2026. OpenCombGeo.

For positive coordinate domains defined by a monotone coordinate transformation and a convex separable cost vanishing to first order at zero, the minimum number of diameter-bounded pieces has an exact integer polynomial exponent in the dimension at every fixed strictly interior threshold. All sharp tail levels give attained exact plateaus with polynomial-width ranges of piece numbers. For positive parts of ℓ_a balls and their positive spheres, equipped with ℓ_p for 0<a<p and p>1, the normalized levels equal the sharp best-r-term approximation errors. For Euclidean probability simplices these are 1/(2√r), and a more explicit plateau at ratio 1/2 is proved for every p≥2. For the full real signed ℓ_a ball only ordinary ℓ_p-radius covering is asserted: its exact polynomial exponent yields a limiting staircase for dyadic entropy numbers at noninteger logarithmic indices. No exact finite entropy numbers, entropy limit at integer indices, signed arbitrary-diameter claim at the low thresholds, or universal diameter-partition result is asserted.

The sharp tail formula is due to the earlier sparse approximation literature (Gao; Nguyen and Nguyen). Classical entropy definitions, sparse coordinate covers, and best-term/entropy comparisons up to constants are explicitly credited. The new ingredient is endpoint-preserving finite-head quantization via stability, giving exact transitions of the diameter-bounded and standard ball-covering functions. The earlier probability-simplex manuscript's clipped caps and first linear-width plateau are also credited. All proofs are analytical; the figure illustrates exact formulas, not numerical evidence.

## Files and reproduction

- `paper.tex`, `opencombgeo-journal.sty`, and `figure-1.pdf`: complete LaTeX source; `paper.pdf`: compiled note.
- `make_figure.py`: regenerates both figures using Python 3, NumPy and Matplotlib.
- `build_reader.py`, `reader.css`, `index.html`, `citation.bib`: source-derived full native-MathML reader and citation.
- `card.json`, `build_integration.py`, and `integration/`: exact metadata and inputs for the public catalogue's shared Notes and formula renderer.

From an extracted directory run `python3 make_figure.py`, then `pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error paper.tex` twice (repeat if LaTeX requests a reference rerun), preserving `paper.aux`, then `python3 build_reader.py`. The reader generator requires Pandoc and Python lxml. For the exact reproducible Notes/card sidecars run `python3 build_integration.py /path/to/current/public/tools` against the OpenCombGeo shared renderer and Notes extractor. The reader and card use the catalogue's shared CSS and scripts. These commands do not publish or deploy a site. See `SHA256SUMS.txt` for integrity verification.

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
