# Polynomial sparsity of the largest spatial distances

Alexander Tolmachev, 28 December 2026. OpenCombGeo.

Among n points in Euclidean three-space, O(k³n) pairs realize one of the k largest distinct distances. The graph of these pairs has degeneracy O(k³). More generally, a bipartite graph on two spatial point sets has the same degeneracy if it contains exactly the pairs at or above one common threshold and, at each vertex, the incident edges use at most k lengths. The length lists need not agree at different vertices.

Morić and Pach had proved a linear bound in n for each fixed distance rank and expected polynomial dependence on the rank. The exponent three is not claimed to be sharp. The cubic-grid lower bound of order k^(3/2)n concerns the sum over levels, not any individual level. The manuscript also gives a polynomial in k, independent of n, for the number of full regular d-simplices whose side is the kth largest distance. Known estimates for this count in dimensions two and three are stronger than the polynomial derived here. The argument for simplices does not count arbitrary simplices at multiple side lengths.

## Files and reproduction

- `paper.tex`, `opencombgeo-journal.sty`, `figure-1.pdf`: complete LaTeX source and figure; `paper.pdf`: compiled manuscript.
- `make_figure.py`: generates both figure formats, using Python 3, NumPy and Matplotlib. The left panel is a plane through the five ball centers; the right panel shows two queries at prescribed distances from three noncollinear centers. These are illustrations, not input to the proof.
- `build_reader.py`, `reader.css`, `index.html`, `citation.bib`: source-derived HTML reader, native MathML and citation.
- `card.json`, `history-labels.json`, `build_integration.py`, `integration/`: result card, history labels, exact manuscript excerpts and formula spans for the shared site template.

Run `python3 make_figure.py`. Compile twice with `pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error paper.tex`. Run `python3 build_reader.py` and `python3 build_integration.py` with Pandoc and Python lxml installed. The second LaTeX pass resolves bibliography and cross-references. The reader and the card use the collection's shared style assets. The mathematics is proved analytically and does not rely on a numerical search or computer certificate. Verify the distributed payload with `sha256sum -c SHA256SUMS.txt`.

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
