# Diameter partitions of the cross-polytope at its edge length

Alexander Tolmachev, 27 December 2026. OpenCombGeo.

The body is the individual cross-polytope in its inherited finite-dimensional ℓ_p metric (1<p<∞). At the nonopposite-vertex edge length 2^(1/p), the exact number of pieces for 1<p≤2 is the least k with central binomial coefficient at least 2d; for p>2 the additive error is bounded in d. For a slightly larger diameter ((1+δ)^p+(1−δ)^p)^(1/p), the sharp worst-dimension count is 4 log₂ log₂(1/δ)+O_p(1). The joint dimension/diameter estimate gives the order, not an exact joint leading constant. The same worst-dimension asymptotic holds for the actual infinite ℓ₁ unit ball in ℓ_p. Darbo's classical theorem on the Kuratowski measure of noncompactness already implies the limiting edge-length threshold; the contributions are the endpoint count and the quantitative count above it. This does not concern arbitrary normed spaces, universal Euclidean diameter partitions, or self-metric homothetic covers of cross-polytopes. The proofs are analytical; there is no computational certificate or numerical inference.

## Files and reproduction

- `paper.tex`, `opencombgeo-journal.sty`, and `figure-1.pdf`: complete LaTeX source; `paper.pdf`: compiled note.
- `make_figure.py`: generates the PDF and PNG analytic illustration using Python 3, NumPy and Matplotlib.
- `build_reader.py`, `reader.css`, `index.html`, `citation.bib`: source-derived full native-MathML reader and citation.
- `card.json`, `build_integration.py`, and `integration/`: exact metadata and inputs for the public catalogue's shared Notes and formula renderer.

From an extracted directory, run `python3 make_figure.py`; then `pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error paper.tex` twice, preserving `paper.aux`; then `python3 build_reader.py`. With Pandoc and Python lxml installed, run `python3 build_integration.py /path/to/current/public/tools` (the current OpenCombGeo site's tools directory contains the shared renderer and Notes extractor). The standalone reader and card use the catalogue's shared CSS and scripts. These scripts do not publish or deploy a site. See `SHA256SUMS.txt` for integrity verification.

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
